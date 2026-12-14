"""Teaching-only energy integration from synthetic sampled power; standard library."""
import argparse
import json
from math import isfinite
from pathlib import Path

def evaluate(data):
    if data["mode"] != "synthetic" or not data["runs"]:
        raise ValueError("Use the synthetic teaching fixture.")
    if data["boundary"] not in ("whole-system-ac", "device-telemetry"):
        raise ValueError("Specify the measurement boundary.")
    rows = []
    for run in data["runs"]:
        samples = run["samples"]
        if len(samples) < 2 or samples[0][0] != 0:
            raise ValueError("Need at least two samples from t=0.")
        if any(not isfinite(t) or not isfinite(p) or p < 0 for t,p in samples):
            raise ValueError("Invalid time or power.")
        if any(t1 <= t0 for (t0,_),(t1,_) in zip(samples,samples[1:])):
            raise ValueError("Sample times must increase.")
        tokens = run["completed_output_tokens"]
        if type(tokens) is not int or tokens <= 0 or type(run["quality_pass"]) is not bool:
            raise ValueError("Need positive output count and boolean quality result.")
        energy = sum((t1-t0)*(p0+p1)/2 for (t0,p0),(t1,p1) in zip(samples,samples[1:]))
        if energy <= 0:
            raise ValueError("Nonzero energy required for efficiency.")
        duration = samples[-1][0]
        rows.append({"id":run["id"],"duration_s":duration,"output_tokens":tokens,"energy_j":energy,
                     "average_w":energy/duration,"tokens_s":tokens/duration,"joules_per_token":energy/tokens,
                     "quality_pass":run["quality_pass"]})
    return {"mode":"synthetic","boundary":data["boundary"],"runs":rows,
            "aggregate_joules_per_token":sum(x["energy_j"] for x in rows)/sum(x["output_tokens"] for x in rows),
            "quality_pass":all(x["quality_pass"] for x in rows),
            "note":"All attempts retained. No measured hardware performance or real energy claim."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture",type=Path)
    a=p.parse_args()
    print(json.dumps(evaluate(json.loads(a.fixture.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2))
