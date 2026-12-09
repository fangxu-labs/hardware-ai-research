"""Synthetic FIFO service simulator; no device, network or model execution."""
import argparse
import heapq
import json
import math

def simulate(requests,workers=1):
    if type(workers) is not int or workers<1 or workers>1000:
        raise ValueError("workers must be in 1..1000")
    ids=set()
    for r in requests:
        if not isinstance(r["id"],str) or not r["id"] or r["id"] in ids:
            raise ValueError("duplicate or invalid request identity")
        ids.add(r["id"])
        for k in ("arrival_s","service_s"):
            v=r[k]
            if type(v) not in (int,float) or not math.isfinite(v) or v<0 or (k=="service_s" and v==0):
                raise ValueError("invalid synthetic time")
    heap=[(0.0,i) for i in range(workers)];heapq.heapify(heap)
    rows=[]
    for r in sorted(requests,key=lambda x:x["arrival_s"]):
        available,worker=heapq.heappop(heap)
        start=max(available,r["arrival_s"]);end=start+r["service_s"]
        if not math.isfinite(end):raise ValueError("time outside numeric range")
        heapq.heappush(heap,(end,worker))
        rows.append({"id":r["id"],"worker":worker,"arrival_s":r["arrival_s"],"start_s":start,"end_s":end,"queue_s":start-r["arrival_s"],"latency_s":end-r["arrival_s"]})
    def percentile(values,p):
        return sorted(values)[math.ceil(p*len(values))-1] if values else None
    return {"evidence_type":"synthetic-discrete-event-simulation","hardware_executed":False,"workers":workers,"requests":rows,
            "queue_p95_s":percentile([r["queue_s"] for r in rows],.95),
            "latency_p95_s":percentile([r["latency_s"] for r in rows],.95),
            "note":"Independent FIFO workers with fixed input service times; not an LLM engine, continuous batching, GPU sharing or measured performance."}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("fixture");p.add_argument("--workers",type=int,default=1);a=p.parse_args()
    with open(a.fixture,encoding="utf-8") as f:fixture=json.load(f)
    if fixture.get("evidence_type")!="synthetic-input":p.error("fixture must explicitly declare synthetic-input")
    print(json.dumps(simulate(fixture["requests"],a.workers),indent=2,ensure_ascii=False))
if __name__=="__main__":main()
