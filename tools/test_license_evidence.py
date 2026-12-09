import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("license_evidence",Path(__file__).resolve().parents[1]/"scripts/check_license_evidence.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class LicenseEvidenceTests(unittest.TestCase):
    def test_real_records(self):
        r=m.validate(m.load("sources/registry.json"),m.load("data/catalog-index.json")["models"],m.load("data/evidence/source-review-queue.json")["records"],m.load("data/evidence/model-license-observations.json")["records"])
        self.assertGreaterEqual(r["source_triaged"],301)
        self.assertGreaterEqual(r["model_observed"],30)
    def test_no_grant(self):
        with self.assertRaises(ValueError):
            m.validate([{"id":"s"}],[],[{"source_id":"s","project_reuse":"redistribute","review_status":"triage-only"}],[])
    def test_unknown_and_duplicate(self):
        with self.assertRaises(ValueError):
            m.validate([],[],[{"source_id":"s"}],[])
        with self.assertRaises(ValueError):
            m.validate([{"id":"s"}],[],[{"source_id":"s"},{"source_id":"s"}],[])
