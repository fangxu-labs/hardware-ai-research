#!/usr/bin/env python3
"""EXP-001 stage B bench wrapper (protocol v2).

A thin wrapper around llama-bench. It builds ONE frozen command, runs it,
validates the JSON output, derives the protocol metrics, and writes a
manifest. It implements no benchmarking logic of its own.

Frozen command (do not change the parameters; changing them is a different
experiment):
    llama-bench -m <GGUF> -p 512 -n 128 -r 5 -o json -ngl <frozen>

Manifest version 2 (MUSE-006-T4) records: the precheck report reference
(file SHA256, verdict, version), the frozen command, the environment
(OS, machine, Python, bench path, --help SHA256 as recorded by precheck),
the model with ALL shards (bytes + SHA256 each), requested vs actual GPU
offload layers (actual parsed from the engine's stderr load log; null when
the log carries no such evidence), the engine exit code, the raw output and
stderr files with their SHA256, the operator, and start/finish timestamps
with wall-clock duration. A passed run additionally writes performance.json
with the derived metrics and per-sample statistics. A failed run writes the
manifest (status "failed" + reason) and no performance.json: nothing is
estimated or filled in.

Exit codes: 0 = passed (manifest complete), 2 = FAILED (manifest written
with status "failed" and a reason; nothing is estimated or filled in).

Usage:
    python run_bench_v2.py --model model.gguf --precheck precheck.json \
        --ngl -1 --out-dir results/run-001 [--llama-bench /path/llama-bench]
        [--operator alice] [--timeout 1800]
"""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import time

REQUIRED_FIELDS = (
    "build_commit", "model_filename", "model_size", "model_n_params",
    "n_gpu_layers", "test_time", "avg_ns", "avg_ts", "samples_ns",
)

# Frozen protocol parameters.
N_PROMPT = 512
N_GEN = 128
REPETITIONS = 5


# Manifest version written by this wrapper. Version 2 adds the precheck
# reference, environment, full shard list, requested-vs-actual offload,
# exit code, raw/stderr file hashes, operator and wall-clock duration.
MANIFEST_VERSION = 2

# The bench wrapper's own --timeout is a harness parameter, not part of
# the frozen command; it only bounds how long the wrapper waits.
DEFAULT_TIMEOUT = 1800


class BenchError(Exception):
    """A run failed validation; the manifest records the reason."""


# Pattern for the actual offload evidence in the engine's stderr load log.
# PROVISIONAL: this pattern has NOT been verified against a real llama.cpp
# load log (no real run has happened). If the pattern is absent from the
# log, ngl_actual stays null and the run is recorded as "actual offload
# unverified" — never guessed from the requested value. The first real run
# must confirm or correct this pattern in the protocol document.
OFFLOAD_RE = re.compile(
    r"offloaded\s+(\d+)\s*/\s*(\d+)\s+layers?\s+to\s+GPU",
    re.IGNORECASE)


def parse_offload_log(stderr_text):
    """Extract actual offloaded layers from an engine stderr load log.

    Returns (actual_layers, total_layers) for the LAST matching line, or
    None when no line matches. Returning None is a valid outcome: it means
    "actual offload unverified", not zero layers.
    """
    if not stderr_text:
        return None
    found = None
    for line in stderr_text.splitlines():
        m = OFFLOAD_RE.search(line)
        if m:
            found = (int(m.group(1)), int(m.group(2)))
    return found


def _sample_stats(samples):
    """Mean/stddev/min/max of one samples_ns list (never estimates)."""
    mean = statistics.fmean(samples)
    std = statistics.stdev(samples) if len(samples) > 1 else 0.0
    return {
        "n": len(samples),
        "mean_ns": mean,
        "stddev_ns": std,
        "stddev_over_mean": std / mean if mean else None,
        "min_ns": min(samples),
        "max_ns": max(samples),
    }


