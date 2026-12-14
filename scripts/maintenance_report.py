"""Read-only evidence backlog report. No network, no writes to registry, no date renewal."""
import argparse,json
from collections import Counter
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def report(sources,models,today):
    overdue=[x["id"] for x in sources if (today-date.fromisoformat(x["checked_on"])).days>90]
    pending=[x["id"] for x in sources if x["license"]["status"]=="pending"]
    versions=[x["id"] for x in models if x["config_verification"]!="frozen-config-recorded"]
    return {"as_of":today.isoformat(),"sources":len(sources),"by_domain":dict(Counter(x["domain"] for x in sources)),"pending_license_ids":pending,"overdue_90d_ids":overdue,"model_config_review_ids":versions,"note":"Local metadata triage only; no external content verification."}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--as-of",type=date.fromisoformat,default=date.today());args=ap.parse_args()
    s=json.loads((ROOT/"sources/registry.json").read_text(encoding="utf-8"))
    m=json.loads((ROOT/"data/catalog-index.json").read_text(encoding="utf-8"))["models"]
    print(json.dumps(report(s,m,args.as_of),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
