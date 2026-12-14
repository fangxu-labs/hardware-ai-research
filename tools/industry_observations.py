"""Read-only public pricing and lifecycle observations; no procurement clearance."""
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
import argparse,json,re

ROOT=Path(__file__).resolve().parents[1]
def load(path):return json.loads((ROOT/path).read_text(encoding="utf-8"))
def day(s):
    if not isinstance(s,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",s):raise ValueError("bad date")
    return date.fromisoformat(s)
def validate(data,sources):
    if data.get("version")!=1:raise ValueError("unsupported schema")
    ids={s["id"] for s in sources};seen=set()
    for group,prefix in (("prices","PRICE"),("lifecycle","LIFE")):
        for x in data[group]:
            if not re.fullmatch(prefix+r"-\d{4}",x["id"]) or x["id"] in seen or x["source_id"] not in ids:raise ValueError("identity or source")
            seen.add(x["id"]);day(x["observed_on"])
            if not isinstance(x["notes"],str) or not x["notes"].strip():raise ValueError("scope missing")
            if group=="prices":
                if x["currency"]!="USD" or x["unit"] not in ("gpu-hour","chip-hour","instance-hour","million-input-token","million-output-token") or x["tax_basis"] not in ("unknown","tax-exclusive","tax-inclusive"):raise ValueError("price unit")
                if not isinstance(x["rate"],str) or not re.fullmatch(r"\d+(?:\.\d+)?",x["rate"]):raise ValueError("rate decimal string required")
                if not Decimal(x["rate"]).is_finite() or Decimal(x["rate"])<=0:raise ValueError("invalid rate")
                if type(x["review_after_days"]) is not int or not 1<=x["review_after_days"]<=30 or x["status"]!="publisher-observation":raise ValueError("invalid review period or status")
                if not all(isinstance(x[k],str) and x[k].strip() for k in ("provider","sku","region")):raise ValueError("missing price context")
                if x["offer_valid_through"] is not None and day(x["offer_valid_through"])<day(x["observed_on"]):raise ValueError("expired offer at observation")
            else:
                if x["state"] not in ("planned-end-month","unsupported-in-specified-branch","ended","withdrawn"):raise ValueError("lifecycle state")
                if x["state"] in ("unsupported-in-specified-branch","withdrawn"):
                    if x["end_month"] is not None:raise ValueError("scoped restriction cannot infer support end date")
                elif not isinstance(x["end_month"],str) or not re.fullmatch(r"\d{4}-(?:0[1-9]|1[0-2])",x["end_month"]):raise ValueError("end month missing")
                if not all(isinstance(x[k],str) and x[k].strip() for k in ("subject","scope","branch","track")):raise ValueError("missing lifecycle context")
    return len(seen)
def price_state(x,as_of):
    age=(as_of-day(x["observed_on"])).days
    if age<0:raise ValueError("future observation")
    if x["offer_valid_through"] is not None and as_of>day(x["offer_valid_through"]):return "offer-expired"
    return "refresh-required" if age>=x["review_after_days"] else "recent-observation-not-quote"
def lifecycle_state(x,as_of):
    if as_of<day(x["observed_on"]):raise ValueError("future observation")
    if x["state"]=="unsupported-in-specified-branch":return "branch-restricted"
    if x["state"]=="ended":return "publisher-reported-ended"
    if x["state"]=="withdrawn":return "withdrawn-from-sale-support-separate"
    month=as_of.strftime("%Y-%m")
    return "planned-end-month-passed-recheck" if month>x["end_month"] else "planned-end-month-current-recheck" if month==x["end_month"] else "planned-end-month-future-recheck"
def report(data,sources,as_of):
    validate(data,sources)
    urls={s["id"]:s["url"] for s in sources}
    return {"as_of":as_of.isoformat(),"approved":False,
            "prices":[{**x,"source_url":urls[x["source_id"]],"review_state":price_state(x,as_of)} for x in data["prices"]],
            "lifecycle":[{**x,"source_url":urls[x["source_id"]],"review_state":lifecycle_state(x,as_of)} for x in data["lifecycle"]],
            "note":"Freshness is internal review policy, not offer validity. No implied hardware EOL, commercial clearance or cross-unit price ranking."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--as-of",required=True);a=p.parse_args()
    try:print(json.dumps(report(load("data/industry-observations.json"),load("sources/registry.json"),day(a.as_of)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,InvalidOperation,OSError) as e:p.exit(2,"ERROR: "+str(e)+"\n")
if __name__=="__main__":main()