def parse_bench_output(text, expected_filename, expected_bytes,
                       expected_ngl=None):
    """Validate llama-bench JSON output and derive the protocol metrics.

    Returns a dict with the pp/tg rows and derived metrics.
    Raises BenchError on any validation failure (never fills in defaults).
    When expected_ngl is given, the tg row's n_gpu_layers must equal it:
    the JSON field records the REQUESTED value, so a mismatch means the
    engine did not run the frozen command.
    """
    if not text or not text.strip():
        raise BenchError("empty stdout from llama-bench")
    try:
        rows = json.loads(text)
    except json.JSONDecodeError as e:
        raise BenchError("stdout is not valid JSON: %s" % e)
    if not isinstance(rows, list) or not rows:
        raise BenchError("stdout JSON is not a non-empty list")

    pp_row = tg_row = None
    for row in rows:
        if not isinstance(row, dict):
            raise BenchError("a JSON row is not an object")
        if row.get("n_prompt") == N_PROMPT and row.get("n_gen") == 0:
            pp_row = row
        elif row.get("n_prompt") == 0 and row.get("n_gen") == N_GEN:
            tg_row = row
    if pp_row is None:
        raise BenchError("no prompt-processing row (p=%d, n=0)" % N_PROMPT)
    if tg_row is None:
        raise BenchError("no text-generation row (p=%d, n=%d)"
                         % (0, N_GEN))

    for label, row in (("pp", pp_row), ("tg", tg_row)):
        for field in REQUIRED_FIELDS:
            if field not in row:
                raise BenchError("%s row is missing field %r" % (label, field))
        samples = row["samples_ns"]
        if not isinstance(samples, list):
            raise BenchError("%s row samples_ns is not a list" % label)
        if len(samples) != REPETITIONS:
            raise BenchError("%s row has %d samples, expected %d"
                             % (label, len(samples), REPETITIONS))
        if any(not isinstance(v, (int, float)) or isinstance(v, bool)
               or v <= 0 for v in samples):
            raise BenchError("%s row samples_ns contains a non-positive "
                             "or non-numeric value" % label)
        if not isinstance(row["avg_ns"], (int, float)) or row["avg_ns"] <= 0:
            raise BenchError("%s row avg_ns is not a positive number" % label)
        if not isinstance(row["avg_ts"], (int, float)) or row["avg_ts"] <= 0:
            raise BenchError("%s row avg_ts is not a positive number" % label)

    # The pp and tg rows must come from the same run: same engine commit,
    # same model file, same model size. A mismatch means the output mixes
    # two runs and must not be trusted.
    for field in ("build_commit", "model_filename", "model_size"):
        if pp_row[field] != tg_row[field]:
            raise BenchError("pp/tg rows disagree on %s: %r != %r"
                             % (field, pp_row[field], tg_row[field]))

    filename = os.path.basename(str(tg_row["model_filename"]))
    if filename != expected_filename:
        raise BenchError("model_filename mismatch: bench=%r precheck=%r"
                         % (filename, expected_filename))
    if tg_row["model_size"] != expected_bytes:
        raise BenchError("model_size mismatch: bench=%r precheck=%r"
                         % (tg_row["model_size"], expected_bytes))
    if expected_ngl is not None and tg_row["n_gpu_layers"] != expected_ngl:
        raise BenchError("n_gpu_layers mismatch: bench=%r requested=%r; "
                         "the engine did not run the frozen -ngl value"
                         % (tg_row["n_gpu_layers"], expected_ngl))

    # avg_ns is the average TOTAL test time per repetition (ns) — verified
    # against the llama-bench README's own CSV example:
    #   pp 512 at 7285.68 t/s -> avg_ns 70285660 (= 512/7285.68 s)
    #   tg 128 at 119.92 t/s -> avg_ns 1067431600 (= 128/119.92 s)
    # TPOT is therefore avg_ns / n_gen, not avg_ns itself.
    tpot_ms = tg_row["avg_ns"] / 1e6 / N_GEN
    apparent_gb_s = tg_row["model_size"] / (tpot_ms / 1000.0) / 1e9
    return {
        "pp": {"avg_ts": pp_row["avg_ts"], "avg_ns": pp_row["avg_ns"],
               "stddev_ns": pp_row.get("stddev_ns"),
               "samples_ns": pp_row["samples_ns"],
               "samples_stats": _sample_stats(pp_row["samples_ns"])},
        "tg": {"avg_ts": tg_row["avg_ts"], "avg_ns": tg_row["avg_ns"],
               "stddev_ns": tg_row.get("stddev_ns"),
               "samples_ns": tg_row["samples_ns"],
               "samples_stats": _sample_stats(tg_row["samples_ns"])},
        "tpot_ms_per_token": tpot_ms,
        "total_throughput_tokens_per_s": tg_row["avg_ts"],
        "apparent_weight_throughput_gb_s": apparent_gb_s,
        "apparent_note": "APPARENT, not measured DRAM bandwidth: "
                         "model_size / TPOT assumes one full model read "
                         "per generated token.",
        "engine": {
            "build_commit": tg_row["build_commit"],
            "build_number": tg_row.get("build_number"),
            "cpu_info": tg_row.get("cpu_info"),
            "gpu_info": tg_row.get("gpu_info"),
            "backends": tg_row.get("backends"),
            "n_gpu_layers_requested": tg_row["n_gpu_layers"],
            "model_type": tg_row.get("model_type"),
            "model_n_params": tg_row["model_n_params"],
        },
    }


