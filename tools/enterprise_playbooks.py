"""Offline evidence readiness check for enterprise implementation playbooks."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path):return json.loads(path.read_text(encoding="utf-8"))
def validate_catalog(data,root=ROOT):
    if data.get("version")!=1:raise ValueError("version")
    cases=data["cases"]
    if {c["id"] for c in cases}!={f"SOL-{i:04}" for i in range(1,7)} or len(cases)!=6:raise ValueError("case coverage")
    for c in cases:
        if not re.fullmatch(r"[a-z0-9-]+",c["slug"]) or not (root/"docs/solutions"/(c["id"].lower()+"-"+c["slug"]+".md")).is_file():raise ValueError("solution document missing")
        if not all(isinstance(c[k],str) and c[k].strip() for k in ("title","preflight","execute","rollback")):raise ValueError("missing runbook")
        if len(set(c["bom_categories"]))<4 or any(not isinstance(x,str) or not x.strip() for x in c["bom_categories"]):raise ValueError("BOM scope")
        gates=c["gates"]
        if len(gates)!=5 or {g["id"] for g in gates}!={f"G{i}" for i in range(1,6)} or any(g["hard_gate"] is not True or g["evidence_required"] is not True or not g["title"].strip() for g in gates):raise ValueError("gate schema")
    return cases
def assess(case,submission):
    if submission.get("case_id")!=case["id"] or submission.get("mode") not in ("synthetic","candidate"):raise ValueError("submission scope")
    expected={g["id"] for g in case["gates"]}
    rows=submission["gates"]
    if set(rows)!=expected:raise ValueError("missing or unknown gates")
    failed=[];pending=[]
    for key,row in rows.items():
        if set(row)!={"status","evidence"} or row["status"] not in ("pass","fail","unknown"):raise ValueError("invalid gate")
        if not isinstance(row["evidence"],list) or any(not isinstance(e,str) or not e.strip() for e in row["evidence"]):raise ValueError("evidence schema")
        if row["status"]=="fail":failed.append(key)
        elif row["status"]=="unknown" or not row["evidence"]:pending.append(key)
    state="rejected" if failed else "pending" if pending else "candidate-review"
    return {"case_id":case["id"],"mode":submission["mode"],"state":state,"failed":sorted(failed),"pending":sorted(pending),"approved":False,"production_authorized":False,"note":"Checks evidence references only, not their truth or authorization; synthetic and actual evidence remain separate."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("case_id");p.add_argument("--submission",type=Path);a=p.parse_args()
    try:
        cases=validate_catalog(load(ROOT/"data/enterprise-playbooks.json"))
        case=next((c for c in cases if c["id"]==a.case_id),None)
        if case is None:raise ValueError("unknown case")
        out=case if not a.submission else assess(case,load(a.submission))
        print(json.dumps(out,ensure_ascii=False,indent=2))
        return 0 if not a.submission or out["state"]=="candidate-review" else 2
    except (ValueError,KeyError,TypeError,OSError) as e:p.exit(2,"ERROR: "+str(e)+"\n")
if __name__=="__main__":raise SystemExit(main())
