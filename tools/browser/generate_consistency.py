"""Generate tools/browser/consistency.json from tools/capacity.py.

The JSON file is the shared contract between the Python calculators
and the browser implementation (docs/tools/browser/capacity.js).
Regenerate after any formula change and commit the result; the
Python test test_browser_consistency.py fails if the checked-in file
is stale, so a formula change cannot silently desync the two.

Usage: python tools/browser/generate_consistency.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from capacity import KVSpec, WeightSpec, kv_bytes, max_batch_for_kv, weight_bytes  # noqa: E402

WEIGHT_CASES = [
    {"params": 7_000_000_000, "dtype": "bf16"},
    {"params": 70_000_000_000, "dtype": "int4"},
    {"params": 70_000_000_000, "dtype": "fp8"},
    {"params": 46_700_000_000, "dtype": "bf16"},
    {"params": 7_000_000_000, "dtype": "int4", "metadata_fraction": 0.02},
    {"params": 8_000_000_000, "dtype": "bf16", "tied_embedding_params": 1_000_000_000},
    {"params": 1_000_000_000, "dtype": "fp16", "metadata_fraction": 0.01},
]

KV_CASES = [
    # Llama-3-70B GQA, batch 16, seq 4096.
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "batch": 16, "seq_len": 4096},
    # MHA reference, batch 8, seq 8192.
    {"layers": 32, "family": "mha", "q_heads": 32, "kv_heads": 32,
     "head_dim": 128, "dtype": "bf16", "batch": 8, "seq_len": 8192},
    # DeepSeek MLA, batch 32, seq 8192.
    {"layers": 61, "family": "mla", "latent_dim": 576, "dtype": "bf16",
     "batch": 32, "seq_len": 8192},
    # Sliding window: seq 32768, window 4096.
    {"layers": 32, "family": "gqa", "q_heads": 32, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "batch": 1, "seq_len": 32768,
     "sliding_window": 4096},
    # Paging + overhead: batch 7, seq 32768, window 4096, block 16, 5%.
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "batch": 7, "seq_len": 32768,
     "sliding_window": 4096, "paging_block_tokens": 16,
     "paging_overhead_fraction": 0.05},
    # FP8 KV cache.
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "fp8", "batch": 16, "seq_len": 4096},
]

MAXBATCH_CASES = [
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "seq_len": 4096,
     "kv_budget_bytes": 21_474_836_480},
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "seq_len": 32768,
     "sliding_window": 4096, "kv_budget_bytes": 21_474_836_480},
    {"layers": 80, "family": "gqa", "q_heads": 64, "kv_heads": 8,
     "head_dim": 128, "dtype": "bf16", "seq_len": 32768,
     "sliding_window": 4096, "paging_block_tokens": 16,
     "paging_overhead_fraction": 0.05,
     "kv_budget_bytes": 0},  # placeholder, replaced below
]

ERROR_CASES = [
    {"kind": "weights", "input": {"params": 1000, "tied_embedding_params": -1}},
    {"kind": "weights", "input": {"params": 1000, "tied_embedding_params": 1001}},
    {"kind": "kv", "input": {"layers": 32, "family": "gqa", "q_heads": 32,
                             "kv_heads": 6, "head_dim": 128}},
    {"kind": "kv", "input": {"layers": 32, "family": "gqa", "q_heads": 32,
                             "kv_heads": 8, "head_dim": 128,
                             "sliding_window": -1}},
    {"kind": "kv", "input": {"layers": 32, "family": "gqa", "q_heads": 0,
                             "kv_heads": 8, "head_dim": 128}},
]


def _kv_spec(case: dict) -> KVSpec:
    return KVSpec(
        layers=case["layers"], family=case["family"],
        q_heads=case.get("q_heads", 0), kv_heads=case.get("kv_heads", 0),
        head_dim=case.get("head_dim", 0),
        latent_dim=case.get("latent_dim", 0),
        dtype=case.get("dtype", "bf16"),
        sliding_window=case.get("sliding_window", 0))


def build() -> dict:
    weights = []
    for c in WEIGHT_CASES:
        r = weight_bytes(WeightSpec(
            params=c["params"], dtype=c.get("dtype", "bf16"),
            metadata_fraction=c.get("metadata_fraction", 0.0),
            tied_embedding_params=c.get("tied_embedding_params", 0)))
        weights.append({"input": c, "expected": {
            "bytes": r["bytes"], "GB": r["GB"], "GiB": r["GiB"]}})
    kv = []
    for c in KV_CASES:
        r = kv_bytes(_kv_spec(c), batch=c["batch"], seq_len=c["seq_len"],
                     paging_block_tokens=c.get("paging_block_tokens", 0),
                     paging_overhead_fraction=c.get(
                         "paging_overhead_fraction", 0.0))
        kv.append({"input": c, "expected": {
            "bytes": r["bytes"], "GB": r["GB"], "GiB": r["GiB"],
            "per_token_bytes": r["per_token_bytes"],
            "seq_effective": r["seq_effective"]}})
    # The paging max-batch budget is the exact KV cost of batch 7, so
    # the expected answer is 7 by construction (and the JS side must
    # agree with the Python side on that cost first).
    paging_cost = kv[4]["expected"]["bytes"]
    MAXBATCH_CASES[2]["kv_budget_bytes"] = paging_cost
    maxbatch = []
    for c in MAXBATCH_CASES:
        n = max_batch_for_kv(
            _kv_spec(c), seq_len=c["seq_len"],
            kv_budget_bytes=c["kv_budget_bytes"],
            paging_block_tokens=c.get("paging_block_tokens", 0),
            paging_overhead_fraction=c.get("paging_overhead_fraction", 0.0))
        maxbatch.append({"input": c, "expected": {"max_batch": n}})
    return {"weights": weights, "kv": kv, "maxbatch": maxbatch,
            "errors": ERROR_CASES}


def main() -> None:
    out = HERE / "consistency.json"
    out.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print(f"wrote {out} ({len(WEIGHT_CASES)} weights, {len(KV_CASES)} kv, "
          f"{len(MAXBATCH_CASES)} maxbatch, {len(ERROR_CASES)} errors)")


if __name__ == "__main__":
    main()
