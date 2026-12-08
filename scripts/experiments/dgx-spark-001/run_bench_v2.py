#!/usr/bin/env python3
"""EXP-001 stage B bench wrapper (protocol v2).

A thin wrapper around llama-bench. It builds ONE frozen command, runs it,
validates the JSON output, derives the protocol metrics, and writes a
manifest. It implements no benchmarking logic of its own.

Frozen command (do not change the parameters; changing them is a different
experiment):
    llama-bench -m <GGUF> -p 512 -n 128 -r 5 -o json -ngl <frozen>

Exit codes: 0 = passed (manifest complete), 2 = FAILED (manifest written
with status "failed" and a reason; nothing is estimated or filled in).

Usage:
    python run_bench_v2.py --model model.gguf --precheck precheck.json \
        --ngl -1 --out-dir results/run-001 [--llama-bench /path/llama-bench]
"""

import argparse
import hashlib
import json
import os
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


class BenchError(Exception):
    """A run failed validation; the manifest records the reason."""


def parse_bench_output(text, expected_filename, expected_bytes):
    """Validate llama-bench JSON output and derive the protocol metrics.

    Returns a dict with the pp/tg rows and derived metrics.
    Raises BenchError on any validation failure (never fills in defaults).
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
        if not isinstance(row["samples_ns"], list) or len(row["samples_ns"]) != REPETITIONS or any(not isinstance(v, (int, float)) or v <= 0 for v in row["samples_ns"]) or row["avg_ns"] <= 0:
            raise BenchError("%s row has no samples_ns" % label)

    filename = os.path.basename(str(tg_row["model_filename"]))
    if filename != expected_filename:
        raise BenchError("model_filename mismatch: bench=%r precheck=%r"
                         % (filename, expected_filename))
    if tg_row["model_size"] != expected_bytes:
        raise BenchError("model_size mismatch: bench=%r precheck=%r"
                         % (tg_row["model_size"], expected_bytes))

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
               "samples_ns": pp_row["samples_ns"]},
        "tg": {"avg_ts": tg_row["avg_ts"], "avg_ns": tg_row["avg_ns"],
               "stddev_ns": tg_row.get("stddev_ns"),
               "samples_ns": tg_row["samples_ns"]},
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
    ap.add_argument("--timeout", type=int, default=1800)
    args = ap.parse_args(argv)

    os.makedirs(args.out_dir, exist_ok=True)
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest = {
        "tool": "run_bench_v2",
        "version": 1,
        "protocol": "EXP-001 v2",
        "started_utc": started,
        "status": "failed",
        "reason": None,
        "command": None,
        "model": None,
        "ngl": args.ngl,
        "results": None,
        "raw_output_file": "llama-bench-raw.json",
    }

    def finish(code):
        manifest["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                 time.gmtime())
        with open(os.path.join(args.out_dir, "manifest.json"), "w") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
        return code

    try:
        with open(args.precheck) as f:
            pre = json.load(f)
        if pre.get("verdict") != "pass":
            raise BenchError("precheck not passed")
        model_name = os.path.basename(args.model)
        record = next((m for m in pre.get("models", [])
                       if m["filename"] == model_name), None)
        if record is None:
            raise BenchError("model %r not in precheck report" % model_name)
        if not os.path.isfile(args.model):
            raise BenchError("model file missing: %s" % args.model)
        actual_bytes = os.path.getsize(args.model)
        if actual_bytes != record["bytes"]:
            raise BenchError("model size changed since precheck: %d != %d"
                             % (actual_bytes, record["bytes"]))
        actual_sha = sha256_of(args.model)
        if actual_sha != record["sha256"]:
            raise BenchError("model SHA256 changed since precheck")
        manifest["model"] = {
            "filename": record["filename"],
            "bytes": record["bytes"],
            "sha256": record["sha256"],
            "quant": record["quant"],
        }

        cmd = [args.llama_bench, "-m", args.model,
               "-p", str(N_PROMPT), "-n", str(N_GEN),
               "-r", str(REPETITIONS), "-o", "json",
               "-ngl", str(args.ngl)]
        manifest["command"] = cmd
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=args.timeout)
        except subprocess.TimeoutExpired:
            raise BenchError("llama-bench timed out after %ds"
                             % args.timeout)
        except OSError as e:
            raise BenchError("could not run llama-bench: %s" % e)
        with open(os.path.join(args.out_dir, "llama-bench-raw.json"), "w") as f:
            f.write(r.stdout)
        with open(os.path.join(args.out_dir, "llama-bench-stderr.log"), "w") as f:
            f.write(r.stderr)
        if r.returncode != 0:
            raise BenchError("llama-bench exit code %d; see stderr log"
                             % r.returncode)

        results = parse_bench_output(r.stdout, model_name, record["bytes"])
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
        return finish(0)
    except BenchError as e:
        manifest["reason"] = str(e)
        print("FAILED: %s" % e, file=sys.stderr)
        return finish(2)


if __name__ == "__main__":
    print("BLOCKED: real EXP-001 v2 execution not authorized; fixture tests import main.", file=sys.stderr)
    raise SystemExit(2)
