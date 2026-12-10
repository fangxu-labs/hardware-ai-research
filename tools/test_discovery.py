import importlib.util
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location("discover_releases",Path(__file__).resolve().parents[1]/"scripts/discover_releases.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class DiscoveryTests(unittest.TestCase):
    def test_candidates_exclude_duplicates_and_wrong_repository(self):
        repo=mod.REPOS[0]
        url="https://github.com/"+repo+"/releases/tag/v1"
        rows=[{"html_url":url,"tag_name":"v1"},{"html_url":url,"tag_name":"v1"},{"html_url":"https://example.org/a","tag_name":"fake"},{"html_url":url+"draft","tag_name":"draft","draft":True}]
        known=set();r=mod.candidates(repo,rows,known)
        self.assertEqual(len(r),1);self.assertEqual(r[0]["review_status"],"unreviewed")
        self.assertEqual(r[0]["reuse"],"link-only")
        self.assertEqual(mod.candidates(repo,rows,known),[])
        self.assertNotIn("status",r[0])
    def test_allowlist(self):
        with self.assertRaises(ValueError):mod.candidates("other/repo",[],set())
