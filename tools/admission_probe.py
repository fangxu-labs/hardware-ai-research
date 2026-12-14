"""Offline synthetic admission comparison; no device probe or production scheduling."""
import argparse
import json
from pathlib import Path

def evaluate(data):
    if data["mode"]!="synthetic":
        raise ValueError("Synthetic fixture only.")
    w,k,peak,f,slo=(data[x] for x in ("weight_bytes","kv_bytes_per_token","peak_gb_s","static_fraction","slo_ms"))
    if min(w,k,peak,f,slo)<=0 or f>1:
        raise ValueError("Positive model parameters and 0 < fraction <= 1 required.")
    results=[]
    for scenario in data["scenarios"]:
        rows=[]
        for c in scenario["cases"]:
            if min(c["batch"],c["context"],c["probe_gb_s"],c["observed_ms"])<=0 or c["probe_gb_s"]>peak:
                raise ValueError("Invalid synthetic workload or probe.")
            traffic=w+c["batch"]*c["context"]*k
            static_ms=traffic/(peak*f*1e6)
            probe_ms=traffic/(c["probe_gb_s"]*1e6)
            rows.append({"id":c["id"],"observed_ms":c["observed_ms"],"actual_slo_met":c["observed_ms"]<=slo,
                         "static_ms":static_ms,"probe_ms":probe_ms,
                         "static_accept":static_ms<=slo,"probe_accept":probe_ms<=slo})
        metrics={}
        for policy in ("static","probe"):
            key=policy+"_accept"
            accepted=sum(row[key] for row in rows)
            metrics[policy]={"accepted":accepted,"violations":sum(row[key] and not row["actual_slo_met"] for row in rows),
                             "false_rejections":sum(not row[key] and row["actual_slo_met"] for row in rows),
                             "successful_admissions":sum(row[key] and row["actual_slo_met"] for row in rows)}
        results.append({"id":scenario["id"],"cases":rows,"metrics":metrics})
    return {"mode":"synthetic","hardware_executed":False,"results":results,
            "note":"Traffic/bandwidth estimate only. Independent held-out observed times are synthetic. Compare false rejections and successful admissions as well as violations; no real SLO or deployment claim."}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture",type=Path)
    a=p.parse_args()
    print(json.dumps(evaluate(json.loads(a.fixture.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2,allow_nan=False))
