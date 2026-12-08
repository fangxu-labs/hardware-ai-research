#!/usr/bin/env python3
"""EXP-001 read-only environment precheck for DGX Spark (MUSE-003).

Read-only by design: this script only queries system state and prints a
JSON report to stdout. It never writes files, downloads anything, loads
a model, changes configuration, or touches the network. Safe to run on
any machine; on a non-DGX-Spark machine it reports blockers instead of
crashing.

Usage:
    python3 precheck.py [--model PATH] [--json] [--quiet]
Exit codes: 0 = all checks pass, 1 = warnings only, 2 = blockers present.

Checks:
    * nvidia-smi present, GPU model contains GB10, unified memory total
    * CPU model, OS, Python version
    * free disk space where the model lives (>= 20 GB free)
    * llama-cli present in PATH
    * model file present and its size matches the expected 15,231,233,024
      bytes for Qwen2.5-7B-Instruct BF16 (only when --model is given)
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys

EXPECTED_MODEL_BYTES = 15_231_233_024  # Qwen2.5-7B-Instruct BF16 safetensors
MIN_FREE_BYTES = 20 * 10**9


def run(cmd: list[str]) -> tuple[int, str]:
    """Run a read-only query command; never raises on missing binaries."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return r.returncode, (r.stdout + r.stderr).strip()
    except FileNotFoundError:
        return 127, ""
    except Exception as exc:  # noqa: BLE001 - report, don't crash
        return 1, str(exc)


def check_gpu(report: dict) -> str:
    """Return 'pass', 'warn', or 'block'."""
    code, out = run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version",
                     "--format=csv,noheader"])
    if code != 0 or not out:
        report["gpu"] = {"present": False, "detail": "nvidia-smi not usable"}
        return "block"
    # Example line: "NVIDIA GB10, 130283 MB, 580.82.07"
    m = re.search(r"GB10", out)
    mem = re.search(r"(\d+)\s*MiB", out)
    report["gpu"] = {"present": True, "raw": out,
                     "is_gb10": bool(m),
                     "memory_mib": int(mem.group(1)) if mem else None}
    if not m:
        return "warn"  # GPU exists but is not a GB10: experiment not applicable
    return "pass"


def check_cpu_os(report: dict) -> str:
    report["cpu"] = {"model": platform.processor() or "unknown",
                     "machine": platform.machine(),
                     "os": f"{platform.system()} {platform.release()}",
                     "python": platform.python_version()}
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    report["cpu"]["model"] = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass
    return "pass"


def check_disk(report: dict, model_path: str | None) -> str:
    path = model_path or os.getcwd()
    try:
        usage = shutil.disk_usage(os.path.dirname(os.path.abspath(path)))
        report["disk"] = {"path": path, "free_bytes": usage.free,
                          "free_gb": round(usage.free / 1e9, 2)}
        return "pass" if usage.free >= MIN_FREE_BYTES else "warn"
    except OSError as exc:
        report["disk"] = {"path": path, "error": str(exc)}
        return "block"


def check_engine(report: dict) -> str:
    found = shutil.which("llama-cli")
    report["engine"] = {"llama-cli": found}
    if not found:
        return "block"
    code, out = run(["llama-cli", "--version"])
    report["engine"]["version"] = out.splitlines()[0] if out else "unknown"
    return "pass" if code == 0 else "warn"


def check_model(report: dict, model_path: str | None) -> str:
    if not model_path:
        report["model"] = {"checked": False,
                           "note": "pass --model to verify the model file"}
        return "warn"
    if not os.path.exists(model_path):
        report["model"] = {"checked": True, "present": False, "path": model_path}
        return "block"
    size = os.path.getsize(model_path)
    report["model"] = {"checked": True, "present": True, "path": model_path,
                       "size_bytes": size,
                       "expected_bytes": EXPECTED_MODEL_BYTES,
                       "size_matches": size == EXPECTED_MODEL_BYTES}
    return "pass" if size == EXPECTED_MODEL_BYTES else "warn"


def main() -> int:
    ap = argparse.ArgumentParser(description="EXP-001 read-only precheck (DGX Spark)")
    ap.add_argument("--model", default=None,
                    help="path to the Qwen2.5-7B-Instruct model file (optional)")
    ap.add_argument("--json", action="store_true", help="print only the JSON report")
    args = ap.parse_args()

    report: dict = {"experiment": "EXP-001", "precheck_version": "1.0",
                    "checks": {}}
    worst = "pass"
    for name, fn in [("gpu", check_gpu), ("cpu_os", check_cpu_os),
                     ("disk", lambda r: check_disk(r, args.model)),
                     ("engine", check_engine),
                     ("model", lambda r: check_model(r, args.model))]:
        try:
            result = fn(report)
        except Exception as exc:  # noqa: BLE001 - a failed check is a result
            report["checks"][name] = "block"
            report.setdefault("errors", {})[name] = str(exc)
            result = "block"
        report["checks"][name] = result
        if result == "block":
            worst = "block"
        elif result == "warn" and worst == "pass":
            worst = "warn"

    report["verdict"] = {"pass": "ready", "warn": "ready with warnings",
                         "block": "blocked"}[worst]
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if not args.json:
        print(f"\nVerdict: {report['verdict']} (exit "
              f"{ {'pass': 0, 'warn': 1, 'block': 2}[worst] })", file=sys.stderr)
    return {"pass": 0, "warn": 1, "block": 2}[worst]


if __name__ == "__main__":
    raise SystemExit(main())