# Fields every manifest must carry (data/experiment-manifest.schema.json
# is the canonical contract; this mirror keeps the wrapper free of a
# jsonschema dependency so a bad manifest is caught at write time).
MANIFEST_REQUIRED = (
    "tool", "manifest_version", "protocol", "started_utc", "finished_utc",
    "duration_seconds", "status", "reason", "operator", "command",
    "command_string", "exit_code", "ngl_requested", "ngl_actual",
    "ngl_actual_source", "ngl_actual_unverified_reason",
    "precheck", "environment", "model", "results",
    "raw_output", "stderr_log", "performance_file",
)


def validate_manifest(manifest):
    """Check a manifest dict against the required-field contract.

    Raises BenchError listing the first problem found. This is a
    structural check only; tests validate produced manifests against
    data/experiment-manifest.schema.json with jsonschema.
    """
    for field in MANIFEST_REQUIRED:
        if field not in manifest:
            raise BenchError("manifest is missing required field %r" % field)
    if manifest["status"] not in ("passed", "failed"):
        raise BenchError("manifest status must be 'passed' or 'failed'")
    if manifest["status"] == "passed" and manifest["results"] is None:
        raise BenchError("passed manifest must carry results")
    if manifest["status"] == "failed" and not manifest["reason"]:
        raise BenchError("failed manifest must carry a reason")
    if manifest["status"] == "passed" and manifest["exit_code"] != 0:
        raise BenchError("passed manifest must have exit_code 0")
    if manifest["ngl_actual"] is not None and manifest["ngl_actual_source"] is None:
        raise BenchError("ngl_actual set without ngl_actual_source")
    if manifest["ngl_actual"] is None and not manifest["ngl_actual_unverified_reason"]:
        raise BenchError("ngl_actual null without an unverified reason")


