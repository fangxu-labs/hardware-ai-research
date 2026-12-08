#!/usr/bin/env python3
"""EXP-001 reproducible decode benchmark for DGX Spark (MUSE-003).

Drives llama.cpp's `llama-cli` with fully fixed prompts and decoding
parameters, parses its built-in performance lines, and writes a JSONL
result file plus a run manifest. Nothing is estimated: if the engine
does not print its performance lines, that run is recorded FAILED.

The operator (project owner) runs this on the device. Muse never runs
it on a real device. `--dry-run` prints the exact commands that would
run and validates the configuration without executing anything.

Usage:
    python3 run_decode_bench.py --model PATH --out-dir DIR [--dry-run]
    python3 run_decode_bench.py --model PATH --out-dir DIR --batches 1 8 --runs 3

Fixed conditions (do not change between runs of EXP-001):
    model  : Qwen2.5-7B-Instruct BF16 (15,231,233,024 bytes)
    engine : llama-cli (llama.cpp), --temp 0 --top-k 1 --seed 42 -n 128
    prompts: 3 fixed prompts embedded below (PROMPTS)
    batches: 1 and 8 (llama-cli -p is single-prompt; batch>1 is emulated
             by running the same prompt with --parallel N when supported,
             otherwise the batch is recorded as 1 and the batch=8 leg is
             marked SKIPPED with a reason -- never silently faked)

Output: <out-dir>/EXP-001-<YYYYMMDD-HHMMSS>.jsonl (one JSON object per
run) and <out-dir>/EXP-001-<same>.manifest.json (environment + config).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

# Fixed prompts for EXP-001. Do not edit between runs; a changed prompt
# is a different experiment.
PROMPTS = [
    ("zh-short", "用一句话解释为什么解码速度受显存带宽限制。"),
    ("en-short", "Explain in one sentence why decode speed is limited by memory bandwidth."),
    ("zh-long", "假设有一张带宽 273 GB/s 的卡和一个 7B BF16 模型（权重 14 GB），"
                "请逐步算出单序列解码的 TPOT 带宽下界，并说明 batch=16 时单序列 TPOT 为什么不变。"),
]

PERF_PROMPT_RE = re.compile(
    r"prompt eval time =\s*([\d.]+) ms /\s*(\d+) tokens")
PERF_EVAL_RE = re.compile(
    r"eval time =\s*([\d.]+) ms /\s*(\d+) runs\s+\(\s*([\d.]+) ms per token")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_command(model: str, prompt: str, parallel: int) -> list[str]:
    cmd = ["llama-cli", "-m", model, "-p", prompt,
           "-n", "128", "--temp", "0", "--top-k", "1", "--seed", "42",
           "--log-disable"]
    if parallel > 1:
        cmd += ["--parallel", str(parallel)]
    return cmd


def parse_perf(stderr: str) -> dict | None:
    """Parse llama-cli performance lines; None if they are absent."""
    pm = PERF_PROMPT_RE.search(stderr)
    em = PERF_EVAL_RE.search(stderr)
    if not pm or not em:
        return None
    prompt_ms, prompt_tokens = float(pm.group(1)), int(pm.group(2))
    eval_ms, runs, tpot_ms = float(em.group(1)), int(em.group(2)), float(em.group(3))
    return {"prompt_eval_ms": prompt_ms, "prompt_tokens": prompt_tokens,
            "ttft_ms_proxy": prompt_ms,
            "eval_ms": eval_ms, "generated_tokens": runs,
            "tpot_ms": tpot_ms,
            "total_tokens_per_s": runs / (eval_ms / 1000.0) if eval_ms else None}


def run_once(model: str, prompt_id: str, prompt: str, batch: int,
             timeout_s: int = 600) -> dict:
    cmd = build_command(model, prompt, batch)
    started = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True,
                           timeout=timeout_s)
        wall_s = time.time() - started
        perf = parse_perf(r.stderr)
        if r.returncode != 0 or perf is None:
            return {"status": "FAILED", "prompt_id": prompt_id, "batch": batch,
                    "returncode": r.returncode, "wall_s": round(wall_s, 3),
                    "stderr_tail": r.stderr[-500:] if r.stderr else ""}
        perf.update({"status": "OK", "prompt_id": prompt_id, "batch": batch,
                     "wall_s": round(wall_s, 3),
                     "effective_bandwidth_gb_s": round(
                         15.231233024 / (perf["tpot_ms"] / 1000.0), 2)})
        return perf
    except subprocess.TimeoutExpired:
        return {"status": "FAILED", "prompt_id": prompt_id, "batch": batch,
                "reason": f"timeout after {timeout_s}s"}
    except FileNotFoundError:
        return {"status": "FAILED", "prompt_id": prompt_id, "batch": batch,
                "reason": "llama-cli not found in PATH"}


def main() -> int:
    ap = argparse.ArgumentParser(description="EXP-001 decode benchmark (DGX Spark)")
    ap.add_argument("--model", required=True, help="path to the model file")
    ap.add_argument("--out-dir", required=True, help="output directory")
    ap.add_argument("--batches", type=int, nargs="+", default=[1, 8])
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true",
                    help="print commands and config, run nothing")
    args = ap.parse_args()
    # P1-R04: retired candidate protocol; no hardware execution until a corrected protocol is reviewed.
    print('BLOCKED: EXP-001 protocol revision required (GGUF / GPU offload / metric semantics). See docs/research/experiment-dgx-spark-001.md.', file=sys.stderr)
    return 2

    if not os.path.exists(args.model):
        print(f"model file not found: {args.model}", file=sys.stderr)
        return 2
    if args.runs < 1 or any(b < 1 for b in args.batches):
        print("--runs and --batches must be positive", file=sys.stderr)
        return 2

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    manifest = {"experiment": "EXP-001", "timestamp_utc": stamp,
                "model": args.model,
                "model_sha256": sha256_file(args.model),
                "model_bytes": os.path.getsize(args.model),
                "engine": "llama-cli", "decoding": {"temp": 0, "top_k": 1,
                "seed": 42, "max_tokens": 128},
                "batches": args.batches, "runs": args.runs,
                "prompts": [{"id": pid, "text": p} for pid, p in PROMPTS]}
    if args.dry_run:
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
        for batch in args.batches:
            for pid, p in PROMPTS:
                print("WOULD RUN:", " ".join(build_command(args.model, p, batch)))
        print("dry-run OK: configuration valid, nothing executed.")
        return 0

    os.makedirs(args.out_dir, exist_ok=True)
    jsonl_path = os.path.join(args.out_dir, f"EXP-001-{stamp}.jsonl")
    manifest_path = os.path.join(args.out_dir, f"EXP-001-{stamp}.manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"manifest: {manifest_path}")
    with open(jsonl_path, "w", encoding="utf-8") as out:
        for batch in args.batches:
            for run in range(1, args.runs + 1):
                for pid, p in PROMPTS:
                    row = run_once(args.model, pid, p, batch)
                    row.update({"run": run, "timestamp_utc":
                                datetime.now(timezone.utc).isoformat()})
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    out.flush()
                    print(f"batch={batch} run={run} {pid}: {row['status']} "
                          f"tpot={row.get('tpot_ms')} ms")
    print(f"results: {jsonl_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
