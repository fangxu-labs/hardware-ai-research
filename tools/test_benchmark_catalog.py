import copy,importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("bench",ROOT/"tools/benchmark_catalog.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class BenchmarkCatalogTests(unittest.TestCase):
    def setUp(self):
        self.rows=json.loads((ROOT/"data/benchmarks/public-results.json").read_text())["records"]
        self.sources={x["id"]:x["url"] for x in json.loads((ROOT/"sources/registry.json").read_text())}
    def test_catalog(self):self.assertEqual(m.validate(self.rows,self.sources),19)
    def test_scope(self):
        self.assertTrue(m.comparable(self.rows[2],self.rows[4]))
        self.assertFalse(m.comparable(self.rows[2],self.rows[3]))
        self.assertFalse(m.comparable(self.rows[6],next(x for x in self.rows if x["benchmark"]=="deepseek-r1" and x["scenario"]=="Server")))
        self.assertFalse(m.compare(self.rows[0],self.rows[2])["same_accelerator_count"])
        with self.assertRaises(ValueError):m.compare(self.rows[0],self.rows[1])
    def test_integrity(self):
        for key,value in [("local_execution",True),("source_revision","main"),("power_w",100),("value",float("nan")),("source_id","unknown")]:
            x=copy.deepcopy(self.rows);x[0][key]=value
            with self.assertRaises(ValueError):m.validate(x,self.sources)
        with self.assertRaises(ValueError):m.validate(self.rows+[self.rows[0]],self.sources)
