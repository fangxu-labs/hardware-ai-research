"""Offline rank placement budget and whole-replica failure-domain planning."""
import argparse
import json
from pathlib import Path

def evaluate(plan):
    if plan["mode"] not in ("synthetic", "candidate"):
        raise ValueError("mode must be synthetic or candidate")
    devices = {d["id"]: d for d in plan["devices"]}
    if not devices or len(devices) != len(plan["devices"]):
        raise ValueError("device IDs must be unique")
    for d in devices.values():
        if not d["failure_domain"] or type(d["available_mib"]) is not int or d["available_mib"] <= 0:
            raise ValueError("device capacity and failure domain required")
    target = plan["min_surviving_replicas"]
    if type(target) is not int or target < 0 or not plan["replicas"]:
        raise ValueError("nonnegative replica target and at least one replica required")
    used = set()
    replicas = []
    for replica in plan["replicas"]:
        if not replica["ranks"] or replica["id"] in {r["id"] for r in replicas}:
            raise ValueError("nonempty, unique replicas required")
        ranks = []
        domains = set()
        for rank in replica["ranks"]:
            device = rank["device"]
            if device not in devices or device in used:
                raise ValueError("each rank requires a distinct known device")
            used.add(device)
            d = devices[device]
            parts = {k:rank[k] for k in ("weights_mib","kv_mib","activations_mib","runtime_mib")}
            if any(type(v) is not int or v < 0 for v in parts.values()):
                raise ValueError("memory components must be nonnegative integer MiB")
            total = sum(parts.values())
            domains.add(d["failure_domain"])
            ranks.append({"device":device,**parts,"total_mib":total,"available_mib":d["available_mib"],"headroom_mib":d["available_mib"]-total})
        replicas.append({"id":replica["id"],"ranks":ranks,"failure_domains":sorted(domains),
                         "within_budget":all(r["headroom_mib"] >= 0 for r in ranks),
                         "aggregate_headroom_mib":sum(r["headroom_mib"] for r in ranks),
                         "min_rank_headroom_mib":min(r["headroom_mib"] for r in ranks)})
    scenarios = []
    for domain in sorted({devices[d]["failure_domain"] for d in used}):
        remaining = [r["id"] for r in replicas if r["within_budget"] and domain not in r["failure_domains"]]
        scenarios.append({"lost_domain":domain,"remaining_replicas":remaining,"target_met":len(remaining)>=target})
    return {"mode":plan["mode"],"replicas":replicas,"single_domain_failures":scenarios,
            "all_ranks_within_budget":all(r["within_budget"] for r in replicas),
            "all_failure_targets_met":all(s["target_met"] for s in scenarios),
            "approved":False,"note":"User-provided rank placement and capacity scenario only; no inference about engine sharding, actual peak memory, replica throughput or end-to-end HA."}

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan",type=Path)
    args=parser.parse_args()
    print(json.dumps(evaluate(json.loads(args.plan.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2))
