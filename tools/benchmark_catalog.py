"""Validate externally reported results; do not infer local measurements."""
import json,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA=re.compile(r"[0-9a-f]{40}\Z")
KEYS=("suite","version","division","benchmark","scenario","unit","evidence_type")
def validate(records,sources):
    ids=set();identities=set()
    for r in records:
        if r["id"] in ids:raise ValueError("duplicate result id")
        ids.add(r["id"])
        k=(r["submitter"],r["system"],r["source_revision"],*(r[key] for key in KEYS))
        if k in identities:raise ValueError("duplicate system/scenario")
        identities.add(k)
        if r["evidence_type"]!="external-publisher-reported" or r["local_execution"] is not False:raise ValueError("not external result")
        if r["source_id"] not in sources or sources[r["source_id"]]!=r["source_url"]:raise ValueError("source mismatch")
        if not all(SHA.fullmatch(r[k]) for k in ("source_revision","source_blob_sha")) or "/blob/"+r["source_revision"]+"/" not in r["source_url"]:raise ValueError("source not pinned")
        if r["scenario"] not in ("Server","Offline","Interactive") or r["unit"]!="tokens/s":raise ValueError("unsupported metric")
        if type(r["accelerator_count"]) is not int or r["accelerator_count"]<1 or type(r["value"]) not in (int,float) or not math.isfinite(r["value"]) or r["value"]<=0:raise ValueError("bad metric")
        if r["power_w"] is not None:raise ValueError("power not independently sourced")
    return len(ids)
def comparable(a,b):
    return all(a[k]==b[k] for k in KEYS)
def compare(a,b):
    if not comparable(a,b):raise ValueError("different protocol/scenario/unit")
    return {"system_throughput_ratio":a["value"]/b["value"],"same_accelerator_count":a["accelerator_count"]==b["accelerator_count"],"note":"Reported system throughput only; not per-card performance or controlled hardware causality."}
if __name__=="__main__":
    records=json.loads((ROOT/"data/benchmarks/public-results.json").read_text())["records"]
    sources={x["id"]:x["url"] for x in json.loads((ROOT/"sources/registry.json").read_text())}
    print("PASS: pinned external benchmark records",validate(records,sources))
