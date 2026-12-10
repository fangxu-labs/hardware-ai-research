"""Read-only construction gate inventory and work queue; no inferred completion percentage."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parents[1]
DOMAINS=("G01","P01","K01","A01","R01","T01","I01","C01")
STATES=("implemented","partial","external-blocked")
VERIFICATIONS=("ci-pass","documented-review","pending","external")
def load(path=ROOT/"data/construction-gates.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def text(x):
    return isinstance(x,str) and bool(x.strip())
def check(data,root=ROOT):
    if data["version"]!=1 or not re.fullmatch(r"[a-f0-9]{40}",data["baseline"]):
        raise ValueError("unsupported version or baseline")
    seen=set()
    counts=Counter()
    for g in data["gates"]:
        domain=g["domain"]
        if domain not in DOMAINS or not re.fullmatch(domain+r"-[0-9]{2}",g["id"]) or g["id"] in seen:
            raise ValueError("invalid or duplicate gate")
        seen.add(g["id"])
        counts[domain]+=1
        if g["construction"] not in STATES or g["verification"] not in VERIFICATIONS or g["approval"] not in ("baseline-approved","deferred"):
            raise ValueError("invalid status")
        if g["approval"]=="baseline-approved" and g["id"]!="G01-01":
            raise ValueError("approval cannot be inferred")
        if not all(text(g[k]) for k in ("title","criterion","next")):
            raise ValueError("missing criterion or next work")
        if g["construction"]=="external-blocked" and (not text(g["dependency"]) or g["verification"]!="external"):
            raise ValueError("blocked gate needs external dependency")
        if g["verification"] in ("ci-pass","documented-review") and not text(g["verification_ref"]):
            raise ValueError("verification reference missing")
        if g["construction"]!="implemented" and g["verification"]=="ci-pass":
            raise ValueError("partial gate cannot claim whole-gate CI verification")
        if not isinstance(g["evidence"],list) or not g["evidence"]:
            raise ValueError("no evidence path")
        for name in g["evidence"]:
            if not text(name) or "\\" in name:
                raise ValueError("invalid evidence path")
            p=PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts:
                raise ValueError("unsafe evidence path")
            f=root.joinpath(*p.parts)
            if not f.is_file() or not f.resolve().is_relative_to(root.resolve()):
                raise ValueError("missing or outside evidence: "+name)
    if set(counts)!=set(DOMAINS) or any(counts[d]<5 for d in DOMAINS):
        raise ValueError("incomplete domain matrix")
    return len(seen)
def report(data):
    check(data)
    rows=data["gates"]
    groups={}
    for d in DOMAINS:
        subset=[g for g in rows if g["domain"]==d]
        groups[d]={"gates":len(subset),"construction":dict(Counter(g["construction"] for g in subset)),
                   "verification":dict(Counter(g["verification"] for g in subset))}
    return {"baseline":data["baseline"],"gates":len(rows),"by_domain":groups,
            "construction":dict(Counter(g["construction"] for g in rows)),
            "next_implementation":[{k:g[k] for k in ("id","title","next","dependency")} for g in rows if g["construction"]=="partial"],
            "external_dependencies":[{k:g[k] for k in ("id","title","next","dependency")} for g in rows if g["construction"]=="external-blocked"],
            "pending_verification":[g["id"] for g in rows if g["verification"] in ("pending","external")],
            "all_independent_build_items_delivered":not any(g["construction"]=="partial" for g in rows),
            "all_construction_complete":all(g["construction"]=="implemented" for g in rows),
            "final_approval_required":True,"publication_authorized":False,
            "note":"Inventory only; gate count is not weighted completion, evidence presence is not factual review, final approval separate."}
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--queue",choices=("implementation","external","all"),default="all")
    args=a.parse_args()
    r=report(load())
    if args.queue=="implementation":r=r["next_implementation"]
    elif args.queue=="external":r=r["external_dependencies"]
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
