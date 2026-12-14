import unittest
from advanced_labs import LABS

class AdvancedLabsTests(unittest.TestCase):
    def test_math(self):
        r=LABS["math"]()
        self.assertEqual(r["naive_sum"],0)
        self.assertEqual(r["reference_sum"],1)
        self.assertEqual(r["kv_b_per_token"],131072)
        self.assertAlmostEqual(r["perplexity"],8**.5)
    def test_chip(self):
        r=LABS["chip"]()
        self.assertAlmostEqual(r["large_die_yield"],r["unsorted_pair_yield"])
        self.assertGreater(r["small_die_yield"],r["large_die_yield"])
        self.assertAlmostEqual(r["setup_slack_ns"],.1)
        self.assertAlmostEqual(r["negative_slack_ns"],-.1)
        self.assertEqual(r["ideal_occupancy"],.5)
    def test_infrastructure(self):
        r=LABS["infrastructure"]()
        self.assertAlmostEqual(r["ddr_gb_s"],358.4)
        self.assertEqual(r["host_dwpd"],.5)
        self.assertEqual(r["facility_kw"],15)
        self.assertLess(r["shared_dependency_availability"],r["independent_replicas_availability"])
    def test_distributed(self):
        r=LABS["distributed"]()
        self.assertEqual(r["transpose_offset"],5)
        self.assertEqual(r["ring_sent_gb_per_rank"],14)
        self.assertAlmostEqual(r["ring_seconds_without_latency"],.35)
        self.assertEqual(r["fused_bytes"]/r["unfused_bytes"],.6)
        self.assertAlmostEqual(r["incast_fill_ms"],.10666666666666667)
    def test_model(self):
        r=LABS["model"]()
        self.assertEqual(r["layout_bytes"],540672)
        self.assertEqual(r["max_over_mean_load"],2)
        self.assertGreater(r["batch16_system_tokens_s"],r["batch8_system_tokens_s"])
        self.assertLess(r["batch16_sequence_tokens_s"],r["batch8_sequence_tokens_s"])
    def test_evaluation(self):
        r=LABS["evaluation"]()
        self.assertEqual(r["mean_ms"],195)
        self.assertEqual(r["p95_ms"],100)
        self.assertEqual(r["p99_ms"],2000)
        self.assertAlmostEqual(r["recall_at_3"],1/3)
        self.assertEqual(r["reciprocal_rank"],.5)
        self.assertEqual(r["paired_sample_sd_ms"],1)
    def test_business(self):
        r=LABS["business"]()
        self.assertEqual(r["equivalent_gpu_hour_usd"],3)
        self.assertAlmostEqual(r["half_utilization_usd_per_million_output_tokens"],2*r["full_utilization_usd_per_million_output_tokens"])
        self.assertEqual(r["scenario_a_tco_10k"],44)
        self.assertEqual(r["scenario_b_tco_10k"],45)
