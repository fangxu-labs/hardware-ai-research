"""Validate sidecar evidence against the fixed inventory; do not infer license grants."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path):return json.loads((ROOT/path).read_text(encoding="utf-8"))
def validate(sources,models,queue,observations):
    s={x["id"] for x in sources};m={x["id"] for x in models}
    q=[x["source_id"] for x in queue];o=[x["model_id"] for x in observations]
    if len(set(q))!=len(q) or not set(q)<=s:raise ValueError("duplicate or unknown source")
    if len(set(o))!=len(o) or not set(o)<=m:raise ValueError("duplicate or unknown model")
    if any(x["project_reuse"]!="link-only" or x["review_status"]!="triage-only" for x in queue):raise ValueError("source triage cannot grant reuse")
    if any(x["project_reuse"]!="link-only" or x["commercial_clearance"]!="not-assessed" or not x["evidence_url"].startswith("https://") or not (x["evidence_revision"].startswith("rolling;") or (x["evidence_revision"]==x["catalog_revision"] and len(x["evidence_revision"])==40 and all(c in "0123456789abcdef" for c in x["evidence_revision"]) and "/blob/"+x["evidence_revision"]+"/" in x["evidence_url"])) for x in observations):raise ValueError("model observation cannot grant clearance")
    revisions={x["id"]:x.get("revision") for x in models}
    if any(not x["evidence_revision"].startswith("rolling;") and revisions[x["model_id"]]!=x["evidence_revision"] for x in observations):raise ValueError("pinned license does not match canonical model revision")
    return {"source_triaged":len(q),"model_observed":len(o),"new_sources_pending_triage":len(s-set(q)),"new_models_pending_observation":len(m-set(o))}
if __name__=="__main__":
    print(json.dumps(validate(load("sources/registry.json"),load("data/catalog-index.json")["models"],load("data/evidence/source-review-queue.json")["records"],load("data/evidence/model-license-observations.json")["records"]),ensure_ascii=False))
