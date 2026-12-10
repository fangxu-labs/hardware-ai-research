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

from run_bench_v2 import (BenchError, parse_bench_output,  # noqa: E402
                          parse_offload_log)

FIXTURE_OK = (EXP / "fixtures" / "llama-bench-ok.json").read_text()
FIXTURE_MISSING = (EXP / "fixtures" / "llama-bench-missing-fields.json").read_text()
FIXTURE_UNSTABLE = (EXP / "fixtures" / "llama-bench-unstable.json").read_text()
FIXTURE_NGL_MISMATCH = (EXP / "fixtures" / "llama-bench-ngl-mismatch.json").read_text()
MODEL_NAME = "Qwen2.5-7B-Instruct-Q4_K_M.gguf"
MODEL_SIZE = 4677120000


class TestParseBenchOutput(unittest.TestCase):
    def test_ok_fixture_derives_tpot_and_apparent_throughput(self):
        r = parse_bench_output(FIXTURE_OK, MODEL_NAME, MODEL_SIZE,
                               expected_ngl=-1)
        # avg_ns 1067431600 for 128 tokens -> 8.339309375 ms/token
        self.assertAlmostEqual(r["tpot_ms_per_token"], 8.339309375, places=5)
        # apparent = 4677120000 B / 0.008339309375 s
        self.assertAlmostEqual(r["apparent_weight_throughput_gb_s"],
                               560.85, delta=0.1)
        self.assertEqual(r["total_throughput_tokens_per_s"], 119.915244)
        self.assertEqual(r["pp"]["avg_ts"], 7285.676949)
        self.assertIn("not measured DRAM bandwidth",
                      r["apparent_note"])
        # per-sample statistics are derived, not copied from the engine
        self.assertEqual(r["tg"]["samples_stats"]["n"], 5)
        self.assertAlmostEqual(r["tg"]["samples_stats"]["mean_ns"],
                               1067400000.0)
        self.assertLess(r["tg"]["samples_stats"]["stddev_over_mean"], 0.01)
        self.assertEqual(r["engine"]["n_gpu_layers_requested"], -1)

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

    def test_ngl_mismatch_rejected(self):
        with self.assertRaises(BenchError) as cm:
            parse_bench_output(FIXTURE_NGL_MISMATCH, MODEL_NAME, MODEL_SIZE,
                               expected_ngl=-1)
        self.assertIn("n_gpu_layers mismatch", str(cm.exception))

    def test_ngl_match_accepted(self):
        r = parse_bench_output(FIXTURE_NGL_MISMATCH, MODEL_NAME, MODEL_SIZE,
                               expected_ngl=999)
        self.assertEqual(r["engine"]["n_gpu_layers_requested"], 999)

    def test_pp_tg_build_commit_mismatch_rejected(self):
        rows = json.loads(FIXTURE_OK)
        rows[0]["build_commit"] = "deadbeef"
        with self.assertRaises(BenchError) as cm:
            parse_bench_output(json.dumps(rows), MODEL_NAME, MODEL_SIZE)
        self.assertIn("pp/tg rows disagree", str(cm.exception))

    def test_unstable_fixture_parses_but_exceeds_gate(self):
        r = parse_bench_output(FIXTURE_UNSTABLE, MODEL_NAME, MODEL_SIZE,
                               expected_ngl=-1)
        self.assertGreater(
            r["tg"]["samples_stats"]["stddev_over_mean"], 0.20)
        with self.assertRaises(BenchError):
            parse_bench_output(FIXTURE_OK, "other.gguf", MODEL_SIZE)

    def test_size_mismatch_rejected(self):
        with self.assertRaises(BenchError):
            parse_bench_output(FIXTURE_OK, MODEL_NAME, 12345)


