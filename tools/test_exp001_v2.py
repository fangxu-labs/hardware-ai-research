"""Tests for EXP-001 v2 (protocol revision): bench wrapper, mock fixtures,
and the read-only precheck. No device, no llama.cpp, no downloads.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
EXP = REPO / "scripts" / "experiments" / "dgx-spark-001"
sys.path.insert(0, str(EXP))

from run_bench_v2 import BenchError, parse_bench_output  # noqa: E402

FIXTURE_OK = (EXP / "fixtures" / "llama-bench-ok.json").read_text()
FIXTURE_MISSING = (EXP / "fixtures" / "llama-bench-missing-fields.json").read_text()
MODEL_NAME = "Qwen2.5-7B-Instruct-Q4_K_M.gguf"
MODEL_SIZE = 4677120000


class TestParseBenchOutput(unittest.TestCase):
    def test_ok_fixture_derives_tpot_and_apparent_throughput(self):
        r = parse_bench_output(FIXTURE_OK, MODEL_NAME, MODEL_SIZE)
        # avg_ns 1067431600 for 128 tokens -> 8.339309375 ms/token
        self.assertAlmostEqual(r["tpot_ms_per_token"], 8.339309375, places=5)
        # apparent = 4677120000 B / 0.008339309375 s
        self.assertAlmostEqual(r["apparent_weight_throughput_gb_s"],
                               560.85, delta=0.1)
        self.assertEqual(r["total_throughput_tokens_per_s"], 119.915244)
        self.assertEqual(r["pp"]["avg_ts"], 7285.676949)
        self.assertIn("not measured DRAM bandwidth",
                      r["apparent_note"])

    def test_combined_row_not_pure_generation(self):
        rows=json.loads(FIXTURE_OK)
        rows[1]["n_prompt"]=512
        with self.assertRaises(BenchError):
            parse_bench_output(json.dumps(rows), MODEL_NAME, MODEL_SIZE)

    def test_real_cli_remains_blocked(self):
        r=subprocess.run([sys.executable,str(EXP / "run_bench_v2.py")],capture_output=True,text=True)
        self.assertEqual(r.returncode,2)
        self.assertIn("BLOCKED",r.stderr)

    def test_missing_fields_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output(FIXTURE_MISSING, MODEL_NAME, MODEL_SIZE)

    def test_empty_output_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output("", MODEL_NAME, MODEL_SIZE)

    def test_invalid_json_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output("{not json", MODEL_NAME, MODEL_SIZE)

    def test_filename_mismatch_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output(FIXTURE_OK, "other.gguf", MODEL_SIZE)

    def test_size_mismatch_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output(FIXTURE_OK, MODEL_NAME, 12345)


class TestWrapperEndToEnd(unittest.TestCase):
    def _setup_run(self, tmp, scenario):
        model_dir = Path(tmp) / "models"
        model_dir.mkdir()
        fake = model_dir / "test-Q4_K_M.gguf"
        fake.write_bytes(b"\x00" * 4096)
        pre = {
            "tool": "precheck_v2", "version": 1, "verdict": "pass",
            "models": [{
                "filename": fake.name,
                "bytes": fake.stat().st_size,
                "sha256": hashlib.sha256(fake.read_bytes()).hexdigest(),
                "quant": "Q4_K_M",
                "llama_cpp_loadable": True,
            }],
        }
        pre_path = Path(tmp) / "precheck.json"
        pre_path.write_text(json.dumps(pre))
        # A shell shim so the mock gets its scenario/override args.
        shim = Path(tmp) / "fake-bench.sh"
        shim.write_text(
            "#!/bin/sh\n"
            "exec %s %s --scenario %s --model-size %d "
            "--model-filename %s \"$@\"\n"
            % (sys.executable, EXP / "mock_llama_bench.py", scenario,
               fake.stat().st_size, fake.name))
        shim.chmod(0o755)
        return fake, pre_path, shim

    def _run_wrapper(self, tmp, scenario):
        fake, pre_path, shim = self._setup_run(tmp, scenario)
        out = Path(tmp) / "out"
        r = subprocess.run(
            [sys.executable, "-c", "import sys; sys.path.insert(0, "+repr(str(EXP))+"); from run_bench_v2 import main; raise SystemExit(main())",
             "--model", str(fake), "--precheck", str(pre_path),
             "--ngl", "-1", "--out-dir", str(out),
             "--llama-bench", str(shim)],
            capture_output=True, text=True)
        manifest = json.loads((out / "manifest.json").read_text())
        return r, manifest

    def test_mock_ok_produces_complete_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest = self._run_wrapper(tmp, "ok")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(manifest["status"], "passed")
            self.assertEqual(manifest["model"]["quant"], "Q4_K_M")
            self.assertEqual(manifest["ngl"], -1)
            self.assertIsNotNone(manifest["results"]["tpot_ms_per_token"])
            self.assertEqual(
                manifest["results"]["engine"]["build_commit"], "8cf427ff")
            self.assertTrue(manifest["command"][0].endswith("fake-bench.sh"))
            self.assertEqual(manifest["command"][1], "-m")
            self.assertTrue(manifest["command"][2].endswith(
                "test-Q4_K_M.gguf"))
            self.assertEqual(manifest["command"][3:],
                             ["-p", "512", "-n", "128", "-r", "5",
                              "-o", "json", "-ngl", "-1"])

    def test_mock_missing_fields_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest = self._run_wrapper(tmp, "missing-fields")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("missing field", manifest["reason"])
            self.assertIsNone(manifest["results"])

    def test_mock_empty_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest = self._run_wrapper(tmp, "empty")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("empty", manifest["reason"])

    def test_mock_engine_failure_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest = self._run_wrapper(tmp, "fail")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("exit code", manifest["reason"])


class TestPrecheckV2(unittest.TestCase):
    def test_blocked_without_gpu_and_no_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            gguf = model_dir / "tiny-Q4_K_M.gguf"
            gguf.write_bytes(b"GGUF" + b"\x00" * 100)
            (model_dir / "weights.safetensors").write_bytes(b"\x00" * 10)
            before = set(os.listdir(tmp))
            r = subprocess.run(
                [sys.executable, str(EXP / "precheck_v2.py"),
                 "--model-dir", str(model_dir)],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)  # no GPU on this machine
            report = json.loads(r.stdout)
            self.assertEqual(report["verdict"], "blocked")
            self.assertEqual(len(report["models"]), 1)
            self.assertEqual(report["models"][0]["quant"], "Q4_K_M")
            self.assertEqual(report["models"][0]["sha256"],
                             hashlib.sha256(gguf.read_bytes()).hexdigest())
            self.assertEqual(len(report["safetensors"]), 1)
            self.assertFalse(report["safetensors"][0]["llama_cpp_loadable"])
            self.assertEqual(set(os.listdir(tmp)), before)  # wrote nothing

    def test_unknown_quant_flagged_not_guessed(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            (model_dir / "mystery.gguf").write_bytes(b"\x00" * 8)
            r = subprocess.run(
                [sys.executable, str(EXP / "precheck_v2.py"),
                 "--model-dir", str(model_dir)],
                capture_output=True, text=True)
            report = json.loads(r.stdout)
            self.assertEqual(report["models"][0]["quant"], "unknown")


if __name__ == "__main__":
    unittest.main()
