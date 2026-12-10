import json
import sys
import tempfile
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import knowledge_exchange as ex
import knowledge_interop as inter

class InteropTests(unittest.TestCase):
    def test_glossary_unique_and_reversible(self):
        terms=json.loads(inter.GLOSSARY.read_text(encoding="utf-8"))["terms"]
        seen={}
        for r in terms:
            for word in [r["zh"],r["en"],*r["aliases"]]:
                self.assertNotIn(word.casefold(),seen)
                seen[word.casefold()]=r["en"]
                self.assertIn(r["en"],inter.expand(word)["matches"])
        self.assertGreaterEqual(len(terms),50)
        self.assertEqual(inter.expand("zzunknown")["matches"],[])
    def test_real_pack_export_and_schema(self):
        with tempfile.TemporaryDirectory() as d:
            pack=Path(d)/"pack.zip";out=Path(d)/"corpus.jsonl"
            ex.export_pack("HEAD",pack)
            summary=inter.export_jsonl(pack,out)
            m,files=ex.read_pack(pack)
            rows=[json.loads(x) for x in out.read_text(encoding="utf-8").splitlines()]
            validator=Draft202012Validator(json.loads((ROOT/"exchange/corpus.schema.json").read_text()))
            self.assertEqual(summary["records"],len(rows))
            self.assertEqual(len({r["id"] for r in rows}),len(rows))
            for r in rows:
                validator.validate(r)
                self.assertEqual(r["file_sha256"],ex.sha(files[r["path"]]))
                self.assertEqual(r["commit"],m["commit"])
                self.assertIn(m["commit"],r["citation_url"])
            idx=json.loads(files["data/catalog-index.json"]);s=json.loads(files["sources/registry.json"])
            self.assertEqual(summary["by_kind"]["hardware"],len(idx["hardware"]))
            self.assertEqual(summary["by_kind"]["models"],len(idx["models"]))
            self.assertEqual(summary["by_kind"]["source"],len(s))
            self.assertEqual(summary["by_kind"]["infrastructure"],len(json.loads(files["data/hardware/infrastructure.json"])["records"]))
            self.assertEqual(summary["by_kind"]["modality"],len(json.loads(files["data/models/modalities.json"])["records"]))
            for row in rows:
                if row["kind"] in ("infrastructure","modality"):
                    self.assertGreaterEqual(len(row["source_ids"]),1)
                    self.assertEqual(len(set(row["source_ids"])),len(row["source_ids"]))
            self.assertEqual(summary["sha256"],ex.sha(out.read_bytes()))
            with self.assertRaises(FileExistsError):inter.export_jsonl(pack,out)
    def test_cross_language_retrieval(self):
        with tempfile.TemporaryDirectory() as d:
            pack=Path(d)/"pack.zip";ex.export_pack("HEAD",pack)
            for term in ("Grouped-query attention","分组查询注意力"):
                result=inter.search(pack,term,limit=5,max_chars=4000)
                self.assertTrue(result["passages"])
                self.assertLessEqual(sum(len(x["excerpt"]) for x in result["passages"]),4000)
                self.assertIn("GQA",result["expanded_terms"])
            self.assertEqual(inter.search(pack,"never_exists_xxyy")["matches"],0)
