#!/usr/bin/env python3
"""EXP-001 stage A read-only precheck (protocol v2).

Read-only: prints a JSON report to stdout and writes nothing. It never
downloads, installs, loads a model, or changes any configuration.

Exit codes: 0 = pass, 1 = warn (usable but not a clean DGX Spark run),
2 = blocked (stage B must not start).

Report version 2 (MUSE-006-T4) adds, per file and per shard group:
GGUF magic-byte check, shard grouping with completeness, an optional
--expected-help-sha256 comparison, and an optional --out-dir disk check.
All version-1 fields are kept unchanged.

Usage:
    python precheck_v2.py --model-dir /path/to/models
        [--expected-help-sha256 <sha256>] [--out-dir /path/to/results]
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


# GGUF files start with the four magic bytes "GGUF" (llama.cpp gguf.h).
# A .gguf file without them is not a loadable GGUF model; the precheck
# reports it (warn) and the bench wrapper refuses to run it (blocked).
GGUF_MAGIC = b"GGUF"


def gguf_magic_ok(path):
    try:
        with open(path, "rb") as f:
            return f.read(4) == GGUF_MAGIC
    except OSError:
        return False


# Split GGUF models are named <base>-00001-of-00003.gguf (llama.cpp
# convention). group_shards() collects the files of one model into a group
# so the wrapper can verify every shard before running, not just the -m
# file. A single-file model is a group of one shard.
SHARD_RE = re.compile(
    r"^(?P<base>.+)-(?P<idx>\d{5})-of-(?P<total>\d{5})\.gguf$",
    re.IGNORECASE)


def group_shards(models):
    """Group precheck model records into shard groups.

    Returns a list of {"group", "shard_count_expected", "shards",
    "complete", "missing"} in first-seen order. "group" is the split
    base name, or the single file's name. "missing" lists the 1-based
    shard indices that are absent.
    """
    groups, order = {}, []
    for m in models:
        mm = SHARD_RE.match(m["filename"])
        if mm:
            key = (mm.group("base"), int(mm.group("total")))
            idx = int(mm.group("idx"))
        else:
            key = (m["filename"], 1)
            idx = 1
        if key not in groups:
            groups[key] = {"group": key[0],
                           "shard_count_expected": key[1],
                           "shards": [], "complete": False, "missing": []}
            order.append(key)
        groups[key]["shards"].append(m)
        groups[key].setdefault("_idx", set()).add(idx)
    out = []
    for key in order:
        g = groups[key]
        present = g.pop("_idx")
        total = g["shard_count_expected"]
        g["missing"] = [i for i in range(1, total + 1) if i not in present]
        g["complete"] = (len(g["shards"]) == total and not g["missing"])
        out.append(g)
    return out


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
    ap.add_argument("--expected-help-sha256", default=None,
                    help="if given, llama-bench --help output must hash to "
                         "this value, otherwise the engine check is blocked; "
                         "freeze this value on the first real run")
    ap.add_argument("--out-dir", default=None,
                    help="if given, also check free disk space here "
                         "(results directory)")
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
        if args.expected_help_sha256 is not None:
            if engine["help_sha256"] == args.expected_help_sha256:
                check("engine_help_sha", "pass",
                      "llama-bench --help matches the frozen SHA256")
            else:
                check("engine_help_sha", "blocked",
                      "llama-bench --help SHA256 %s does not match the "
                      "frozen value %s; engine version changed, do not run"
                      % (engine["help_sha256"],
                         args.expected_help_sha256))
        if rc == 0:
            check("engine", "pass",
                  "llama-bench found at %s; --list-devices exit 0" % bench)
        else:
            check("engine", "blocked",
                  "llama-bench --list-devices failed (rc=%s)" % rc)

    # --- model directory ----------------------------------------------------
    models, safetensors, shard_groups = [], [], []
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
                    "magic_ok": gguf_magic_ok(path),
                    "llama_cpp_loadable": True,
                })
                if quant == "unknown":
                    check("model_%s" % name, "warn",
                          "GGUF quant label not recognised in filename; "
                          "operator must confirm the quantisation")
                if not models[-1]["magic_ok"]:
                    check("model_%s" % name, "warn",
                          "file does not start with GGUF magic bytes; "
                          "it is not a valid GGUF model and the bench "
                          "wrapper will refuse to run it")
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
        shard_groups = group_shards(models)
        for g in shard_groups:
            if not g["complete"]:
                check("shards_%s" % g["group"], "warn",
                      "split model %s is incomplete: %d of %d shard(s) "
                      "present, missing %s; the bench wrapper will refuse "
                      "to run it" % (g["group"], len(g["shards"]),
                                     g["shard_count_expected"],
                                     g["missing"]))
        if safetensors:
            check("safetensors_present", "warn",
                  "%d safetensors file(s) present; not loadable by "
                  "llama.cpp, excluded from this experiment"
                  % len(safetensors))

    # --- disk ----------------------------------------------------------------
    disk = {"free_bytes": None, "out_dir_free_bytes": None}
    try:
        disk["free_bytes"] = shutil.disk_usage(model_dir).free
        if disk["free_bytes"] is not None and disk["free_bytes"] < 1 << 30:
            check("disk", "warn", "less than 1 GiB free in model dir")
        else:
            check("disk", "pass", "%d bytes free" % disk["free_bytes"])
    except OSError as e:
        check("disk", "warn", "disk usage unreadable: %s" % e)
    if args.out_dir is not None:
        # The results dir usually does not exist yet (the wrapper creates
        # it), so check the nearest existing ancestor instead.
        target = args.out_dir
        while not os.path.exists(target):
            parent = os.path.dirname(os.path.abspath(target))
            if parent == target:
                break
            target = parent
        try:
            disk["out_dir_free_bytes"] = shutil.disk_usage(target).free
            if disk["out_dir_free_bytes"] < 1 << 30:
                check("disk_out_dir", "warn",
                      "less than 1 GiB free under results dir %s "
                      "(checked %s)" % (args.out_dir, target))
            else:
                check("disk_out_dir", "pass",
                      "%d bytes free under results dir %s (checked %s)"
                      % (disk["out_dir_free_bytes"], args.out_dir, target))
        except OSError as e:
            check("disk_out_dir", "warn",
                  "results dir disk usage unreadable: %s" % e)

    statuses = [c["status"] for c in checks]
    if "blocked" in statuses:
        verdict, code = "blocked", 2
    elif "warn" in statuses:
        verdict, code = "warn", 1
    else:
        verdict, code = "pass", 0

    report = {
        "tool": "precheck_v2",
        "version": 2,
        "verdict": verdict,
        "gpu": gpu,
        "system": system,
        "engine": engine,
        "models": models,
        "shard_groups": shard_groups,
        "safetensors": safetensors,
        "disk": disk,
        "checks": checks,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
