import copy
import unittest
from decode_sweep import evaluate

def fixture():
    return dict(kind="synthetic-input",weight_bytes=10_000_000_000,kv_bytes_per_token=100_000,
                independent_probe_gb_s=100,overhead_ms=2,
                sweeps=[dict(batch=b,points=[dict(context=x,split="train" if x in (1000,3000,5000) else "holdout",
                    tpot_ms=[102+b*x*.001]*3) for x in (1000,2000,3000,4000,5000)]) for b in (1,4)])

class DecodeSweepTests(unittest.TestCase):
    def setUp(self):
        self.d=fixture()
    def test_affine(self):
        r=evaluate(self.d)
        self.assertEqual(r["synthetic_affine_hypothesis"],"not-falsified-on-fixture")
        self.assertEqual(r["independent_probe_check"],"match")
        self.assertAlmostEqual(r["sweeps"][0]["slope_implied_gb_s"],100)
        self.assertAlmostEqual(r["sweeps"][1]["intercept_implied_gb_s"],100)
        self.assertFalse(r["hardware_executed"])
    def test_hidden_nonlinearity(self):
        self.d["sweeps"][1]["points"][1]["tpot_ms"]=[500]*3
        r=evaluate(self.d)
        self.assertAlmostEqual(r["sweeps"][1]["train_r2"],1)
        self.assertEqual(r["synthetic_affine_hypothesis"],"falsified-on-fixture")
    def test_batch_slope_nonproportional(self):
        for p in self.d["sweeps"][1]["points"]:
            p["tpot_ms"]=[102+p["context"]*.001]*3
        r=evaluate(self.d)
        self.assertFalse(r["slope_proportional_to_batch"])
        self.assertEqual(r["synthetic_affine_hypothesis"],"falsified-on-fixture")
    def test_batch_intercept_nonproportional(self):
        for p in self.d["sweeps"][1]["points"]:
            p["tpot_ms"]=[200+p["context"]*.004]*3
        self.assertFalse(evaluate(self.d)["intercepts_consistent"])
    def test_independent_probe_mismatch(self):
        self.d["independent_probe_gb_s"]=50
        r=evaluate(self.d)
        self.assertEqual(r["independent_probe_check"],"mismatch")
        self.assertEqual(r["scientific_verdict"],"real-device-hypothesis-unverified")
    def test_no_independent_probe(self):
        self.d["independent_probe_gb_s"]=None
        self.assertEqual(evaluate(self.d)["independent_probe_check"],"not-evaluated")
    def test_no_overhead(self):
        self.d["overhead_ms"]=None
        self.assertEqual(evaluate(self.d)["independent_probe_check"],"not-evaluated")
    def test_constant(self):
        for p in self.d["sweeps"][0]["points"]:
            p["tpot_ms"]=[102]*3
        r=evaluate(self.d)
        self.assertIsNone(r["sweeps"][0]["train_r2"])
        self.assertEqual(r["synthetic_affine_hypothesis"],"falsified-on-fixture")
    def test_real_input_rejected(self):
        self.d["kind"]="real-measurement"
        with self.assertRaises(ValueError):
            evaluate(self.d)
    def test_holdout_mismatch(self):
        self.d["sweeps"][0]["points"][1]["split"]="train"
        with self.assertRaises(ValueError):
            evaluate(self.d)
    def test_duplicate_context(self):
        self.d["sweeps"][0]["points"].append(copy.deepcopy(self.d["sweeps"][0]["points"][0]))
        with self.assertRaises(ValueError):
            evaluate(self.d)
    def test_extrapolation_rejected(self):
        for s in self.d["sweeps"]:
            s["points"][0]["split"]="holdout"
            s["points"][1]["split"]="train"
        with self.assertRaises(ValueError):
            evaluate(self.d)
    def test_nonfinite_rejected(self):
        self.d["sweeps"][0]["points"][0]["tpot_ms"]=[float("nan")]*3
        with self.assertRaises(ValueError):
            evaluate(self.d)
    def test_insufficient_repetitions(self):
        self.d["sweeps"][0]["points"][0]["tpot_ms"]=[103]
        with self.assertRaises(ValueError):
            evaluate(self.d)

if __name__=="__main__":
    unittest.main()
