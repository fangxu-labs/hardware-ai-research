import copy
import unittest
from construction_status import load,check,report

class ConstructionStatusTests(unittest.TestCase):
    def setUp(self):
        self.data=load()
    def test_actual_inventory(self):
        self.assertGreaterEqual(check(self.data),40)
        r=report(self.data)
        self.assertEqual(sum(r["construction"].values()),r["gates"])
        self.assertEqual(len(r["by_domain"]),8)
        self.assertFalse(r["publication_authorized"])
        self.assertTrue(r["final_approval_required"])
    def test_duplicate(self):
        self.data["gates"].append(copy.deepcopy(self.data["gates"][0]))
        with self.assertRaises(ValueError):check(self.data)
    def test_missing_evidence(self):
        self.data["gates"][0]["evidence"]=["not/a/real/path"]
        with self.assertRaises(ValueError):check(self.data)
    def test_path_escape(self):
        self.data["gates"][0]["evidence"]=["../private.txt"]
        with self.assertRaises(ValueError):check(self.data)
    def test_no_implicit_approval(self):
        self.data["gates"][1]["approval"]="baseline-approved"
        with self.assertRaises(ValueError):check(self.data)
    def test_external_dependency_required(self):
        g=next(x for x in self.data["gates"] if x["construction"]=="external-blocked")
        g["dependency"]=None
        with self.assertRaises(ValueError):check(self.data)
    def test_verify_ref_required(self):
        g=next(x for x in self.data["gates"] if x["verification"]=="ci-pass")
        g["verification_ref"]=None
        with self.assertRaises(ValueError):check(self.data)
    def test_partial_cannot_claim_full_ci(self):
        g=next(x for x in self.data["gates"] if x["construction"]=="partial")
        g.update(verification="ci-pass",verification_ref="fixture")
        with self.assertRaises(ValueError):check(self.data)

if __name__=="__main__":
    unittest.main()
