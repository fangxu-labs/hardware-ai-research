import unittest
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
from community_drill import report, review

class CommunityDrillTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((Path(__file__).resolve().parents[1]/"data/examples/community-correction-drill.json").read_text(encoding="utf-8"))
        self.now=date(2026,12,10)
    def test_drills(self):
        rows=report(self.data,self.now)["results"]
        self.assertEqual([r["state"] for r in rows],["archived-candidate","archived-dispute","archived-rejection","quarantine","review"])
        self.assertTrue(rows[3]["restricted_hold"])
        self.assertTrue(rows[4]["needs_escalation"])
        self.assertTrue(all(not r["approved"] and not r["publication_authorized"] for r in rows))
    def test_self_review(self):
        t=self.data["tickets"][0]
        t["events"][1]["actor"]=t["reporter"]
        with self.assertRaises(ValueError):review(t,self.now)
    def test_bad_transition(self):
        t=self.data["tickets"][0]
        t["events"].pop(1)
        with self.assertRaises(ValueError):review(t,self.now)
    def test_restricted(self):
        t=self.data["tickets"][0]
        t["restricted"]=True
        with self.assertRaises(ValueError):review(t,self.now)
    def test_missing_original(self):
        t=self.data["tickets"][0]
        t["original_refs"]=[]
        with self.assertRaises(ValueError):review(t,self.now)
    def test_missing_fix(self):
        t=self.data["tickets"][0]
        t["events"][2].pop("fix_ref")
        with self.assertRaises(ValueError):review(t,self.now)
    def test_future(self):
        with self.assertRaises(ValueError):review(self.data["tickets"][0],date(2026,12,3))
    def test_duplicates(self):
        self.data["tickets"].append(deepcopy(self.data["tickets"][0]))
        with self.assertRaises(ValueError):report(self.data,self.now)
    def test_not_live(self):
        t=self.data["tickets"][0]
        t["mode"]="live"
        with self.assertRaises(ValueError):review(t,self.now)
    def test_wrong_reviewer(self):
        t=self.data["tickets"][0]
        t["events"][2]["actor"]="demo-other"
        with self.assertRaises(ValueError):review(t,self.now)
if __name__=="__main__":unittest.main()
