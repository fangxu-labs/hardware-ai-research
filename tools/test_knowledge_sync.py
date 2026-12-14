import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import knowledge_exchange as ex
import knowledge_sync as sync

class SyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.a="docs/research/a.md";self.b="docs/research/b.md";self.c="docs/research/c.md"
        self.old=self.pack("old.zip","a"*40,{self.a:b"old",self.b:b"remove"})
        self.new=self.pack("new.zip","b"*40,{self.a:b"new",self.c:b"add"})
        self.delta=self.root/"delta.json"
        sync.create_delta(self.old,self.new,self.delta)
    def pack(self,name,commit,files):
        p=self.root/name
        with zipfile.ZipFile(p,"w") as z:
            for path,data in [("manifest.json",ex.encoded(ex.manifest_for(commit,files))),*sorted(files.items())]:
                info=zipfile.ZipInfo(path,date_time=(1980,1,1,0,0,0));info.create_system=3;info.external_attr=0o100644<<16
                z.writestr(info,data)
        return p
    def test_diff_and_exact_reconstruction(self):
        d=sync.compare(self.old,self.new)
        self.assertEqual((d["added"],d["removed"],d["modified"]),([self.c],[self.b],[self.a]))
        out=self.root/"out.zip";sync.apply_delta(self.old,self.delta,out,"b"*40)
        self.assertEqual(out.read_bytes(),self.new.read_bytes())
        self.assertTrue(self.old.exists())
        with self.assertRaises(FileExistsError):sync.apply_delta(self.old,self.delta,out,"b"*40)
    def test_wrong_baseline_and_target(self):
        with self.assertRaises(ValueError):sync.apply_delta(self.new,self.delta,self.root/"bad.zip","b"*40)
        with self.assertRaises(ValueError):sync.apply_delta(self.old,self.delta,self.root/"bad.zip","c"*40)
        self.assertFalse((self.root/"bad.zip").exists())
    def test_tamper_and_unlisted_path(self):
        for mode in ("tamper","private","authorization"):
            d=json.loads(self.delta.read_text())
            if mode=="tamper":d["changed"][self.a]="ZmFrZQ=="
            elif mode=="private":d["changed"]["private.txt"]="ZmFrZQ=="
            else:d["target_manifest"]["publication_authorized"]=True
            p=self.root/(mode+".json");p.write_text(json.dumps(d))
            with self.assertRaises(ValueError):sync.apply_delta(self.old,p,self.root/"bad.zip","b"*40)
    def test_no_change(self):
        p=self.root/"same.json";sync.create_delta(self.old,self.old,p)
        out=self.root/"same.zip";sync.apply_delta(self.old,p,out,"a"*40)
        self.assertEqual(out.read_bytes(),self.old.read_bytes())
