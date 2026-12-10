import json
import unittest
from pathlib import Path
from admission_probe import evaluate

class AdmissionProbeTests(unittest.TestCase):
    def test_matched_and_stale_probe(self):
        data=json.loads((Path(__file__).resolve().parents[1]/"data/simulation/admission-probe.json").read_text())
        result=evaluate(data)
        good,bad=[r["metrics"] for r in result["results"]]
        self.assertEqual(good["static"]["violations"],2)
        self.assertEqual(good["probe"]["violations"],0)
        self.assertEqual(good["probe"]["successful_admissions"],2)
        self.assertEqual(good["probe"]["false_rejections"],0)
        self.assertEqual(bad["probe"]["false_rejections"],1)
        self.assertEqual(bad["probe"]["violations"],1)
        self.assertFalse(result["hardware_executed"])
        data["mode"]="real"
        with self.assertRaises(ValueError):evaluate(data)
if __name__=="__main__":unittest.main()
