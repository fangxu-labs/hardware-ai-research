"""Tests for the EXP-001 v2 manifest contract: the JSON Schema file,
the wrapper's own manifest validation, and the performance record.
All runs use the mock engine; no device, no llama.cpp, no downloads.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

try:
    import jsonschema
except ImportError:  # pragma: no cover - venv normally provides it
    jsonschema = None

REPO = Path(__file__).resolve().parents[1]
EXP = REPO / "scripts" / "experiments" / "dgx-spark-001"
SCHEMA_PATH = REPO / "data" / "experiment-manifest.schema.json"
sys.path.insert(0, str(EXP))

from run_bench_v2 import (BenchError, build_performance_record,  # noqa: E402
                          validate_manifest)


def load_schema():
    return json.loads(SCHEMA_PATH.read_text())


@unittest.skipUnless(jsonschema is not None, "jsonschema not installed")
class TestManifestSchema(unittest.TestCase):
    def test_schema_file_is_valid(self):
        schema = load_schema()
        jsonschema.validators.validator_for(schema).check_schema(schema)
        self.assertEqual(schema["properties"]["manifest_version"]["const"], 2)

    def _run_mock_ok(self, tmp):
        model_dir = Path(tmp) / "models"
        model_dir.mkdir()
        fake = model_dir / "test-Q4_K_M.gguf"
        fake.write_bytes(b"GGUF" + b"\x00" * 4092)
        record = {
            "filename": fake.name,
            "bytes": fake.stat().st_size,
            "sha256": hashlib.sha256(fake.read_bytes()).hexdigest(),
            "quant": "Q4_K_M", "magic_ok": True,
            "llama_cpp_loadable": True,
        }
        pre = {"tool": "precheck_v2", "version": 2, "verdict": "pass",
               "engine": {"help_sha256": None}, "models": [record],
               "shard_groups": [{
                   "group": fake.name, "shard_count_expected": 1,
                   "shards": [record], "complete": True, "missing": [],
               }]}
        pre_path = Path(tmp) / "precheck.json"
        pre_path.write_text(json.dumps(pre))
        shim = Path(tmp) / "fake-bench.sh"
        shim.write_text(
            "#!/bin/sh\n"
            "exec %s %s --scenario offload-log --model-size %d "
            "--model-filename %s \"$@\"\n"
            % (sys.executable, EXP / "mock_llama_bench.py",
               fake.stat().st_size, fake.name))
        shim.chmod(0o755)
        out = Path(tmp) / "out"
        r = subprocess.run(
            [sys.executable, "-c",
             "import sys; sys.path.insert(0, " + repr(str(EXP)) + "); "
             "from run_bench_v2 import main; raise SystemExit(main())",
             "--model", str(fake), "--precheck", str(pre_path),
             "--ngl", "-1", "--out-dir", str(out),
             "--llama-bench", str(shim), "--operator", "tester"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads((out / "manifest.json").read_text()), out

    def test_passed_manifest_validates_against_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest, _out = self._run_mock_ok(tmp)
            jsonschema.validate(manifest, load_schema())
            self.assertEqual(manifest["operator"], "tester")
            self.assertEqual(manifest["ngl_actual"], 28)

    def test_failed_manifest_missing_reason_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest, _out = self._run_mock_ok(tmp)
            manifest["status"] = "failed"
            manifest["reason"] = None
            manifest["results"] = None
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(manifest, load_schema())

    def test_manifest_with_unknown_field_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest, _out = self._run_mock_ok(tmp)
            manifest["surprise_field"] = 1
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(manifest, load_schema())

    def test_passed_manifest_without_results_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest, _out = self._run_mock_ok(tmp)
            manifest["results"] = None
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(manifest, load_schema())

    def test_ngl_actual_without_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest, _out = self._run_mock_ok(tmp)
            manifest["ngl_actual_source"] = None
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(manifest, load_schema())


class TestValidateManifest(unittest.TestCase):
    def _minimal(self):
        return {
            "tool": "run_bench_v2", "manifest_version": 2,
            "protocol": "EXP-001 v2",
            "started_utc": "2026-12-09T00:00:00Z",
            "finished_utc": "2026-12-09T00:00:01Z",
            "duration_seconds": 1.0, "status": "failed",
            "reason": "boom", "operator": "tester",
            "command": None, "command_string": None, "exit_code": None,
            "ngl_requested": -1, "ngl_actual": None,
            "ngl_actual_source": None,
            "ngl_actual_unverified_reason": "no log",
            "precheck": None, "environment": None, "model": None,
            "results": None,
            "raw_output": {"file": None, "sha256": None},
            "stderr_log": {"file": None, "sha256": None},
            "performance_file": None,
        }

    def test_minimal_failed_manifest_valid(self):
        validate_manifest(self._minimal())

    def test_missing_field_rejected(self):
        m = self._minimal()
        del m["operator"]
        with self.assertRaises(BenchError):
            validate_manifest(m)

    def test_passed_without_results_rejected(self):
        m = self._minimal()
        m["status"] = "passed"
        m["results"] = None
        m["exit_code"] = 0
        with self.assertRaises(BenchError):
            validate_manifest(m)

    def test_ngl_actual_without_source_rejected(self):
        m = self._minimal()
        m["ngl_actual"] = 28
        m["ngl_actual_source"] = None
        with self.assertRaises(BenchError):
            validate_manifest(m)

    def test_ngl_actual_null_without_reason_rejected(self):
        m = self._minimal()
        m["ngl_actual_unverified_reason"] = None
        with self.assertRaises(BenchError):
            validate_manifest(m)


class TestPerformanceRecord(unittest.TestCase):
    def test_record_values(self):
        manifest = {
            "protocol": "EXP-001 v2",
            "started_utc": "2026-12-09T00:00:00Z",
            "finished_utc": "2026-12-09T00:00:02Z",
            "model": {"filename": "m.gguf", "bytes": 4677120000,
                      "quant": "Q4_K_M"},
            "ngl_requested": -1, "ngl_actual": 28,
            "ngl_actual_source": "stderr-log",
        }
        results = {
            "tpot_ms_per_token": 8.339309375,
            "total_throughput_tokens_per_s": 119.915244,
            "pp": {"avg_ts": 7285.676949,
                   "samples_stats": {"n": 5, "mean_ns": 72115640.0,
                                     "stddev_ns": 982040.0,
                                     "stddev_over_mean": 0.0136,
                                     "min_ns": 70745500,
                                     "max_ns": 74601900}},
            "tg": {"avg_ts": 119.915244,
                   "samples_stats": {"n": 5, "mean_ns": 1067400000.0,
                                     "stddev_ns": 3834831.0,
                                     "stddev_over_mean": 0.0036,
                                     "min_ns": 1065000000,
                                     "max_ns": 1069000000}},
            "apparent_weight_throughput_gb_s": 560.85,
            "apparent_note": "APPARENT, not measured DRAM bandwidth.",
        }
        perf = build_performance_record(manifest, results, 2.5)
        self.assertEqual(perf["tpot_ms_per_token"], 8.339309375)
        self.assertEqual(perf["stability"]["verdict"], "stable")
        self.assertEqual(perf["stability"]["threshold"], 0.20)
        self.assertEqual(perf["wall_time_seconds"], 2.5)
        self.assertEqual(perf["ngl_actual"], 28)

    def test_unstable_record_flagged(self):
        manifest = {
            "protocol": "EXP-001 v2",
            "started_utc": "2026-12-09T00:00:00Z",
            "finished_utc": "2026-12-09T00:00:02Z",
            "model": {"filename": "m.gguf", "bytes": 100,
                      "quant": "Q4_K_M"},
            "ngl_requested": -1, "ngl_actual": None,
            "ngl_actual_source": None,
        }
        stats = {"n": 5, "mean_ns": 1013486320.0,
                 "stddev_ns": 500900000.0, "stddev_over_mean": 0.494,
                 "min_ns": 500000000, "max_ns": 1500000000}
        results = {
            "tpot_ms_per_token": 7.9,
            "total_throughput_tokens_per_s": 126.3,
            "pp": {"avg_ts": 7285.0, "samples_stats": stats},
            "tg": {"avg_ts": 126.3, "samples_stats": stats},
            "apparent_weight_throughput_gb_s": 12.6,
            "apparent_note": "APPARENT, not measured DRAM bandwidth.",
        }
        perf = build_performance_record(manifest, results, 1.0)
        self.assertEqual(perf["stability"]["verdict"], "unstable")


if __name__ == "__main__":
    unittest.main()
