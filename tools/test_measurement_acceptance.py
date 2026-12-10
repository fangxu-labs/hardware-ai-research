"""Synthetic tests only; no device measurement."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from measurement_acceptance import validate, compare

class MeasurementTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.rows = [dict(elapsed_s=2, completed_output_tokens=128, ttft_ms=50,
                          tpot_ms=10, energy_j=200, quality_pass=True) for _ in range(5)]
        self.m = dict(version=1, kind="synthetic-fixture", run_id="fixture-1",
                      authorization_ref="fixture only", operator="unit test", system="virtual",
                      configuration=dict(model_sha256="a"*64, engine_revision="fixture",
                          precision="fixture", workload_sha256="b"*64, protocol="fixture v1",
                          input_tokens=512, output_tokens=128, concurrency=1, quality_rule="fixture",
                          measurement_boundary="fixture", meter_method="fixture"),
                      artifacts=dict(raw=self.write("raw.log", "synthetic"),
                                     environment=self.write("env.log", "synthetic env"),
                                     samples=None), status="passed", reason=None)
        self.save()
    def write(self, name, content):
        data = content.encode()
        (self.root/name).write_bytes(data)
        return dict(path=name, sha256=hashlib.sha256(data).hexdigest())
    def save(self):
        if self.m["status"] == "passed":
            self.m["artifacts"]["samples"] = self.write("samples.json", json.dumps(self.rows))
        (self.root/"measurement.json").write_text(json.dumps(self.m))
    def reject(self):
        self.save()
        with self.assertRaises(ValueError):
            validate(self.root)
    def test_synthetic_never_approved(self):
        r = validate(self.root)
        self.assertEqual(r["metrics"]["output_tokens_per_s"]["mean"], 64)
        self.assertEqual(r["metrics"]["energy_j"]["mean"], 200)
        self.assertFalse(r["approved"])
        with self.assertRaises(ValueError):
            compare(r,r)
    def test_tampered_raw(self):
        (self.root/"raw.log").write_text("changed")
        with self.assertRaisesRegex(ValueError, "digest"):
            validate(self.root)
    def test_traversal(self):
        self.m["artifacts"]["raw"]["path"] = "../raw.log"
        self.reject()
    def test_symlink(self):
        (self.root/"link").symlink_to(self.root/"raw.log")
        self.m["artifacts"]["raw"]["path"] = "link"
        self.reject()
    def test_no_auth_reference(self):
        self.m["authorization_ref"] = ""
        self.reject()
    def test_quality(self):
        self.rows[0]["quality_pass"] = False
        self.reject()
    def test_short_workload(self):
        self.rows[0]["completed_output_tokens"] = 127
        self.reject()
    def test_few_samples(self):
        self.rows.pop()
        self.reject()
    def test_boolean_number(self):
        self.rows[0]["energy_j"] = True
        self.reject()
    def test_nonfinite(self):
        self.rows[0]["energy_j"] = float("inf")
        self.reject()
    def test_unstable(self):
        self.rows[0]["energy_j"] = 2000
        self.save()
        self.assertEqual(validate(self.root)["status"], "unstable")
    def test_failed_record(self):
        self.m.update(status="failed", reason="fixture failure")
        self.m["artifacts"]["samples"] = None
        self.save()
        self.assertIsNone(validate(self.root)["metrics"])
    def test_failed_with_metrics(self):
        self.m.update(status="failed", reason="fixture failure")
        self.reject()
    def test_comparison_contract(self):
        # Synthetic in-memory representations exercise only the comparison branch.
        a = validate(self.root)
        a["kind"] = "local-measurement-candidate"
        b = copy.deepcopy(a)
        b["run_id"] = "fixture-2"
        self.assertEqual(compare(a,b)["energy_ratio"], 1)
        b["configuration"]["concurrency"] = 2
        with self.assertRaises(ValueError):
            compare(a,b)

if __name__ == "__main__":
    unittest.main()