def build_performance_record(manifest, results, wall_seconds):
    """Build the standalone performance record for a PASSED run.

    Only derived metrics and per-sample statistics; no estimation, no
    filled-in values. Never called for a failed run.
    """
    tg_stats = results["tg"]["samples_stats"]
    pp_stats = results["pp"]["samples_stats"]
    return {
        "protocol": manifest["protocol"],
        "status": "passed",
        "model_filename": manifest["model"]["filename"],
        "model_bytes": manifest["model"]["bytes"],
        "quant": manifest["model"]["quant"],
        "ngl_requested": manifest["ngl_requested"],
        "ngl_actual": manifest["ngl_actual"],
        "ngl_actual_source": manifest["ngl_actual_source"],
        "tpot_ms_per_token": results["tpot_ms_per_token"],
        "total_throughput_tokens_per_s":
            results["total_throughput_tokens_per_s"],
        "prompt_processing_tokens_per_s": results["pp"]["avg_ts"],
        "apparent_weight_throughput_gb_s":
            results["apparent_weight_throughput_gb_s"],
        "apparent_note": results["apparent_note"],
        "samples": {"tg": tg_stats, "pp": pp_stats},
        "stability": {
            "tg_stddev_over_mean": tg_stats["stddev_over_mean"],
            "threshold": 0.20,
            "verdict": ("stable" if tg_stats["stddev_over_mean"] is not None
                        and tg_stats["stddev_over_mean"] <= 0.20
                        else "unstable"),
        },
        "wall_time_seconds": wall_seconds,
        "started_utc": manifest["started_utc"],
        "finished_utc": manifest["finished_utc"],
    }


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description="EXP-001 v2 bench wrapper")
    ap.add_argument("--model", required=True, help="GGUF model file")
    ap.add_argument("--precheck", required=True,
                    help="precheck_v2 JSON report file")
    ap.add_argument("--ngl", required=True, type=int,
                    help="frozen -ngl value (GPU layers to offload)")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--llama-bench", default="llama-bench")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help="harness wait bound in seconds; NOT part of the "
                         "frozen command")
    ap.add_argument("--operator", default="unknown",
                    help="name of the person running the experiment; "
                         "recorded verbatim, never defaulted to a real name")
    args = ap.parse_args(argv)

    os.makedirs(args.out_dir, exist_ok=True)
    started_mono = time.monotonic()
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest = {
        "tool": "run_bench_v2",
        "manifest_version": MANIFEST_VERSION,
        "protocol": "EXP-001 v2",
        "started_utc": started,
        "finished_utc": None,
        "duration_seconds": None,
        "status": "failed",
        "reason": None,
        "operator": args.operator,
        "command": None,
        "command_string": None,
        "exit_code": None,
        "ngl_requested": args.ngl,
        "ngl_actual": None,
        "ngl_actual_source": None,
        "ngl_actual_unverified_reason":
            "offload evidence not parsed: the run did not produce an "
            "engine stderr log to parse",
        "precheck": None,
        "environment": None,
        "model": None,
        "results": None,
        "raw_output": {"file": None, "sha256": None},
        "stderr_log": {"file": None, "sha256": None},
        "performance_file": None,
    }

    def finish(code):
        manifest["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                 time.gmtime())
        manifest["duration_seconds"] = round(time.monotonic() - started_mono, 3)
        try:
            validate_manifest(manifest)
        except BenchError as e:
            manifest["status"] = "failed"
            manifest["reason"] = "manifest validation failed: %s" % e
            manifest["results"] = None
            manifest["performance_file"] = None
            code = 2
        with open(os.path.join(args.out_dir, "manifest.json"), "w") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
        if manifest["status"] == "passed":
            perf = build_performance_record(
                manifest, manifest["results"],
                manifest["duration_seconds"])
            with open(os.path.join(args.out_dir, "performance.json"),
                      "w") as f:
                json.dump(perf, f, indent=2, ensure_ascii=False)
        return code

    try:
        with open(args.precheck, "rb") as f:
            pre_bytes = f.read()
        try:
            pre = json.loads(pre_bytes)
        except json.JSONDecodeError as e:
            raise BenchError("precheck file is not valid JSON: %s" % e)
        if pre.get("tool") != "precheck_v2":
            raise BenchError("precheck file is not a precheck_v2 report")
        if not isinstance(pre.get("version"), int) or pre["version"] < 1:
            raise BenchError("precheck report has no usable version")
        if pre.get("verdict") != "pass":
            raise BenchError("precheck not passed")
        manifest["precheck"] = {
            "file": os.path.basename(args.precheck),
            "sha256": hashlib.sha256(pre_bytes).hexdigest(),
            "verdict": pre["verdict"],
            "version": pre["version"],
        }
        manifest["environment"] = {
            "os": platform.platform(),
            "machine": platform.machine(),
            "python": platform.python_version(),
            "llama_bench": shutil.which(args.llama_bench) or args.llama_bench,
            "help_sha256": (pre.get("engine") or {}).get("help_sha256"),
        }

        model_name = os.path.basename(args.model)
        record = next((m for m in pre.get("models", [])
                       if m["filename"] == model_name), None)
        if record is None:
            raise BenchError("model %r not in precheck report" % model_name)
        if not os.path.isfile(args.model):
            raise BenchError("model file missing: %s" % args.model)
        # The wrapper checks the GGUF magic itself, so it does not depend
        # on the precheck report's version for this guard.
        with open(args.model, "rb") as f:
            if f.read(4) != b"GGUF":
                raise BenchError("model file lacks GGUF magic bytes: %s"
                                 % args.model)
        if record.get("magic_ok") is False:
            raise BenchError("precheck reports model lacks GGUF magic bytes")
        actual_bytes = os.path.getsize(args.model)
        if actual_bytes != record["bytes"]:
            raise BenchError("model size changed since precheck: %d != %d"
                             % (actual_bytes, record["bytes"]))
        actual_sha = sha256_of(args.model)
        if actual_sha != record["sha256"]:
            raise BenchError("model SHA256 changed since precheck")

        # Full shard verification (G2): if the model belongs to a split
        # group recorded by the precheck, EVERY shard must be present and
        # hash-identical; a missing or changed shard fails the run.
        # Version-1 precheck reports have no shard_groups; then the single
        # -m file is the whole model.
        shards = []
        group = next(
            (g for g in pre.get("shard_groups", [])
             if any(s["filename"] == model_name
                    for s in g.get("shards", []))),
            None)
        model_dir = os.path.dirname(os.path.abspath(args.model))
        if group is not None:
            if not group.get("complete"):
                raise BenchError("split model %r is incomplete: missing "
                                 "shard(s) %s"
                                 % (group.get("group"),
                                    group.get("missing")))
            for s in group["shards"]:
                spath = os.path.join(model_dir, s["filename"])
                if not os.path.isfile(spath):
                    raise BenchError("shard file missing: %s" % s["filename"])
                if os.path.getsize(spath) != s["bytes"]:
                    raise BenchError("shard size changed since precheck: %s"
                                     % s["filename"])
                if sha256_of(spath) != s["sha256"]:
                    raise BenchError("shard SHA256 changed since precheck: %s"
                                     % s["filename"])
                shards.append({"filename": s["filename"],
                               "bytes": s["bytes"],
                               "sha256": s["sha256"],
                               "quant": s.get("quant")})
        else:
            shards.append({"filename": record["filename"],
                           "bytes": record["bytes"],
                           "sha256": record["sha256"],
                           "quant": record["quant"]})
        manifest["model"] = {
            "filename": record["filename"],
            "bytes": record["bytes"],
            "sha256": record["sha256"],
            "quant": record["quant"],
            "magic_ok": True,
            "shards": shards,
        }

        cmd = [args.llama_bench, "-m", args.model,
               "-p", str(N_PROMPT), "-n", str(N_GEN),
               "-r", str(REPETITIONS), "-o", "json",
               "-ngl", str(args.ngl)]
        manifest["command"] = cmd
        manifest["command_string"] = " ".join(cmd)
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=args.timeout)
        except subprocess.TimeoutExpired:
            raise BenchError("llama-bench timed out after %ds"
                             % args.timeout)
        except OSError as e:
            raise BenchError("could not run llama-bench: %s" % e)
        manifest["exit_code"] = r.returncode
        raw_path = os.path.join(args.out_dir, "llama-bench-raw.json")
        err_path = os.path.join(args.out_dir, "llama-bench-stderr.log")
        with open(raw_path, "w") as f:
            f.write(r.stdout)
        with open(err_path, "w") as f:
            f.write(r.stderr)
        manifest["raw_output"] = {"file": "llama-bench-raw.json",
                                  "sha256": sha256_of(raw_path)}
        manifest["stderr_log"] = {"file": "llama-bench-stderr.log",
                                  "sha256": sha256_of(err_path)}

        # Actual offload (G1): parsed from the engine's stderr load log.
        # Absence of evidence is recorded as unverified, never as zero.
        offload = parse_offload_log(r.stderr)
        if offload is not None:
            manifest["ngl_actual"] = offload[0]
            manifest["ngl_actual_source"] = "stderr-log"
            manifest["ngl_actual_unverified_reason"] = None
        else:
            manifest["ngl_actual"] = None
            manifest["ngl_actual_source"] = None
            manifest["ngl_actual_unverified_reason"] = (
                "no offload evidence found in the engine stderr log; "
                "actual offloaded layers unverified (requested value "
                "recorded separately as ngl_requested)")

        if r.returncode != 0:
            raise BenchError("llama-bench exit code %d; see stderr log"
                             % r.returncode)

        results = parse_bench_output(r.stdout, model_name, record["bytes"],
                                     expected_ngl=args.ngl)
        samples = results["tg"]["samples_ns"]
        mean = statistics.fmean(samples)
        std = statistics.stdev(samples) if len(samples) > 1 else 0.0
        results["tg"]["samples_stddev_over_mean"] = std / mean if mean else None
        if std / mean > 0.20:
            raise BenchError("tg samples unstable: stddev/mean = %.3f > 0.20; "
                             "re-run and record the cause, do not drop "
                             "outliers" % (std / mean))
        manifest["status"] = "passed"
        manifest["results"] = results
        manifest["performance_file"] = "performance.json"
        return finish(0)
    except BenchError as e:
        manifest["reason"] = str(e)
        print("FAILED: %s" % e, file=sys.stderr)
        return finish(2)


if __name__ == "__main__":
    print("BLOCKED: real EXP-001 v2 execution not authorized; fixture tests import main.", file=sys.stderr)
    raise SystemExit(2)
