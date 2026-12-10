"""Offline extended infrastructure and modality catalog. No network or execution."""
import argparse
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(p):
    return json.loads((ROOT/p).read_text(encoding="utf-8"))
def positive(x):
    return type(x) in (int,float) and math.isfinite(x) and x>0
def integer(x):
    return type(x) is int and x>0
def validate(hardware, models, sources):
    source_ids={x["id"] for x in sources}
    ids=set()
    for item in hardware+models:
        if item["id"] in ids or item["source_id"] not in source_ids or item["status"]!="candidate":
            raise ValueError("duplicate, missing source or unsupported status")
        ids.add(item["id"])
    for row in hardware:
        if not re.fullmatch(r"INF-[0-9]{4}",row["id"]) or row["evidence"]!="publisher-reported":
            raise ValueError("hardware identity/evidence")
        k,s=row["kind"],row["specs"]
        if k=="switch":
            if not s["ports"] or any(not integer(p["count"]) or not positive(p["rate_gbps"]) or not p["connector"] for p in s["ports"]):
                raise ValueError("switch ports")
        elif k=="adapter":
            if not integer(s["port_count"]) or not positive(s["port_rate_gbps"]):
                raise ValueError("adapter ports")
        elif k=="server":
            if not integer(s["socket_count"]) or not integer(s["dimm_slots"]):
                raise ValueError("server configuration")
        elif k=="storage":
            if not all(integer(s[k]) for k in ("rack_u","controllers","drive_slots")) or not positive(s["max_raw_pb"]) or not s["min_ontap"]:
                raise ValueError("storage HA specification")
        elif k=="optics":
            if not positive(s["rate_gbps"]) or not isinstance(s["sku"],str) or not s["sku"] or not s["reference_role"] or (s["reach_m"] is not None and not positive(s["reach_m"])):
                raise ValueError("optical component specification")
        elif k=="ssd":
            if not s["interface"] or any(v is not None and not positive(v) for v in (s["capacity_tb"],s["sequential_read_gb_s"],s["sequential_write_gb_s"])):
                raise ValueError("SSD specification")
        else:
            raise ValueError("unknown hardware type")
    for row in models:
        if not re.fullmatch(r"MOD-[0-9]{4}",row["id"]) or row["reuse"]!="link-only" or row["commercial_clearance"]!="not-assessed":
            raise ValueError("model identity or clearance")
        if row["config_status"]!="unfrozen-model-card" or row["revision"] is not None:
            raise ValueError("unsupported revision assertion")
        if not all(isinstance(row[k],str) and row[k].strip() for k in ("task","input","output","evaluation","license_label_observation")):
            raise ValueError("missing modality fields")
    return {"hardware":len(hardware),"models":len(models)}

def catalogs():
    h=load("data/hardware/infrastructure.json")["records"]
    m=load("data/models/modalities.json")["records"]
    validate(h,m,load("sources/registry.json"))
    return h,m

def search(rows,query="",kind=None):
    q=query.casefold().strip()
    return [r for r in rows if (not kind or r.get("kind",r.get("task"))==kind)
            and q in json.dumps(r,ensure_ascii=False).casefold()]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog",choices=("hardware","models"))
    p.add_argument("--kind")
    p.add_argument("--query",default="")
    a=p.parse_args()
    h,m=catalogs()
    print(json.dumps(search(h if a.catalog=="hardware" else m,a.query,a.kind),ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
