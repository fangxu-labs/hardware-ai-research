import json
import unittest
from pathlib import Path
from rank_budget import evaluate

class RankBudgetTests(unittest.TestCase):
    def setUp(self):
        self.plan=json.loads((Path(__file__).resolve().parents[1]/"data/examples/rank-placement.json").read_text(encoding="utf-8"))

    def test_aggregate_free_memory_does_not_fix_oom(self):
        result=evaluate(self.plan)
        a=result["replicas"][0]
        self.assertEqual(a["aggregate_headroom_mib"],14000)
        self.assertEqual(a["min_rank_headroom_mib"],-2000)
        self.assertFalse(result["all_ranks_within_budget"])
        self.assertFalse(result["all_failure_targets_met"])

    def test_rebalance_and_domain_loss(self):
        self.plan["replicas"][0]["ranks"][0]["weights_mib"]-=5000
        self.plan["replicas"][0]["ranks"][1]["weights_mib"]+=5000
        r=evaluate(self.plan)
        self.assertTrue(r["all_ranks_within_budget"])
        self.assertTrue(r["all_failure_targets_met"])
        self.assertEqual(r["single_domain_failures"][0]["remaining_replicas"],["replica-b"])
        self.assertFalse(r["approved"])

    def test_cross_domain_replica_and_duplicate_device(self):
        self.plan["replicas"][0]["ranks"][0]["weights_mib"]-=5000
        self.plan["replicas"][0]["ranks"][1]["weights_mib"]+=5000
        self.plan["devices"][1]["failure_domain"]="b"
        self.assertTrue(evaluate(self.plan)["all_ranks_within_budget"])
        self.assertFalse(evaluate(self.plan)["all_failure_targets_met"])
        self.plan["replicas"][1]["ranks"][0]["device"]="a0"
        with self.assertRaises(ValueError):
            evaluate(self.plan)
