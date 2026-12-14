"""Offline correction-ticket drill and queue, never writes issues or publishes."""
import argparse,json,re
from datetime import date
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TARGETS={"P0":(7,30),"P1":(14,60),"P2":(30,90)}
TRANSITIONS={"submitted":{"triage","quarantine"},"triage":{"review","quarantine"},
             "review":{"candidate-fixed","rejected","disputed","quarantine"},
             "disputed":{"review","archived-dispute","quarantine"},
             "candidate-fixed":{"archived-candidate","quarantine"},
             "rejected":{"archived-rejection","review","quarantine"},
             "quarantine":set(),"archived-dispute":set(),"archived-candidate":set(),"archived-rejection":set()}
def day(v):
    if not isinstance(v,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",v):raise ValueError("invalid date")
    return date.fromisoformat(v)
def text(v):return isinstance(v,str) and bool(v.strip())
def refs(v):return isinstance(v,list) and bool(v) and all(text(x) for x in v)
def review(ticket,as_of):
    if ticket.get("mode")!="synthetic" or not re.fullmatch(r"DEMO-\d{4}",ticket["id"]):raise ValueError("synthetic drill only")
    start=day(ticket["created_on"])
    if as_of<start or ticket["severity"] not in TARGETS:raise ValueError("invalid date or severity")
    if not text(ticket["reporter"]) or not refs(ticket["original_refs"]):raise ValueError("original evidence required")
    if type(ticket["restricted"]) is not bool:raise ValueError("restricted flag required")
    if ticket["restricted"] and ticket["events"] and ticket["events"][0]["state"]!="quarantine":raise ValueError("restricted evidence must be quarantined first")
    state="submitted";last=start;confirmed=None;completed=None;reviewer=None;fix_ref=None
    for e in ticket["events"]:
        when=day(e["on"]);target=e["state"]
        if when<last or when>as_of or target not in TRANSITIONS[state]:raise ValueError("invalid event sequence")
        if not text(e["actor"]) or not refs(e["refs"]):raise ValueError("event evidence required")
        if target=="triage":confirmed=when
        if target=="review":
            if e["actor"]==ticket["reporter"]:raise ValueError("reporter cannot independently review")
            reviewer=e["actor"]
        if target in ("candidate-fixed","rejected","disputed"):
            if reviewer is None or e["actor"]!=reviewer:raise ValueError("review decision requires assigned reviewer")
            completed=when
            if target=="candidate-fixed":
                if not re.fullmatch(r"synthetic:[a-f0-9]{40}",e.get("fix_ref","")):raise ValueError("candidate fix reference required")
                fix_ref=e["fix_ref"]
        if target=="archived-candidate" and not fix_ref:raise ValueError("fix evidence not found")
        if target=="review":completed=None
        state=target;last=when
    confirm_target,handle_target=TARGETS[ticket["severity"]]
    confirmation_days=((confirmed or as_of)-start).days
    handling_days=((completed or as_of)-start).days
    return {"id":ticket["id"],"state":state,"severity":ticket["severity"],
            "confirmation_overdue":confirmation_days>confirm_target,
            "handling_overdue":handling_days>handle_target,
            "needs_escalation":ticket["severity"]=="P0" and handling_days>handle_target and completed is None,
            "original_refs_retained":True,"restricted_hold":ticket["restricted"] or state=="quarantine",
            "fix_ref":fix_ref,"reviewer":reviewer,"approved":False,
            "publication_authorized":False,"mode":"synthetic"}
def report(data,as_of):
    if data.get("version")!=1 or data.get("mode")!="synthetic":raise ValueError("synthetic version only")
    tickets=data["tickets"]
    if len({t["id"] for t in tickets})!=len(tickets):raise ValueError("duplicate tickets")
    return {"as_of":as_of.isoformat(),"mode":"synthetic","results":[review(t,as_of) for t in tickets],
            "note":"Correction-policy targets, not service commitments. Evidence reference structure only, not factual or independent-review proof. No GitHub issue, production, or publication action."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--as-of",required=True);p.add_argument("--fixture",type=Path,default=ROOT/"data/examples/community-correction-drill.json");a=p.parse_args()
    try:print(json.dumps(report(json.loads(a.fixture.read_text(encoding="utf-8")),day(a.as_of)),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:p.exit(2,"ERROR: "+str(e)+"\n")
if __name__=="__main__":main()
