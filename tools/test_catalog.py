"""P2 candidate records: source integrity, IDs, KV arithmetic and scope."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))
class TestCatalog(unittest.TestCase):
    def test_hardware_source_and_scope(self):
        sources = {x["id"] for x in load("sources/registry.json")}
        rows = load("data/hardware/catalog.json")
        self.assertEqual(len({x["id"] for x in rows}), len(rows))
        for x in rows:
            self.assertIn(x["source_id"], sources)
            self.assertGreater(x["memory_gb"], 0)
            self.assertGreater(x["bandwidth_gb_s"], 0)
            self.assertIn(x["memory_scope"], {"shared-system", "dedicated-per-accelerator"})
            self.assertIn(x["id"].startswith("HW-"), (True,))
    def test_model_revision_and_kv(self):
        sources = {x["id"] for x in load("sources/registry.json")}
        rows = load("data/models/catalog.json")
        self.assertEqual(len({x["id"] for x in rows}), len(rows))
        for x in rows:
            self.assertRegex(x["revision"], r"^[a-f0-9]{40}$")
            self.assertTrue(set(x["source_ids"]) <= sources)
            if x["attention"] == "gqa":
                self.assertEqual(x["q_heads"] % x["kv_heads"], 0)
                self.assertEqual(x["hidden_size"], x["q_heads"] * x["head_dim"])
                b = 2*x["layers"]*x["kv_heads"]*x["head_dim"]*2
                self.assertGreater(b, 0)
            elif x["attention"] == "mla":
                self.assertGreater(x["kv_lora_rank"] + x["rope_key_dim"], 0)
                self.assertLess(x["active_parameters_b"], x["total_parameters_b"])
            else:
                self.fail("Unknown attention family")
    def test_reference_calculations(self):
        rows = {x["name"]: x for x in load("data/models/catalog.json")}
        x = rows["Qwen2.5-7B-Instruct"]
        self.assertEqual(2*x["layers"]*x["kv_heads"]*x["head_dim"]*2*16*4096, 3758096384)
        x = rows["Qwen2.5-72B-Instruct"]
        self.assertEqual(2*x["layers"]*x["kv_heads"]*x["head_dim"]*2*16*4096, 21474836480)
