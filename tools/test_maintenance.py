import importlib.util
from datetime import date
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location("maintenance_report",Path(__file__).resolve().parents[1]/"scripts/maintenance_report.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class MaintenanceTests(unittest.TestCase):
    def test_report_counts_and_age(self):
        s=[{"id":"a","domain":"K01","checked_on":"2026-01-01","license":{"status":"pending"}},{"id":"b","domain":"K01","checked_on":"2026-04-01","license":{"status":"publisher-policy-identified"}}]
        m=[{"id":"c","config_verification":"restricted-config"},{"id":"d","config_verification":"frozen-config-recorded"}]
        r=mod.report(s,m,date(2026,4,2))
        self.assertEqual(r["overdue_90d_ids"],["a"])
        self.assertEqual(r["pending_license_ids"],["a"])
        self.assertEqual(r["model_config_review_ids"],["c"])
        self.assertEqual(r["by_domain"],{"K01":2})
