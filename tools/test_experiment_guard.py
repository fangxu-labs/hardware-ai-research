"""Guard the retired experiment from accidental device execution."""
import subprocess
import sys
import unittest
from pathlib import Path
class TestExperimentGuard(unittest.TestCase):
    def test_retired_runner_refuses_execution(self):
        path = Path(__file__).resolve().parents[1] / "scripts/experiments/dgx-spark-001/run_decode_bench.py"
        for args in ([], ["--dry-run"], ["--model", "nonexistent.gguf", "--out-dir", "unused"]):
            result = subprocess.run([sys.executable, str(path), *args], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("BLOCKED: EXP-001", result.stderr)
