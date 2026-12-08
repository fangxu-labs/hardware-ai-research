"""Tests for tools/capacity.py. Run: python -m unittest discover -s tools -v

Every expected value below is hand-computed in docs/tools/calculators.md
and independently re-derived in the test (no shared helper with the code
under test except the public API). A test that only re-states the
implementation's own arithmetic would prove nothing.
"""

import unittest

from capacity import (KVSpec, WeightSpec, deployment_verdict, kv_bytes,
                      kv_bytes_per_token, max_batch_for_kv, total_footprint,
                      weight_bytes)


class TestWeights(unittest.TestCase):
    def test_7b_bf16(self):
        # 7e9 * 2 = 14e9 bytes = 14 GB; 14e9 / 2**30 = 13.0385 GiB.
        r = weight_bytes(WeightSpec(params=7_000_000_000, dtype="bf16"))
        self.assertEqual(r["bytes"], 14_000_000_000)
        self.assertEqual(r["GB"], 14.0)
        self.assertAlmostEqual(r["GiB"], 13.0385, places=4)

    def test_70b_int4_matches_tools_index_example(self):
        # docs/tools/index.md: 70B x 0.5 = 35 GB. Same number, now with
        # the unit (decimal GB) and the GiB value made explicit.
        r = weight_bytes(WeightSpec(params=70_000_000_000, dtype="int4"))
        self.assertEqual(r["bytes"], 35_000_000_000)
        self.assertEqual(r["GB"], 35.0)
        self.assertAlmostEqual(r["GiB"], 32.5963, places=4)

    def test_70b_fp8(self):
        r = weight_bytes(WeightSpec(params=70_000_000_000, dtype="fp8"))
        self.assertEqual(r["bytes"], 70_000_000_000)

    def test_moe_total_params_not_active(self):
        # Mixtral 8x7B: ~46.7B total params stored, BF16 -> 93.4 GB.
        # Active per-token params (~12.9B) must NOT be used here.
        r = weight_bytes(WeightSpec(params=46_700_000_000, dtype="bf16"))
        self.assertEqual(r["bytes"], 93_400_000_000)

    def test_metadata_fraction_is_visible_not_hidden(self):
        r = weight_bytes(WeightSpec(params=7_000_000_000, dtype="int4",
                                    metadata_fraction=0.02))
        # 7e9 * 0.5 * 1.02 = 3.57e9
        self.assertEqual(r["bytes"], 3_570_000_000)
        self.assertEqual(r["metadata_fraction"], 0.02)

    def test_unknown_dtype_rejected(self):
        with self.assertRaises(ValueError):
            weight_bytes(WeightSpec(params=1_000, dtype="fp128"))

    def test_weights_only_verdict_is_labelled(self):
        w = weight_bytes(WeightSpec(params=70_000_000_000, dtype="int4"))
        v = deployment_verdict(w, vram_bytes=80_000_000_000,
                               reserved_bytes=2_000_000_000)
        self.assertTrue(v["weights_fit_alone"])
        self.assertIn("NOT included", v["warning"])


