#!/usr/bin/env python3
"""EXP-001 stage A read-only precheck (protocol v2).

Read-only: prints a JSON report to stdout and writes nothing. It never
downloads, installs, loads a model, or changes any configuration.

Exit codes: 0 = pass, 1 = warn (usable but not a clean DGX Spark run),
2 = blocked (stage B must not start).

Usage:
    python precheck_v2.py --model-dir /path/to/models
"""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys

# Quant labels recognised in GGUF filenames (llama.cpp naming convention).
# A file without a recognised label is reported as "unknown" and must be
# confirmed by the operator; the label is never guessed from the size.
QUANT_LABELS = (
    "Q2_K", "Q3_K_S", "Q3_K_M", "Q3_K_L", "Q4_0", "Q4_1",
    "Q4_K_S", "Q4_K_M", "Q5_0", "Q5_1", "Q5_K_S", "Q5_K_M",
    "Q6_K", "Q8_0", "F16", "BF16", "F32",
    "IQ1_S", "IQ1_M", "IQ2_XXS", "IQ2_XS", "IQ2_S", "IQ3_XXS",
    "IQ3_S", "IQ4_NL", "IQ4_XS",
)


def quant_from_filename(name):
    stem = name.rsplit(".", 1)[0].upper()
    for label in QUANT_LABELS:
        if re.search(r"(^|[-_.])" + re.escape(label) + r"([-_.]|$)", stem):
            return label
    return "unknown"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_capture(argv, timeout=60):
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, "", str(e)


def main(argv=None):
    ap = argparse.ArgumentParser(description="EXP-001 v2 read-only precheck")
    ap.add_argument("--model-dir", required=True,
                    help="directory holding candidate GGUF model files")
    args = ap.parse_args(argv)

    checks = []  # each: {"name", "status": pass|warn|blocked, "detail"}

    def check(name, status, detail):
        checks.append({"name": name, "status": status, "detail": detail})

    # --- GPU ---------------------------------------------------------------
    gpu = {"nvidia_smi": False, "model": None, "driver": None,
           "memory_total_bytes": None}
    rc, out, _ = run_capture(["nvidia-smi",
                              "--query-gpu=name,driver_version,memory.total",
                              "--format=csv,noheader"])
    if rc == 0 and out.strip():
        gpu["nvidia_smi"] = True
        fields = [f.strip() for f in out.strip().splitlines()[0].split(",")]
        gpu["model"] = fields[0] if len(fields) > 0 else None
        gpu["driver"] = fields[1] if len(fields) > 1 else None
        mem = fields[2] if len(fields) > 2 else None
        if mem and mem.endswith("MiB"):
            try:
                gpu["memory_total_bytes"] = int(mem[:-3].strip()) * 1024 * 1024
            except ValueError:
                pass
        if gpu["model"] and "GB10" in gpu["model"]:
            check("gpu", "pass", "GB10 GPU present: %s" % gpu["model"])
        elif gpu["model"]:
            check("gpu", "warn",
                  "GPU present but not a GB10: %s (run would not be a "
                  "DGX Spark result)" % gpu["model"])
        else:
            check("gpu", "blocked", "nvidia-smi output unreadable")
    else:
        check("gpu", "blocked", "nvidia-smi not available or no GPU")

    # --- CPU / system -------------------------------------------------------
    system = {"machine": platform.machine(), "cpu": platform.processor(),
              "os": platform.platform(), "python": platform.python_version()}
    if system["machine"] == "aarch64":
        check("system", "pass", "aarch64, %s" % system["os"])
    else:
        check("system", "warn",
              "machine is %s, not aarch64 (not a DGX Spark host)"
              % system["machine"])

    # --- engine -------------------------------------------------------------
    engine = {"llama_bench": None, "list_devices_rc": None,
              "list_devices_output": None, "help_sha256": None}
    bench = shutil.which("llama-bench")
    engine["llama_bench"] = bench
    if bench is None:
        check("engine", "blocked", "llama-bench not found in PATH")
    else:
        rc, out, _ = run_capture([bench, "--list-devices"])
        engine["list_devices_rc"] = rc
        engine["list_devices_output"] = out.strip()[:2000]
        rc2, out2, _ = run_capture([bench, "--help"])
        if rc2 == 0:
            engine["help_sha256"] = hashlib.sha256(
                out2.encode()).hexdigest()
        if rc == 0:
            check("engine", "pass",
                  "llama-bench found at %s; --list-devices exit 0" % bench)
        else:
            check("engine", "blocked",
                  "llama-bench --list-devices failed (rc=%s)" % rc)

    # --- model directory ----------------------------------------------------
    models, safetensors = [], []
    model_dir = args.model_dir
    if not os.path.isdir(model_dir):
        check("model_dir", "blocked", "not a directory: %s" % model_dir)
    else:
        for name in sorted(os.listdir(model_dir)):
            path = os.path.join(model_dir, name)
            if not os.path.isfile(path):
                continue
            low = name.lower()
            if low.endswith(".gguf"):
                quant = quant_from_filename(name)
                models.append({
                    "filename": name,
                    "bytes": os.path.getsize(path),
                    "sha256": sha256_of(path),
                    "quant": quant,
                    "llama_cpp_loadable": True,
                })
                if quant == "unknown":
                    check("model_%s" % name, "warn",
                          "GGUF quant label not recognised in filename; "
                          "operator must confirm the quantisation")
            elif low.endswith(".safetensors"):
                safetensors.append({
                    "filename": name,
                    "bytes": os.path.getsize(path),
                    "llama_cpp_loadable": False,
                    "note": "llama.cpp cannot load safetensors; "
                            "needs a separate protocol",
                })
        if models:
            check("model_dir", "pass",
                  "%d GGUF file(s) found" % len(models))
        else:
            check("model_dir", "blocked",
                  "no .gguf file in %s" % model_dir)
        if safetensors:
            check("safetensors_present", "warn",
                  "%d safetensors file(s) present; not loadable by "
                  "llama.cpp, excluded from this experiment"
                  % len(safetensors))

    # --- disk ----------------------------------------------------------------
    disk = {"free_bytes": None}
    try:
        disk["free_bytes"] = shutil.disk_usage(model_dir).free
        if disk["free_bytes"] is not None and disk["free_bytes"] < 1 << 30:
            check("disk", "warn", "less than 1 GiB free in model dir")
        else:
            check("disk", "pass", "%d bytes free" % disk["free_bytes"])
    except OSError as e:
        check("disk", "warn", "disk usage unreadable: %s" % e)

    statuses = [c["status"] for c in checks]
    if "blocked" in statuses:
        verdict, code = "blocked", 2
    elif "warn" in statuses:
        verdict, code = "warn", 1
    else:
        verdict, code = "pass", 0

    report = {
        "tool": "precheck_v2",
        "version": 1,
        "verdict": verdict,
        "gpu": gpu,
        "system": system,
        "engine": engine,
        "models": models,
        "safetensors": safetensors,
        "disk": disk,
        "checks": checks,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
