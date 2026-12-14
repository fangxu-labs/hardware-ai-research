import copy
from datetime import date
import unittest
from industry_observations import load, validate, report, price_state, lifecycle_state

class IndustryObservationTests(unittest.TestCase):
    def setUp(self):
        self.d=load("data/industry-observations.json");self.sources=load("sources/registry.json")
    def test_inventory(self):
        self.assertEqual(validate(self.d,self.sources),len(self.d["prices"])+len(self.d["lifecycle"]))
        self.assertFalse(report(self.d,self.sources,date(2026,12,14))["approved"])
    def test_refresh_threshold(self):
        x=self.d["prices"][0]
        self.assertEqual(price_state(x,date(2026,12,16)),"recent-observation-not-quote")
        self.assertEqual(price_state(x,date(2026,12,17)),"refresh-required")
    def test_offer_expired(self):
        x=self.d["prices"][0];x["offer_valid_through"]="2026-12-11"
        self.assertEqual(price_state(x,date(2026,12,12)),"offer-expired")
    def test_future(self):
        with self.assertRaises(ValueError):report(self.d,self.sources,date(2026,12,9))
    def test_bad_rate(self):
        for v in ("NaN","-1","0",1.2):
            d=copy.deepcopy(self.d);d["prices"][0]["rate"]=v
            with self.assertRaises(ValueError):validate(d,self.sources)
    def test_unit(self):
        self.d["prices"][0]["unit"]="unknown"
        with self.assertRaises(ValueError):validate(self.d,self.sources)
    def test_unknown_source(self):
        self.d["prices"][0]["source_id"]="SRC-9999"
        with self.assertRaises(ValueError):validate(self.d,self.sources)
    def test_duplicate(self):
        self.d["prices"].append(copy.deepcopy(self.d["prices"][0]))
        with self.assertRaises(ValueError):validate(self.d,self.sources)
    def test_lifecycle_month_precision(self):
        x=self.d["lifecycle"][0]
        self.assertEqual(lifecycle_state(x,date(2028,5,31)),"planned-end-month-future-recheck")
        self.assertEqual(lifecycle_state(x,date(2028,6,1)),"planned-end-month-current-recheck")
        self.assertEqual(lifecycle_state(x,date(2028,7,1)),"planned-end-month-passed-recheck")
    def test_branch_scope(self):
        x=self.d["lifecycle"][3]
        self.assertEqual(lifecycle_state(x,date(2026,12,10)),"branch-restricted")
        x["end_month"]="2026-12"
        with self.assertRaises(ValueError):validate(self.d,self.sources)
    def test_ended(self):
        self.assertEqual(lifecycle_state(self.d["lifecycle"][4],date(2026,12,10)),"publisher-reported-ended")
    def test_withdrawal_does_not_imply_support_expiry(self):
        x=next(r for r in self.d["lifecycle"] if r["state"]=="withdrawn")
        self.assertEqual(lifecycle_state(x,date(2026,12,14)),"withdrawn-from-sale-support-separate")
        x["end_month"]="2026-12"
        with self.assertRaises(ValueError):validate(self.d,self.sources)
    def test_version_and_downgrade_are_not_hardware_eol(self):
        for scope in ("ontap-accessory-compatibility","rocm-downgrade-path"):
            x=next(r for r in self.d["lifecycle"] if r["scope"]==scope)
            self.assertEqual(lifecycle_state(x,date(2026,12,14)),"branch-restricted")
            self.assertIsNone(x["end_month"])
    def test_no_implicit_offer(self):
        self.assertIsNone(report(self.d,self.sources,date(2026,12,14))["prices"][0]["offer_valid_through"])

if __name__=="__main__":unittest.main()
