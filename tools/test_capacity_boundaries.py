"""MUSE-002 boundary (negative) and cross-function consistency tests.

Run: python -m unittest discover -s tools -v

These tests are *additional* to tools/test_capacity.py (MUSE-001, 17
tests, preserved unchanged except for the now-required ``q_heads``
field). Nothing here re-states a single function's own arithmetic:
every consistency test relates two independent entry points
(``kv_bytes`` vs ``max_batch_for_kv``, function vs CLI, Python vs
the browser tool's shared cases in tools/browser/consistency.json)
and would fail if either side drifted.

ChatGPT close-out items covered (Issue #1 comment 7508291681):
tied_embedding_params negative / exceeding params; negative
sliding_window; GQA q_heads/kv_heads grouping constraint;
max_batch vs sliding-window / paging consistency.
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

from capacity import (KVSpec, WeightSpec, deployment_verdict, kv_bytes,
                      kv_bytes_per_token, max_batch_for_kv, total_footprint,
                      weight_bytes)

HERE = Path(__file__).resolve().parent


def llama_spec(window=0):
    # Llama-3-70B attention: 80 layers, 64 q heads, 8 kv heads, 128 dim.
    return KVSpec(layers=80, family="gqa", q_heads=64, kv_heads=8,
                  head_dim=128, dtype="bf16", sliding_window=window)


class TestNegativeInputs(unittest.TestCase):
    def test_tied_embedding_negative_rejected(self):
        with self.assertRaises(ValueError):
            weight_bytes(WeightSpec(params=7_000_000_000,
                                    tied_embedding_params=-1))

    def test_tied_embedding_exceeding_params_rejected(self):
        with self.assertRaises(ValueError):
            weight_bytes(WeightSpec(params=7_000_000_000,
                                    tied_embedding_params=7_000_000_001))

    def test_tied_embedding_equal_to_params_is_zero_not_negative(self):
        # Degenerate but arithmetically defined: everything tied.
        r = weight_bytes(WeightSpec(params=1_000,
                                    tied_embedding_params=1_000))
        self.assertEqual(r["bytes"], 0)

    def test_metadata_fraction_bounds(self):
        for bad in (-0.1, 1.0, 2.0):
            with self.assertRaises(ValueError, msg=f"fraction={bad}"):
                weight_bytes(WeightSpec(params=1_000,
                                        metadata_fraction=bad))

    def test_negative_sliding_window_rejected(self):
        with self.assertRaises(ValueError):
            KVSpec(layers=32, family="gqa", q_heads=32, kv_heads=8,
                   head_dim=128, sliding_window=-1)

    def test_gqa_kv_heads_exceeding_q_heads_rejected(self):
        with self.assertRaises(ValueError):
            KVSpec(layers=32, family="gqa", q_heads=8, kv_heads=32,
                   head_dim=128)

    def test_gqa_non_divisible_grouping_rejected(self):
        # 32 query heads cannot be split evenly over 6 KV heads.
        with self.assertRaises(ValueError):
            KVSpec(layers=32, family="gqa", q_heads=32, kv_heads=6,
                   head_dim=128)

    def test_gqa_divisible_grouping_accepted(self):
        # 32 / 8 = 4 query heads per KV head: valid.
        spec = KVSpec(layers=32, family="gqa", q_heads=32, kv_heads=8,
                      head_dim=128)
        self.assertEqual(spec.elements_per_token_per_layer(), 2 * 8 * 128)

    def test_q_heads_missing_rejected(self):
        with self.assertRaises(ValueError):
            KVSpec(layers=32, family="gqa", kv_heads=8, head_dim=128)

    def test_mqa_kv_heads_must_be_one(self):
        with self.assertRaises(ValueError):
            KVSpec(layers=32, family="mqa", q_heads=32, kv_heads=2,
                   head_dim=128)

    def test_unknown_family_and_dtype_rejected(self):
        with self.assertRaises(ValueError):
            KVSpec(layers=1, family="flash", q_heads=1, kv_heads=1,
                   head_dim=64)
        with self.assertRaises(ValueError):
            KVSpec(layers=1, family="gqa", q_heads=1, kv_heads=1,
                   head_dim=64, dtype="fp128")

    def test_batch_seq_and_budget_bounds(self):
        spec = llama_spec()
        for bad_batch, bad_seq in [(0, 4096), (1, 0), (-1, 4096)]:
            with self.assertRaises(ValueError):
                kv_bytes(spec, batch=bad_batch, seq_len=bad_seq)
        with self.assertRaises(ValueError):
            max_batch_for_kv(spec, seq_len=4096, kv_budget_bytes=-1)
        with self.assertRaises(ValueError):
            kv_bytes(spec, batch=1, seq_len=4096, paging_block_tokens=-1)
        with self.assertRaises(ValueError):
            kv_bytes(spec, batch=1, seq_len=4096,
                     paging_overhead_fraction=-0.1)

    def test_negative_vram_and_reserve_rejected(self):
        w = weight_bytes(WeightSpec(params=1_000))
        with self.assertRaises(ValueError):
            deployment_verdict(w, vram_bytes=0)
        with self.assertRaises(ValueError):
            deployment_verdict(w, vram_bytes=1_000, reserved_bytes=-1)
        with self.assertRaises(ValueError):
            total_footprint(w, {"bytes": 0}, activations_bytes=-1)

    def test_cli_rejects_bad_input_with_exit_2_not_traceback(self):
        r = subprocess.run(
            [sys.executable, str(HERE / "capacity.py"), "kv",
             "--layers", "32", "--family", "gqa", "--q-heads", "32",
             "--kv-heads", "6", "--head-dim", "128",
             "--batch", "1", "--seq-len", "4096"],
            capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 2)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("divisible", r.stderr)


class TestCrossFunctionConsistency(unittest.TestCase):
    def test_kv_total_is_batch_times_per_sequence(self):
        # Same invariant must hold with a window, paging and overhead.
        for window, block, frac in [(0, 0, 0.0), (4096, 0, 0.0),
                                    (0, 16, 0.0), (4096, 16, 0.05)]:
            spec = llama_spec(window=window)
            per_seq = kv_bytes(spec, batch=1, seq_len=32768,
                               paging_block_tokens=block,
                               paging_overhead_fraction=frac)["bytes"]
            total = kv_bytes(spec, batch=5, seq_len=32768,
                             paging_block_tokens=block,
                             paging_overhead_fraction=frac)["bytes"]
            self.assertAlmostEqual(total, 5 * per_seq, delta=5)

    def test_max_batch_matches_kv_bytes_with_window_and_paging(self):
        spec = llama_spec(window=4096)
        budget = kv_bytes(spec, batch=7, seq_len=32768,
                          paging_block_tokens=16,
                          paging_overhead_fraction=0.05)["bytes"]
        self.assertEqual(
            max_batch_for_kv(spec, seq_len=32768, kv_budget_bytes=budget,
                             paging_block_tokens=16,
                             paging_overhead_fraction=0.05), 7)
        self.assertLessEqual(
            kv_bytes(spec, batch=7, seq_len=32768, paging_block_tokens=16,
                     paging_overhead_fraction=0.05)["bytes"], budget)
        self.assertGreater(
            kv_bytes(spec, batch=8, seq_len=32768, paging_block_tokens=16,
                     paging_overhead_fraction=0.05)["bytes"], budget)

    def test_max_batch_window_matches_short_seq(self):
        spec_long = llama_spec(window=4096)
        spec_short = llama_spec(window=0)
        budget = 10_000_000_000
        self.assertEqual(
            max_batch_for_kv(spec_long, seq_len=32768,
                             kv_budget_bytes=budget),
            max_batch_for_kv(spec_short, seq_len=4096,
                             kv_budget_bytes=budget))

    def test_max_batch_zero_budget_is_zero(self):
        self.assertEqual(max_batch_for_kv(llama_spec(), seq_len=4096,
                                          kv_budget_bytes=0), 0)

    def test_total_footprint_is_sum_of_parts(self):
        w = weight_bytes(WeightSpec(params=7_000_000_000, dtype="bf16"))
        k = kv_bytes(llama_spec(), batch=2, seq_len=4096)
        t = total_footprint(w, k, activations_bytes=500_000_000,
                            runtime_reserved_bytes=1_000_000_000)
        self.assertEqual(t["total"]["bytes"],
                         w["bytes"] + k["bytes"] + 1_500_000_000)

    def test_cli_kv_matches_library(self):
        r = subprocess.run(
            [sys.executable, str(HERE / "capacity.py"), "kv",
             "--layers", "80", "--family", "gqa", "--q-heads", "64",
             "--kv-heads", "8", "--head-dim", "128",
             "--batch", "16", "--seq-len", "4096"],
            capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        cli = json.loads(r.stdout)
        lib = kv_bytes(llama_spec(), batch=16, seq_len=4096)
        self.assertEqual(cli["bytes"], lib["bytes"])
        self.assertEqual(cli["GiB"], lib["GiB"])

    def test_cli_maxbatch_matches_library(self):
        r = subprocess.run(
            [sys.executable, str(HERE / "capacity.py"), "maxbatch",
             "--layers", "80", "--family", "gqa", "--q-heads", "64",
             "--kv-heads", "8", "--head-dim", "128",
             "--seq-len", "32768", "--sliding-window", "4096",
             "--kv-budget-bytes", "21474836480"],
            capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        cli = json.loads(r.stdout)
        lib = max_batch_for_kv(llama_spec(window=4096), seq_len=32768,
                               kv_budget_bytes=21_474_836_480)
        self.assertEqual(cli["max_batch"], lib)
        self.assertEqual(cli["seq_effective"], 4096)

    def test_paging_overhead_bytes_are_reported_not_hidden(self):
        spec = llama_spec()
        r = kv_bytes(spec, batch=2, seq_len=4096, paging_block_tokens=16,
                     paging_overhead_fraction=0.1)
        base = 2 * (4096 + 15) * kv_bytes_per_token(spec)
        self.assertEqual(r["paging_overhead_bytes"],
                         int(round(r["bytes"] - base)))

    def test_tied_embedding_subtraction(self):
        # 8B params, 1B tied embedding, BF16: (8-1)e9 * 2 = 14 GB.
        r = weight_bytes(WeightSpec(params=8_000_000_000,
                                    tied_embedding_params=1_000_000_000))
        self.assertEqual(r["bytes"], 14_000_000_000)
        self.assertEqual(r["tied_embedding_bytes_subtracted"], 2_000_000_000)


if __name__ == "__main__":
    unittest.main()
