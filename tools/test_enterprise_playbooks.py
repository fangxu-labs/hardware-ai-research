import unittest,copy
from enterprise_playbooks import ROOT,load,validate_catalog,assess
class PlaybookTests(unittest.TestCase):
    def setUp(self):
        self.data=load(ROOT/"data/enterprise-playbooks.json")
        self.cases=validate_catalog(self.data)
    def fixture(self,c):
        return {"case_id":c["id"],"mode":"synthetic","gates":{g["id"]:{"status":"pass","evidence":["synthetic-only"]} for g in c["gates"]}}
    def test_six_cases(self):
        self.assertEqual(len(self.cases),6)
        for c in self.cases:
            r=assess(c,self.fixture(c))
            self.assertEqual(r["state"],"candidate-review")
            self.assertFalse(r["approved"]);self.assertFalse(r["production_authorized"])
    def test_each_hard_gate(self):
        for c in self.cases:
            for g in c["gates"]:
                s=self.fixture(c);s["gates"][g["id"]]["status"]="fail"
                self.assertEqual(assess(c,s)["state"],"rejected")
    def test_unknown(self):
        c=self.cases[0];s=self.fixture(c);s["gates"]["G1"]["status"]="unknown"
        self.assertEqual(assess(c,s)["state"],"pending")
    def test_missing_evidence(self):
        c=self.cases[0];s=self.fixture(c);s["gates"]["G1"]["evidence"]=[]
        self.assertEqual(assess(c,s)["state"],"pending")
    def test_fail_priority(self):
        c=self.cases[0];s=self.fixture(c);s["gates"]["G1"]["status"]="unknown";s["gates"]["G2"]["status"]="fail"
        self.assertEqual(assess(c,s)["state"],"rejected")
    def test_unknown_case(self):
        c=self.cases[0];s=self.fixture(c);s["case_id"]="SOL-9999"
        with self.assertRaises(ValueError):assess(c,s)
    def test_missing_gate(self):
        c=self.cases[0];s=self.fixture(c);del s["gates"]["G1"]
        with self.assertRaises(ValueError):assess(c,s)
    def test_forged_gate(self):
        c=self.cases[0];s=self.fixture(c);s["gates"]["G6"]=s["gates"]["G1"]
        with self.assertRaises(ValueError):assess(c,s)
    def test_unsupported_mode(self):
        c=self.cases[0];s=self.fixture(c);s["mode"]="approved"
        with self.assertRaises(ValueError):assess(c,s)
    def test_invalid_evidence(self):
        c=self.cases[0];s=self.fixture(c);s["gates"]["G1"]["evidence"]=[" "]
        with self.assertRaises(ValueError):assess(c,s)
    def test_invalid_catalog(self):
        self.data["cases"][0]["gates"][0]["hard_gate"]=False
        with self.assertRaises(ValueError):validate_catalog(self.data)
if __name__=="__main__":unittest.main()
