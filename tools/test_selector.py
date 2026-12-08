"""Tests for tools/selector.py (MUSE-002 innovation).

Run: python -m unittest discover -s tools -v

The numbers here are the counterexample-1 cards (GPU-A 100 TFLOP/s +
2 TB/s, GPU-B 60 TFLOP/s + 3 TB/s, 7B BF16, batch=1) and the
counterexample-2 deployment (70B FP8, batch 16, 80 GB card), so the
selector's verdicts can be checked against the already-reviewed
arithmetic in docs/research/counterexample-decode.md.
"""

import unittest

from capacity import KVSpec, WeightSpec
from selector import GPUCandidate, Workload, evaluate, select

GPU_A = GPUCandidate(name="GPU-A", peak_tflops=100, bandwidth_tbps=2,
                     vram_bytes=80_000_000_000, price_per_hour_usd=2.0)
GPU_B = GPUCandidate(name="GPU-B", peak_tflops=60, bandwidth_tbps=3,
                     vram_bytes=80_000_000_000, price_per_hour_usd=1.5)


def decode_workload(slo_tpot_ms=5.0):
    return Workload(
        weight=WeightSpec(params=7_000_000_000, dtype="bf16"),
        kv=KVSpec(layers=32, family="mha", q_heads=32, kv_heads=32,
                  head_dim=128, dtype="bf16"),
        batch=1, seq_len=4096, slo_tpot_ms=slo_tpot_ms)


class TestSelector(unittest.TestCase):
    def test_counterexample_cards_bound_order(self):
        # Roofline bounds from counterexample 1: A ~143 tok/s, B ~214.
        a = evaluate(GPU_A, decode_workload())
        b = evaluate(GPU_B, decode_workload())
        self.assertAlmostEqual(a["roofline_bound_tok_per_s_peak"], 142.86,
                               delta=0.5)
        self.assertAlmostEqual(b["roofline_bound_tok_per_s_peak"], 214.29,
                               delta=0.5)
        self.assertEqual(a["bottleneck"], "bandwidth")
        self.assertEqual(b["bottleneck"], "bandwidth")

    def test_slo_rules_out_the_higher_flops_card(self):
        # SLO 5 ms/token = 200 tok/s: A bound 143 < 200 -> infeasible
        # even in theory; B bound 214 passes at peak but at 0.7
        # achievable bandwidth its bound is 150 tok/s (6.67 ms) -> the
        # answer depends on measurement, not on the spec sheet.
        a = evaluate(GPU_A, decode_workload(slo_tpot_ms=5.0))
        b = evaluate(GPU_B, decode_workload(slo_tpot_ms=5.0))
        self.assertTrue(a["verdict"].startswith("INFEASIBLE"))
        self.assertEqual(b["verdict"], "UNDECIDABLE")
        self.assertEqual(select([GPU_A, GPU_B], decode_workload(5.0))
                         ["survivors_ranked"], [])

    def test_loose_slo_survivor_is_ranked_by_cost(self):
        # SLO 12 ms/token: both pass at achievable fraction (A 10.0 ms,
        # B 6.67 ms at the bound); B is cheaper per hour and faster at
        # the bound, so it ranks first.
        out = select([GPU_A, GPU_B], decode_workload(slo_tpot_ms=12.0))
        self.assertEqual(out["survivors_ranked"], ["GPU-B", "GPU-A"])
        self.assertIn("Measure TPOT", out["recommendation"])

    def test_70b_fp8_batch16_does_not_fit_80gb(self):
        wl = Workload(
            weight=WeightSpec(params=70_000_000_000, dtype="fp8"),
            kv=KVSpec(layers=80, family="gqa", q_heads=64, kv_heads=8,
                      head_dim=128, dtype="bf16"),
            batch=16, seq_len=4096, slo_tpot_ms=50.0,
            activations_bytes=3_000_000_000)
        r = evaluate(GPU_A, wl)
        self.assertTrue(r["verdict"].startswith("INFEASIBLE"))
        self.assertIn("capacity", r["verdict"])
        self.assertEqual(r["total_footprint_bytes"], 94_474_836_480)

    def test_same_model_batch4_fits_and_reports_max_batch(self):
        wl = Workload(
            weight=WeightSpec(params=70_000_000_000, dtype="fp8"),
            kv=KVSpec(layers=80, family="gqa", q_heads=64, kv_heads=8,
                      head_dim=128, dtype="bf16"),
            batch=4, seq_len=4096, slo_tpot_ms=50.0,
            activations_bytes=3_000_000_000)
        r = evaluate(GPU_A, wl)
        self.assertTrue(r["fits_vram"])
        self.assertEqual(r["total_footprint_bytes"], 78_368_709_120)
        self.assertGreaterEqual(r["max_batch_at_this_vram"], 4)

    def test_cost_is_a_scenario_and_labelled(self):
        r = evaluate(GPU_B, decode_workload(slo_tpot_ms=12.0))
        self.assertIn("Scenario estimate", r["cost_note"])
        # At achievable bound 150 tok/s, $1.5/h -> $2.78 per 1M tokens.
        self.assertAlmostEqual(
            r["cost_per_million_tokens_usd_scenario"],
            1.5 / (150 * 3600) * 1_000_000, delta=0.01)

    def test_batch_tpot_uses_per_sequence_rate(self):
        from dataclasses import replace
        wl = replace(decode_workload(5.0), batch=16)
        r = evaluate(GPU_A, wl)
        self.assertAlmostEqual(r["tpot_bound_ms_peak"], 7.0, places=2)
        self.assertEqual(r["verdict"], "INFEASIBLE -- bound")

    def test_undecidable_not_a_rejection(self):
        out = select([GPU_A, GPU_B], decode_workload(5.0))
        self.assertIn("Measure TPOT on undecidable", out["recommendation"])
        self.assertIn("GPU-B", out["recommendation"])

    def test_moe_not_supported_in_performance_model(self):
        from dataclasses import replace
        with self.assertRaises(ValueError):
            replace(decode_workload(), model_family="moe")

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            GPUCandidate(name="X", peak_tflops=0, bandwidth_tbps=1,
                         vram_bytes=1000, price_per_hour_usd=1)
        with self.assertRaises(ValueError):
            GPUCandidate(name="X", peak_tflops=10, bandwidth_tbps=1,
                         vram_bytes=1000, price_per_hour_usd=-1)
        with self.assertRaises(ValueError):
            Workload(weight=WeightSpec(params=1000),
                     kv=KVSpec(layers=1, family="mha", q_heads=1,
                               kv_heads=1, head_dim=64),
                     batch=1, seq_len=1, slo_tpot_ms=0)


if __name__ == "__main__":
    unittest.main()
