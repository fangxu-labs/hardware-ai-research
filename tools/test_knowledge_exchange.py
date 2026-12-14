import importlib.util
import json
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
spec=importlib.util.spec_from_file_location("exchange",Path(__file__).resolve().parents[1]/"scripts/knowledge_exchange.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class ExchangeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.repo=self.root/"repo";self.repo.mkdir()
        def git(*a):return subprocess.run(["git","-C",str(self.repo),*a],check=True,capture_output=True)
        self.git=git
        git("init");git("config","user.email","test@example.invalid");git("config","user.name","Fixture")
        self.lesson="docs/research/example.md"
        (self.repo/"docs/research").mkdir(parents=True)
        (self.repo/self.lesson).write_text("# KV Cache\n\n## 预算\nKV Cache 采用候审公式。\n",encoding="utf-8")
        (self.repo/"exchange").mkdir()
        (self.repo/"exchange/allowlist.json").write_text(json.dumps({"version":1,"status":"candidate-only; not release authorization","files":[{"path":self.lesson}]}))
        (self.repo/"private.txt").write_text("NOT FOR EXPORT")
        git("add",".");git("commit","-m","fixture")
    def pack(self):
        p=self.root/"out.zip";m.export_pack("HEAD",p,self.repo);return p
    def test_snapshot_and_deterministic_zip(self):
        a=self.pack()
        (self.repo/self.lesson).write_text("dirty edit")
        b=self.root/"b.zip";m.export_pack("HEAD",b,self.repo)
        self.assertEqual(a.read_bytes(),b.read_bytes())
        meta,files=m.read_pack(a)
        self.assertEqual(list(files),[self.lesson])
        self.assertNotIn(b"dirty",files[self.lesson])
        self.assertFalse(meta["publication_authorized"])
        with self.assertRaises(FileExistsError):m.export_pack("HEAD",a,self.repo)
    def test_query_anchors_and_budget(self):
        p=self.pack();r=m.query_pack(p,"KV Cache",limit=2,max_chars=40)
        self.assertTrue(r["passages"])
        self.assertLessEqual(sum(len(x["excerpt"]) for x in r["passages"]),40)
        self.assertTrue(all(x["citation_url"].endswith(f'#L{x["line_start"]}-L{x["line_end"]}') for x in r["passages"]))
        self.assertEqual(m.query_pack(p,"neverexists")["matches"],0)
        with self.assertRaises(ValueError):m.query_pack(p,"x",max_chars=30001)
    def test_tamper_and_undeclared_member(self):
        p=self.pack();meta,files=m.read_pack(p)
        for extra in ("private.txt","../escape.txt",self.lesson):
            q=self.root/(str(len(list(self.root.glob("bad*"))))+"bad.zip")
            with zipfile.ZipFile(q,"w") as z:
                z.writestr("manifest.json",m.encoded(meta))
                z.writestr(self.lesson,b"tampered" if extra==self.lesson else files[self.lesson])
                if extra!=self.lesson:z.writestr(extra,b"hidden")
            with self.assertRaises(ValueError):m.read_pack(q)
    def test_deny_nonpublic_and_symlink(self):
        for path in ("private.txt","docs/research/../secret.md","/docs/research/a.md","docs/review/a.md","docs/research/a.md.exe"):
            with self.assertRaises(ValueError):m.validate_path(path)
        target=self.repo/self.lesson
        target.unlink();target.symlink_to("../../private.txt")
        self.git("add",".");self.git("commit","-m","symlink")
        with self.assertRaises(ValueError):m.export_pack("HEAD",self.root/"bad.zip",self.repo)
    def test_real_candidate_snapshot(self):
        commit,files=m.snapshot("HEAD")
        self.assertGreaterEqual(len(files),40)
        self.assertIn("sources/registry.json",files)
        self.assertIn("data/catalog-index.json",files)
        self.assertNotIn("docs/review/MUSE-005-review.md",files)

    def test_real_export_lookup_and_retrieval(self):
        a=self.root/"real.zip"
        result=m.export_pack("HEAD",a)
        self.assertGreaterEqual(result["files"],40)
        meta,files=m.read_pack(a)
        idx=json.loads(files["data/catalog-index.json"])
        for row in (idx["hardware"][0],idx["models"][0]):
            hit=m.lookup_pack(a,row["id"])
            self.assertEqual(hit["record"]["id"],row["id"])
            self.assertEqual(len(hit["observations"]),len(row["observations"]))
            self.assertEqual({x["id"] for x in hit["sources"]},set(row["source_ids"]))
        src=m.lookup_pack(a,"SRC-0028")
        self.assertEqual(src["record"]["id"],"SRC-0028")
        self.assertIsNone(m.lookup_pack(a,"HW-DOES-NOT-EXIST")["record"])
        self.assertTrue(m.query_pack(a,"KV Cache")["passages"])
        self.assertEqual(meta["commit"],result["commit"])
    def test_real_extended_catalog_lookup(self):
        p=self.root/"extended.zip"
        m.export_pack("HEAD",p)
        meta,files=m.read_pack(p)
        for kind,path,ident in (("infrastructure","data/hardware/infrastructure.json","INF-0001"),
                                ("modality","data/models/modalities.json","MOD-0001")):
            hit=m.lookup_pack(p,ident)
            self.assertEqual(hit["kind"],kind)
            self.assertEqual(hit["record"]["id"],ident)
            self.assertEqual(hit["observations"][0]["sha256"],m.sha(files[path]))
            self.assertEqual([s["id"] for s in hit["sources"]],m.extended_source_ids(hit["record"]))
        self.assertIsNone(m.lookup_pack(p,"INF-9999")["record"])
        self.assertIn("docs/academy/specialist-courses.md",files)
        self.assertFalse(meta["publication_authorized"])

    def test_extended_reject_unknown_source_and_paths(self):
        data={"version":1,"records":[{"id":"INF-0001","source_id":"SRC-1","status":"candidate"}]}
        f={"data/hardware/infrastructure.json":m.encoded(data)}
        with self.assertRaises(ValueError):list(m.extended_records(f,set()))
        self.assertEqual(len(list(m.extended_records(f,{"SRC-1"}))),1)
        with self.assertRaises(ValueError):m.validate_path("data/hardware/private.json")
        with self.assertRaises(ValueError):m.validate_path("data/models/private.json")
        self.assertEqual(list(m.extended_records({},set())),[])