class TestKVCache(unittest.TestCase):
    def test_llama3_70b_gqa(self):
        # L=80, kv_heads=8, head_dim=128, BF16:
        # per token = 80 * 2 * 8 * 128 * 2 = 327,680 B.
        # batch 16, seq 4096: 16*4096*327,680 = 21,474,836,480 B = 20 GiB.
        spec = KVSpec(layers=80, family="gqa", q_heads=64, kv_heads=8,
                      head_dim=128, dtype="bf16")  # MUSE-002: q_heads added
        self.assertEqual(kv_bytes_per_token(spec), 327_680)
        r = kv_bytes(spec, batch=16, seq_len=4096)
        self.assertEqual(r["bytes"], 21_474_836_480)
        self.assertEqual(r["GiB"], 20.0)
        self.assertEqual(r["GB"], 21.4748)

    def test_mha_reference(self):
        # L=32, d_model=4096 (32 heads x 128), BF16:
        # per token = 32 * 2 * 4096 * 2 = 524,288 B = 0.5 MiB.
        # batch 8, seq 8192: 34,359,738,368 B = 32 GiB.
        spec = KVSpec(layers=32, family="mha", q_heads=32, kv_heads=32,
                      head_dim=128, dtype="bf16")
        self.assertEqual(kv_bytes_per_token(spec), 524_288)
        r = kv_bytes(spec, batch=8, seq_len=8192)
        self.assertEqual(r["bytes"], 34_359_738_368)
        self.assertEqual(r["GiB"], 32.0)

    def test_gqa_is_quarter_of_mha_same_model(self):
        mha = KVSpec(layers=32, family="mha", q_heads=32, kv_heads=32,
                     head_dim=128, dtype="bf16")
        gqa = KVSpec(layers=32, family="gqa", q_heads=32, kv_heads=8,
                     head_dim=128, dtype="bf16")
        self.assertEqual(kv_bytes_per_token(gqa),
                         kv_bytes_per_token(mha) // 4)

    def test_mla_no_factor_two(self):
        # DeepSeek MLA: L=61, latent 512+64=576, BF16:
        # per token = 61 * 576 * 2 = 70,272 B (no x2: one latent vector).
        # batch 32, seq 8192: 70,272 * 262,144 = 18,421,383,168 B.
        spec = KVSpec(layers=61, family="mla", latent_dim=576, dtype="bf16")
        self.assertEqual(kv_bytes_per_token(spec), 70_272)
        r = kv_bytes(spec, batch=32, seq_len=8192)
        self.assertEqual(r["bytes"], 18_421_383_168)

    def test_mla_requires_latent_dim(self):
        with self.assertRaises(ValueError):
            kv_bytes_per_token(KVSpec(layers=61, family="mla"))

    def test_mha_head_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            kv_bytes_per_token(KVSpec(layers=32, family="mha", q_heads=32,
                                      kv_heads=8, head_dim=128))

    def test_sliding_window_caps_effective_seq(self):
        spec = KVSpec(layers=32, family="gqa", q_heads=32, kv_heads=8,
                      head_dim=128, dtype="bf16",
                      sliding_window=4096)  # MUSE-002: q_heads added
        full = kv_bytes(spec, batch=1, seq_len=32768)
        short = kv_bytes(spec, batch=1, seq_len=4096)
        self.assertEqual(full["bytes"], short["bytes"])
        self.assertEqual(full["seq_effective"], 4096)

    def test_paging_worst_case_waste(self):
        # Block 16: worst case each sequence wastes 15 tokens.
        spec = KVSpec(layers=1, family="mqa", q_heads=32, kv_heads=1,
                      head_dim=128, dtype="bf16")  # MUSE-002: q_heads added
        per_token = 1 * 2 * 1 * 128 * 2  # 512 B
        r = kv_bytes(spec, batch=4, seq_len=100, paging_block_tokens=16)
        self.assertEqual(r["paging_waste_tokens_max"], 4 * 15)
        self.assertEqual(r["bytes"], (4 * 100 + 4 * 15) * per_token)

    def test_max_batch(self):
        spec = KVSpec(layers=80, family="gqa", q_heads=64, kv_heads=8,
                      head_dim=128, dtype="bf16")  # MUSE-002: q_heads added
        # Per sequence at 4096 tokens: 1,342,177,280 B. A 20 GiB budget
        # holds exactly 16 such sequences.
        self.assertEqual(max_batch_for_kv(spec, 4096, 21_474_836_480), 16)
        self.assertEqual(max_batch_for_kv(spec, 4096, 1_000_000_000), 0)

    def test_total_footprint_shows_every_term(self):
        w = weight_bytes(WeightSpec(params=7_000_000_000, dtype="bf16"))
        spec = KVSpec(layers=32, family="mha", q_heads=32, kv_heads=32,
                      head_dim=128, dtype="bf16")
        k = kv_bytes(spec, batch=1, seq_len=4096)
        t = total_footprint(w, k, activations_bytes=1_000_000_000,
                            runtime_reserved_bytes=2_000_000_000)
        self.assertEqual(t["total"]["bytes"],
                         14_000_000_000 + k["bytes"] + 3_000_000_000)


if __name__ == "__main__":
    unittest.main()
