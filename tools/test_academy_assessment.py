import unittest
from academy_assessment import bank, theory, project, GATES

class AcademyTests(unittest.TestCase):
    def setUp(self):
        self.tracks = bank()
        self.t = self.tracks["L01"]
        self.review = dict(track="L01",submission_ref="synthetic exercise",reviewer="fixture",
            gates={k:"clear" for k in GATES},
            ratings={r["name"]:dict(level=4,evidence="fixture",rationale="fixture") for r in self.t["rubric"]})
    def test_bank(self):
        self.assertEqual(sum(len(t["questions"]) for t in self.tracks.values()),21)
    def test_all_answers(self):
        for t in self.tracks.values():
            self.assertEqual(theory(t,{q["id"]:q["answer"] for q in t["questions"]})["correct"],3)
            self.assertEqual(theory(t,{})["correct"],0)
    def test_bad_answers(self):
        with self.assertRaises(ValueError):
            theory(self.t,{"L01-T1":True})
        with self.assertRaises(ValueError):
            theory(self.t,{"L02-T1":0})
    def test_full_score(self):
        r = project(self.t,self.review)
        self.assertEqual(r["score"],100)
        self.assertEqual(r["verdict"],"candidate-pass")
        self.assertFalse(r["certified"])
    def test_failed_gate(self):
        self.review["gates"]["permission_violation"]="fail"
        self.assertEqual(project(self.t,self.review)["verdict"],"fail")
    def test_unknown_gate(self):
        self.review["gates"]["permission_violation"]="unknown"
        self.assertEqual(project(self.t,self.review)["verdict"],"pending")
    def test_low_score(self):
        for r in self.review["ratings"].values():
            r["level"]=3
        self.assertEqual(project(self.t,self.review)["score"],75)
        self.assertEqual(project(self.t,self.review)["verdict"],"fail")
    def test_missing_evidence(self):
        self.review["ratings"]["概念"]["evidence"]=""
        with self.assertRaises(ValueError):
            project(self.t,self.review)
    def test_missing_dimension(self):
        self.review["ratings"].pop("概念")
        with self.assertRaises(ValueError):
            project(self.t,self.review)
    def test_wrong_track(self):
        self.review["track"]="L02"
        with self.assertRaises(ValueError):
            project(self.t,self.review)

if __name__ == "__main__":
    unittest.main()
