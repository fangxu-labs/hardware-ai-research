"""Compare external public system reports with existing protocol guard; export rows as CSV."""
import argparse
import csv
import json
import sys
from benchmark_catalog import ROOT, validate, compare

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark")
    parser.add_argument("--scenario",choices=("Server","Interactive","Offline"))
    parser.add_argument("--compare",nargs=2,metavar=("A","B"))
    args=parser.parse_args()
    rows=json.loads((ROOT/"data/benchmarks/public-results.json").read_text(encoding="utf-8"))["records"]
    sources={s["id"]:s["url"] for s in json.loads((ROOT/"sources/registry.json").read_text(encoding="utf-8"))}
    validate(rows,sources)
    if args.compare:
        by_id={r["id"]:r for r in rows}
        a,b=(by_id[i] for i in args.compare)
        print(json.dumps({"a":a,"b":b,**compare(a,b)},ensure_ascii=False,indent=2))
    else:
        selected=[r for r in rows if (not args.benchmark or r["benchmark"]==args.benchmark) and (not args.scenario or r["scenario"]==args.scenario)]
        writer=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(selected)