class TestParseOffloadLog(unittest.TestCase):
    def test_matching_line_parsed(self):
        self.assertEqual(
            parse_offload_log(
                "llama_model_load: offloaded 28/28 layers to GPU\n"),
            (28, 28))

    def test_last_matching_line_wins(self):
        self.assertEqual(
            parse_offload_log(
                "offloaded 10/28 layers to GPU\n"
                "offloaded 28/28 layers to GPU\n"),
            (28, 28))

    def test_no_match_returns_none(self):
        self.assertIsNone(parse_offload_log("some other log line\n"))
        self.assertIsNone(parse_offload_log(""))
        self.assertIsNone(parse_offload_log(None))

    def test_partial_offload_parsed(self):
        # A partial offload is real evidence, not an error: the caller
        # records the numbers and the run is judged on them.
        self.assertEqual(
            parse_offload_log("Offloaded 12/32 Layers to GPU"),
            (12, 32))


class TestWrapperEndToEnd(unittest.TestCase):
    def _setup_run(self, tmp, scenario, extra_shim_args=""):
        model_dir = Path(tmp) / "models"
        model_dir.mkdir()
        fake = model_dir / "test-Q4_K_M.gguf"
        fake.write_bytes(b"GGUF" + b"\x00" * 4092)
        record = {
            "filename": fake.name,
            "bytes": fake.stat().st_size,
            "sha256": hashlib.sha256(fake.read_bytes()).hexdigest(),
            "quant": "Q4_K_M",
            "magic_ok": True,
            "llama_cpp_loadable": True,
        }
        pre = {
            "tool": "precheck_v2", "version": 2, "verdict": "pass",
            "engine": {"help_sha256": None},
            "models": [record],
            "shard_groups": [{
                "group": fake.name, "shard_count_expected": 1,
                "shards": [record], "complete": True, "missing": [],
            }],
        }
        pre_path = Path(tmp) / "precheck.json"
        pre_path.write_text(json.dumps(pre))
        # A shell shim so the mock gets its scenario/override args.
        shim = Path(tmp) / "fake-bench.sh"
        shim.write_text(
            "#!/bin/sh\n"
            "exec %s %s --scenario %s --model-size %d "
            "--model-filename %s %s \"$@\"\n"
            % (sys.executable, EXP / "mock_llama_bench.py", scenario,
               fake.stat().st_size, fake.name, extra_shim_args))
        shim.chmod(0o755)
        return fake, pre_path, shim

    def _run_wrapper(self, tmp, scenario, timeout=None, extra_shim_args=""):
        fake, pre_path, shim = self._setup_run(tmp, scenario, extra_shim_args)
        out = Path(tmp) / "out"
        argv = [
            sys.executable, "-c", "import sys; sys.path.insert(0, "+repr(str(EXP))+"); from run_bench_v2 import main; raise SystemExit(main())",
            "--model", str(fake), "--precheck", str(pre_path),
            "--ngl", "-1", "--out-dir", str(out),
            "--llama-bench", str(shim)]
        if timeout is not None:
            argv += ["--timeout", str(timeout)]
        r = subprocess.run(argv, capture_output=True, text=True)
        manifest = json.loads((out / "manifest.json").read_text())
        return r, manifest, out

    def test_mock_ok_produces_complete_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, out = self._run_wrapper(tmp, "ok")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(manifest["status"], "passed")
            self.assertEqual(manifest["manifest_version"], 2)
            self.assertEqual(manifest["model"]["quant"], "Q4_K_M")
            self.assertEqual(len(manifest["model"]["shards"]), 1)
            self.assertTrue(manifest["model"]["magic_ok"])
            self.assertEqual(manifest["ngl_requested"], -1)
            # No offload evidence in the plain ok mock: recorded as
            # unverified, never filled in from the requested value.
            self.assertIsNone(manifest["ngl_actual"])
            self.assertIsNone(manifest["ngl_actual_source"])
            self.assertIn("unverified",
                          manifest["ngl_actual_unverified_reason"])
            self.assertEqual(manifest["exit_code"], 0)
            self.assertEqual(manifest["precheck"]["verdict"], "pass")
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
            self.assertEqual(manifest["performance_file"],
                             "performance.json")
            perf = json.loads((out / "performance.json").read_text())
            self.assertAlmostEqual(perf["tpot_ms_per_token"],
                                   8.339309375, places=5)
            self.assertEqual(perf["stability"]["verdict"], "stable")
            self.assertEqual(perf["ngl_actual"], None)
            self.assertGreaterEqual(perf["wall_time_seconds"], 0)
            # Raw output and stderr log are archived with their hashes.
            self.assertEqual(
                manifest["raw_output"]["sha256"],
                hashlib.sha256(
                    (out / "llama-bench-raw.json").read_bytes()).hexdigest())
            self.assertTrue((out / "llama-bench-stderr.log").exists())

    def test_mock_missing_fields_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, out = self._run_wrapper(tmp, "missing-fields")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("missing field", manifest["reason"])
            self.assertIsNone(manifest["results"])
            self.assertIsNone(manifest["performance_file"])
            self.assertFalse((out / "performance.json").exists())

    def test_mock_empty_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, _out = self._run_wrapper(tmp, "empty")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("empty", manifest["reason"])

    def test_mock_engine_failure_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, _out = self._run_wrapper(tmp, "fail")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("exit code", manifest["reason"])

    def test_mock_timeout_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, out = self._run_wrapper(tmp, "timeout", timeout=1)
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("timed out", manifest["reason"])
            self.assertIsNone(manifest["results"])
            self.assertFalse((out / "performance.json").exists())

    def test_mock_unstable_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, _out = self._run_wrapper(tmp, "unstable")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("unstable", manifest["reason"])

    def test_mock_ngl_mismatch_fails_with_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, _out = self._run_wrapper(tmp, "ngl-mismatch")
            self.assertEqual(r.returncode, 2)
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("n_gpu_layers mismatch", manifest["reason"])

    def test_mock_offload_log_records_actual_layers(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, manifest, out = self._run_wrapper(tmp, "offload-log")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(manifest["status"], "passed")
            self.assertEqual(manifest["ngl_actual"], 28)
            self.assertEqual(manifest["ngl_actual_source"], "stderr-log")
            self.assertIsNone(manifest["ngl_actual_unverified_reason"])
            self.assertIn("SIMULATED",
                          (out / "llama-bench-stderr.log").read_text())
            perf = json.loads((out / "performance.json").read_text())
            self.assertEqual(perf["ngl_actual"], 28)

    def test_model_without_gguf_magic_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            fake = model_dir / "bad-Q4_K_M.gguf"
            fake.write_bytes(b"\x00" * 4096)  # no GGUF magic
            record = {
                "filename": fake.name,
                "bytes": fake.stat().st_size,
                "sha256": hashlib.sha256(fake.read_bytes()).hexdigest(),
                "quant": "Q4_K_M", "magic_ok": False,
                "llama_cpp_loadable": True,
            }
            pre = {"tool": "precheck_v2", "version": 2, "verdict": "pass",
                   "engine": {"help_sha256": None}, "models": [record],
                   "shard_groups": []}
            pre_path = Path(tmp) / "precheck.json"
            pre_path.write_text(json.dumps(pre))
            out = Path(tmp) / "out"
            r = subprocess.run(
                [sys.executable, "-c",
                 "import sys; sys.path.insert(0, " + repr(str(EXP)) + "); "
                 "from run_bench_v2 import main; raise SystemExit(main())",
                 "--model", str(fake), "--precheck", str(pre_path),
                 "--ngl", "-1", "--out-dir", str(out),
                 "--llama-bench", "true"],
                capture_output=True, text=True)
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(r.returncode, 2)
            self.assertIn("GGUF magic", manifest["reason"])


class TestShardGroupsEndToEnd(unittest.TestCase):
    def _make_shard_setup(self, tmp, shard_files):
        """Build a model dir, run the REAL precheck on it, and return the
        dir plus a precheck report whose verdict is flipped to 'pass' to
        simulate the same report on a DGX Spark host (this machine has no
        GPU, so the real verdict is 'blocked'; the shard data itself is
        real precheck output)."""
        model_dir = Path(tmp) / "models"
        model_dir.mkdir()
        for name, data in shard_files:
            (model_dir / name).write_bytes(data)
        r = subprocess.run(
            [sys.executable, str(EXP / "precheck_v2.py"),
             "--model-dir", str(model_dir)],
            capture_output=True, text=True)
        report = json.loads(r.stdout)
        report["verdict"] = "pass"
        pre_path = Path(tmp) / "precheck.json"
        pre_path.write_text(json.dumps(report))
        return model_dir, pre_path

    def _run_shard_wrapper(self, tmp, model_dir, pre_path, first_shard):
        shim = Path(tmp) / "fake-bench.sh"
        first = model_dir / first_shard
        shim.write_text(
            "#!/bin/sh\n"
            "exec %s %s --scenario ok --model-size %d "
            "--model-filename %s \"$@\"\n"
            % (sys.executable, EXP / "mock_llama_bench.py",
               first.stat().st_size, first.name))
        shim.chmod(0o755)
        out = Path(tmp) / "out"
        r = subprocess.run(
            [sys.executable, "-c",
             "import sys; sys.path.insert(0, " + repr(str(EXP)) + "); "
             "from run_bench_v2 import main; raise SystemExit(main())",
             "--model", str(first), "--precheck", str(pre_path),
             "--ngl", "-1", "--out-dir", str(out),
             "--llama-bench", str(shim)],
            capture_output=True, text=True)
        manifest = json.loads((out / "manifest.json").read_text())
        return r, manifest

    def test_complete_two_shard_model_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir, pre_path = self._make_shard_setup(tmp, [
                ("test-00001-of-00002.gguf", b"GGUF" + b"\x00" * 100),
                ("test-00002-of-00002.gguf", b"GGUF" + b"\x00" * 200),
            ])
            r, manifest = self._run_shard_wrapper(
                tmp, model_dir, pre_path, "test-00001-of-00002.gguf")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(manifest["status"], "passed")
            self.assertEqual(
                [s["filename"] for s in manifest["model"]["shards"]],
                ["test-00001-of-00002.gguf", "test-00002-of-00002.gguf"])

    def test_corrupted_second_shard_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir, pre_path = self._make_shard_setup(tmp, [
                ("test-00001-of-00002.gguf", b"GGUF" + b"\x00" * 100),
                ("test-00002-of-00002.gguf", b"GGUF" + b"\x00" * 200),
            ])
            # Corrupt shard 2 after the precheck (same size, new bytes).
            (model_dir / "test-00002-of-00002.gguf").write_bytes(
                b"GGUF" + b"\x01" * 200)
            r, manifest = self._run_shard_wrapper(
                tmp, model_dir, pre_path, "test-00001-of-00002.gguf")
            self.assertEqual(r.returncode, 2)
            self.assertIn("shard SHA256 changed", manifest["reason"])

    def test_incomplete_split_model_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir, pre_path = self._make_shard_setup(tmp, [
                ("test-00001-of-00002.gguf", b"GGUF" + b"\x00" * 100),
            ])
            r, manifest = self._run_shard_wrapper(
                tmp, model_dir, pre_path, "test-00001-of-00002.gguf")
            self.assertEqual(r.returncode, 2)
            self.assertIn("incomplete", manifest["reason"])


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
            self.assertTrue(report["models"][0]["magic_ok"])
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
            self.assertFalse(report["models"][0]["magic_ok"])

    def test_shard_grouping_complete_and_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            (model_dir / "a-00001-of-00002.gguf").write_bytes(
                b"GGUF" + b"\x00" * 10)
            (model_dir / "a-00002-of-00002.gguf").write_bytes(
                b"GGUF" + b"\x00" * 20)
            (model_dir / "single-Q4_K_M.gguf").write_bytes(
                b"GGUF" + b"\x00" * 10)
            r = subprocess.run(
                [sys.executable, str(EXP / "precheck_v2.py"),
                 "--model-dir", str(model_dir)],
                capture_output=True, text=True)
            report = json.loads(r.stdout)
            self.assertEqual(len(report["shard_groups"]), 2)
            split = report["shard_groups"][0]
            self.assertEqual(split["group"], "a")
            self.assertTrue(split["complete"])
            self.assertEqual(split["missing"], [])
            self.assertEqual(len(split["shards"]), 2)
            single = report["shard_groups"][1]
            self.assertEqual(single["shard_count_expected"], 1)
            self.assertTrue(single["complete"])

            (model_dir / "a-00002-of-00002.gguf").unlink()
            r = subprocess.run(
                [sys.executable, str(EXP / "precheck_v2.py"),
                 "--model-dir", str(model_dir)],
                capture_output=True, text=True)
            report = json.loads(r.stdout)
            split = report["shard_groups"][0]
            self.assertFalse(split["complete"])
            self.assertEqual(split["missing"], [2])
            self.assertTrue(any(
                c["name"] == "shards_a" and c["status"] == "warn"
                for c in report["checks"]))

    def test_help_sha_comparison_with_fake_engine(self):
        with tempfile.TemporaryDirectory() as tmp:
            bindir = Path(tmp) / "bin"
            bindir.mkdir()
            fake = bindir / "llama-bench"
            fake.write_text(
                "#!/bin/sh\n"
                "if [ \"$1\" = \"--list-devices\" ]; then "
                "echo 'device 0: Fake GPU'; exit 0; fi\n"
                "if [ \"$1\" = \"--help\" ]; then "
                "echo 'fake llama-bench help text'; exit 0; fi\n"
                "exit 0\n")
            fake.chmod(0o755)
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            (model_dir / "x-Q4_K_M.gguf").write_bytes(b"GGUF" + b"\x00" * 4)
            env = dict(os.environ)
            env["PATH"] = str(bindir) + os.pathsep + env["PATH"]
            help_sha = hashlib.sha256(
                b"fake llama-bench help text\n").hexdigest()
            base = [sys.executable, str(EXP / "precheck_v2.py"),
                    "--model-dir", str(model_dir)]
            r = subprocess.run(base + ["--expected-help-sha256", help_sha],
                               capture_output=True, text=True, env=env)
            report = json.loads(r.stdout)
            self.assertTrue(any(
                c["name"] == "engine_help_sha" and c["status"] == "pass"
                for c in report["checks"]))
            r = subprocess.run(
                base + ["--expected-help-sha256", "0" * 64],
                capture_output=True, text=True, env=env)
            report = json.loads(r.stdout)
            self.assertEqual(report["verdict"], "blocked")
            self.assertTrue(any(
                c["name"] == "engine_help_sha" and c["status"] == "blocked"
                for c in report["checks"]))

    def test_out_dir_disk_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            model_dir = Path(tmp) / "models"
            model_dir.mkdir()
            (model_dir / "x-Q4_K_M.gguf").write_bytes(b"GGUF" + b"\x00" * 4)
            out_dir = Path(tmp) / "results"
            out_dir.mkdir()
            r = subprocess.run(
                [sys.executable, str(EXP / "precheck_v2.py"),
                 "--model-dir", str(model_dir), "--out-dir", str(out_dir)],
                capture_output=True, text=True)
            report = json.loads(r.stdout)
            self.assertIsNotNone(report["disk"]["out_dir_free_bytes"])
            # The verdict follows the 1 GiB rule, whatever this machine
            # has free (this VM's /tmp is under 1 GiB, so 'warn' here).
            import shutil as _shutil
            expected = ("pass" if _shutil.disk_usage(out_dir).free >= 1 << 30
                        else "warn")
            self.assertTrue(any(
                c["name"] == "disk_out_dir" and c["status"] == expected
                for c in report["checks"]))


if __name__ == "__main__":
    unittest.main()
