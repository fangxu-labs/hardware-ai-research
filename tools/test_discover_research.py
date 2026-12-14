import importlib.util,json,unittest
from pathlib import Path
from urllib.error import HTTPError
spec=importlib.util.spec_from_file_location("discover_research",Path(__file__).resolve().parents[1]/"scripts/discover_research.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class ResearchDiscoveryTests(unittest.TestCase):
    def test_atom_metadata_and_duplicate(self):
        feed=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2612.01234v1</id><title> Example paper </title><updated>2026-12-01</updated><summary>Do not retain abstract.</summary></entry><entry><id>https://example.org/abs/1234</id><title>Bad</title></entry></feed>'
        calls=[]
        def fetch(url):calls.append(url);return feed
        r=m.discover("arxiv","network","Qwen",set(),fetch)
        self.assertEqual(len(calls),1)
        self.assertEqual(len(r["candidates"]),1)
        self.assertEqual(r["candidates"][0]["suggested_domain"],"K05")
        self.assertNotIn("summary",r["candidates"][0])
        self.assertEqual(m.discover("arxiv","network","Qwen",{"https://arxiv.org/abs/2612.01234v1"},fetch)["candidates"],[])
    def test_model_revision_and_scope(self):
        body=json.dumps([{"id":"Qwen/example","sha":"a"*40,"gated":"auto"},{"id":"Other/example"},{"id":"Qwen/private","private":True},{"id":"Qwen/unknown","sha":"bad"}]).encode()
        r=m.discover("hf","network","Qwen",set(),lambda _:body)["candidates"]
        self.assertEqual(len(r),2)
        self.assertEqual(r[0]["revision"],"a"*40)
        self.assertEqual(r[0]["access"],"gated-metadata-only")
        self.assertIsNone(r[1]["revision"])
        self.assertEqual(r[1]["review_status"],"unreviewed")
    def test_no_retry_and_bad_payload(self):
        calls=[]
        def limited(url):
            calls.append(url);raise HTTPError(url,429,"limited",{},None)
        with self.assertRaises(HTTPError):m.discover("hf","network","Qwen",set(),limited)
        self.assertEqual(len(calls),1)
        with self.assertRaises(ValueError):m.parse_arxiv(b'<!DOCTYPE test><feed/>',"network")
        with self.assertRaises(ValueError):m.discover("hf","network","Qwen",set(),lambda _:b"x"*(m.MAX_BYTES+1))
