import csv
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
class BenchmarkExportTests(unittest.TestCase):
    def test_csv_preserves_source_and_filter(self):
        result=subprocess.run([sys.executable,str(ROOT/"tools/benchmark_export.py"),"--benchmark","llama2-70b-99","--scenario","Server"],capture_output=True,text=True,check=True)
        rows=list(csv.DictReader(io.StringIO(result.stdout)))
        expected=[r for r in json.loads((ROOT/"data/benchmarks/public-results.json").read_text())["records"] if r["benchmark"]=="llama2-70b-99" and r["scenario"]=="Server"]
        self.assertEqual([r["id"] for r in rows],[r["id"] for r in expected])
        self.assertEqual([r["source_url"] for r in rows],[r["source_url"] for r in expected])

    def test_comparison_and_protocol_mismatch(self):
        cmd=[sys.executable,str(ROOT/"tools/benchmark_export.py"),"--compare"]
        result=subprocess.run(cmd+["BENCH-0003","BENCH-0005"],capture_output=True,text=True,check=True)
        self.assertAlmostEqual(json.loads(result.stdout)["system_throughput_ratio"],24593.8/32027.6)
        result=subprocess.run(cmd+["BENCH-0003","BENCH-0004"],capture_output=True,text=True)
        self.assertNotEqual(result.returncode,0)
        self.assertIn("different protocol",result.stderr)
