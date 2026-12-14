import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import knowledge_exchange as ex
import knowledge_audit as audit

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
    def pack(self,name,commit,files):
        p=self.root/name
        with zipfile.ZipFile(p,"w") as z:
            z.writestr("manifest.json",ex.encoded(ex.manifest_for(commit,files)))
            for path,data in files.items():z.writestr(path,data)
        return p
    def test_real_git_origin_and_rehashed_forgery(self):
        p=self.root/"real.zip"
        ex.export_pack("HEAD",p)
        m,files=ex.read_pack(p)
        result=audit.verify_origin(p,"HEAD")
        self.assertEqual(result["commit"],m["commit"])
        name=next(x for x in files if x.endswith(".md"))
        files[name]+=b"\nchanged candidate content"
        fake=self.pack("forged.zip",m["commit"],files)
        ex.read_pack(fake) # internally consistent hashes are not proof of origin
        with self.assertRaises(ValueError):audit.verify_origin(fake,"HEAD")
    def fixture(self,capacity,license_status,extra=False):
        return {
            "data/catalog-index.json":ex.encoded({"hardware":[{"id":"HW-1","observations":[{"file":"data/hardware.json","id":"raw1"}]},{"id":"HW-2","observations":[{"file":"data/hardware.json","id":"raw2"}]}],"models":[]}),
            "data/hardware.json":ex.encoded([{"id":"raw1","capacity":capacity},{"id":"raw2","capacity":10}]),
            "sources/registry.json":ex.encoded([{"id":"SRC-1","license":license_status}]+([{"id":"SRC-2","license":"pending"}] if extra else []))}
    def test_record_changes_only_affected_observations(self):
        a=self.pack("a.zip","a"*40,self.fixture(20,"pending"))
        b=self.pack("b.zip","b"*40,self.fixture(24,"reviewed",True))
        result=audit.record_diff(a,b)
        rows={x["id"]:x for x in result["records"]}
        self.assertEqual(set(rows),{"HW-1","SRC-1","SRC-2"})
        self.assertEqual(rows["HW-1"]["changed_fields"],["observations"])
        self.assertIn("record.license",rows["SRC-1"]["changed_fields"])
        self.assertEqual(rows["SRC-2"]["action"],"added")
        self.assertEqual(audit.record_diff(a,a)["records"],[])
    def test_missing_observation_rejected(self):
        a=self.fixture(20,"pending")
        a["data/hardware.json"]=ex.encoded([])
        with self.assertRaises(ValueError):audit.records(a)
    def test_extended_record_diff_and_old_pack(self):
        a=self.fixture(20,"pending")
        b=self.fixture(20,"pending")
        path="data/hardware/infrastructure.json"
        def record(rate):
            return ex.encoded({"version":1,"records":[{"id":"INF-0001","source_id":"SRC-1","status":"candidate","specs":{"rate":rate}}]})
        b[path]=record(200)
        x=self.pack("old.zip","a"*40,a)
        y=self.pack("new.zip","b"*40,b)
        result=audit.record_diff(x,y)
        self.assertEqual([(r["id"],r["action"]) for r in result["records"]],[("INF-0001","added")])
        b[path]=record(400)
        z=self.pack("update.zip","c"*40,b)
        changes=audit.record_diff(y,z)["records"]
        self.assertEqual(changes[0]["id"],"INF-0001")
        self.assertIn("record.specs",changes[0]["changed_fields"])
