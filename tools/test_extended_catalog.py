import copy
import unittest
from extended_catalog import catalogs, load, search, validate

class ExtendedCatalogTests(unittest.TestCase):
    def setUp(self):
        self.h,self.m=catalogs()
        self.s=load("sources/registry.json")
    def test_coverage(self):
        self.assertGreaterEqual(len(self.h),12)
        self.assertGreaterEqual(len(self.m),4)
        self.assertEqual({x["kind"] for x in self.h},{"switch","adapter","server","ssd","storage","optics"})
    def test_search(self):
        self.assertEqual(len(search(self.h,"CRS812","switch")),1)
        self.assertEqual(search(self.m,"whisper")[0]["task"],"automatic-speech-recognition")
    def test_missing_source(self):
        self.h[0]["source_id"]="missing"
        with self.assertRaises(ValueError):validate(self.h,self.m,self.s)
    def test_invalid_port(self):
        self.h[0]["specs"]["ports"][0]["count"]=True
        with self.assertRaises(ValueError):validate(self.h,self.m,self.s)
    def test_invalid_clearance(self):
        self.m[0]["commercial_clearance"]="approved"
        with self.assertRaises(ValueError):validate(self.h,self.m,self.s)
    def test_duplicate(self):
        self.h.append(copy.deepcopy(self.h[0]))
        with self.assertRaises(ValueError):validate(self.h,self.m,self.s)
    def test_unfrozen_revision(self):
        self.m[0]["revision"]="a"*40
        with self.assertRaises(ValueError):validate(self.h,self.m,self.s)
    def test_storage_scope(self):
        row=search(self.h,"AFF A90","storage")[0]
        self.assertEqual(row["specs"]["controllers"],2)
        self.assertIn("原始容量",row["note"])
    def test_optics_unknown_compatibility(self):
        row=search(self.h,"980-9I693-F4NS00","optics")[0]
        self.assertIsNone(row["specs"]["connector"])
        self.assertIsNone(row["specs"]["reach_m"])
    def test_unknown_ssd(self):
        self.assertIsNone(search(self.h,"P5336")[0]["specs"]["capacity_tb"])

if __name__=="__main__":
    unittest.main()
