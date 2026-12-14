import copy,importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("rag_eval",ROOT/"tools/rag_eval.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class RagEvalTests(unittest.TestCase):
    def setUp(self):self.x=json.loads((ROOT/"data/simulation/rag-permission.json").read_text())
    def test_synthetic_metrics(self):
        r=m.evaluate(self.x);self.assertEqual(r["mean_recall"],.75);self.assertEqual(r["mean_precision"],.75);self.assertEqual(r["mrr"],.75);self.assertEqual(r["acl_gate"],"PASS_SYNTHETIC_ONLY");self.assertFalse(r["hardware_executed"]);self.assertIsNone(r["rows"][2]["recall"])
    def test_acl_does_not_disappear_in_average(self):
        self.x["results"]["q2"]["ranked"].append("A")
        r=m.evaluate(self.x);self.assertEqual(r["acl_gate"],"FAIL");self.assertEqual(r["acl_violating_queries"],1)
    def test_citation_and_refusal(self):
        self.x["results"]["q1"]["citations"]=["B"];self.x["results"]["q3"]["answered"]=True
        r=m.evaluate(self.x);self.assertEqual(r["unsupported_citation_queries"],1);self.assertEqual(r["unanswerable_answered"],1)
    def test_bad_fixture(self):
        self.x["results"]["q1"]["ranked"]=["A","A"]
        with self.assertRaises(ValueError):m.evaluate(self.x)
        self.x["evidence_type"]="observed"
        with self.assertRaises(ValueError):m.evaluate(self.x)
