import copy
import json
import unittest
from pathlib import Path
from energy_lesson import evaluate

class EnergyLessonTests(unittest.TestCase):
    def setUp(self):
        self.fixture=json.loads((Path(__file__).resolve().parents[1]/"data/simulation/energy-lesson.json").read_text())
    def test_irregular_sampling_and_weighted_efficiency(self):
        r=evaluate(self.fixture)
        self.assertEqual(r["runs"][0]["energy_j"],1100)
        self.assertEqual(r["runs"][0]["average_w"],110)
        self.assertEqual(r["runs"][0]["tokens_s"],100)
        self.assertAlmostEqual(r["aggregate_joules_per_token"],2100/1500)
        self.assertFalse(r["quality_pass"])
        self.assertEqual(len(r["runs"]),2)
    def test_reject_wrong_mode_and_nonascending_samples(self):
        d=copy.deepcopy(self.fixture);d["mode"]="real"
        with self.assertRaises(ValueError):evaluate(d)
        d=copy.deepcopy(self.fixture);d["runs"][0]["samples"][2][0]=1
        with self.assertRaises(ValueError):evaluate(d)
if __name__=="__main__":unittest.main()
