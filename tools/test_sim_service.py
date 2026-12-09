import importlib.util
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("sim",ROOT/"tools/sim_service.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class SimulationTests(unittest.TestCase):
    def test_burst(self):
        requests=json.loads((ROOT/"data/simulation/queue-burst.json").read_text())["requests"]
        a=m.simulate(requests,1);b=m.simulate(requests,2)
        self.assertEqual(a["queue_p95_s"],5)
        self.assertEqual(a["latency_p95_s"],6)
        self.assertEqual(b["queue_p95_s"],1)
        self.assertEqual(b["latency_p95_s"],2)
        self.assertFalse(b["hardware_executed"])
    def test_idle_and_empty(self):
        self.assertIsNone(m.simulate([],1)["latency_p95_s"])
        r=m.simulate([{"id":"a","arrival_s":10,"service_s":2}],1)
        self.assertEqual(r["requests"][0]["queue_s"],0)
        self.assertEqual(r["latency_p95_s"],2)
    def test_invalid(self):
        for rows in ([{"id":"a","arrival_s":0,"service_s":0}],[{"id":"a","arrival_s":0,"service_s":float("nan")}],[{"id":"a","arrival_s":-1,"service_s":1}],[{"id":"a","arrival_s":0,"service_s":1}]*2):
            with self.assertRaises(ValueError):m.simulate(rows,1)
        with self.assertRaises(ValueError):m.simulate([],0)
