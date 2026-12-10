"""Bounded anonymous paper/model metadata discovery. Read only; no automatic registry admission."""
import argparse
import json
import re
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler
from xml.etree import ElementTree

ROOT=Path(__file__).resolve().parents[1]
LIMIT=8
MAX_BYTES=2*1024*1024
ATOM="{http://www.w3.org/2005/Atom}"
ARXIV_ID=re.compile(r"https?://arxiv\.org/abs/((?:\d{4}\.\d{4,5}|[a-zA-Z.-]+/\d{7})(?:v\d+)?)$")
HF_ID=re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,95}/[A-Za-z0-9][A-Za-z0-9._-]{0,95}$")
SHA=re.compile(r"[a-f0-9]{40}$")
TOPICS={"network":("cat:cs.NI","K05"),"architecture":("cat:cs.AR","K03"),"models":("cat:cs.LG OR cat:cs.CL","K09")}
ORGS=("Qwen","deepseek-ai","mistralai","google","microsoft")

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        return None

def endpoint(channel,topic,org):
    if channel=="arxiv":
        query,domain=TOPICS[topic]
        return "https://export.arxiv.org/api/query?"+urlencode({"search_query":query,"start":0,"max_results":LIMIT,"sortBy":"lastUpdatedDate","sortOrder":"descending"})
    if channel=="hf" and org in ORGS:
        return "https://huggingface.co/api/models?"+urlencode({"author":org,"sort":"lastModified","direction":-1,"limit":LIMIT,"full":"true"})
    raise ValueError("unsupported channel or organization")

def fetch(url):
    req=Request(url,headers={"User-Agent":"Fangxu-HAR-readonly-discovery/1.0","Accept":"application/atom+xml, application/json"})
    with build_opener(NoRedirect()).open(req,timeout=20) as response:
        body=response.read(MAX_BYTES+1)
    if len(body)>MAX_BYTES:raise ValueError("response exceeds limit")
    return body

def parse_arxiv(body,topic):
    if b"<!DOCTYPE" in body.upper() or b"<!ENTITY" in body.upper():
        raise ValueError("unexpected XML declarations")
    root=ElementTree.fromstring(body)
    if root.tag!=ATOM+"feed":raise ValueError("unexpected Atom feed")
    records=[]
    for entry in root.findall(ATOM+"entry")[:LIMIT]:
        m=ARXIV_ID.fullmatch((entry.findtext(ATOM+"id") or "").strip())
        title=" ".join((entry.findtext(ATOM+"title") or "").split())
        if not m or not title:continue
        records.append({"channel":"arxiv","url":"https://arxiv.org/abs/"+m.group(1),"title":title[:500],
                        "updated":entry.findtext(ATOM+"updated"),"suggested_domain":TOPICS[topic][1]})
    return records

def parse_hf(body,org):
    rows=json.loads(body)
    if not isinstance(rows,list):raise ValueError("unexpected model response")
    records=[]
    for row in rows[:LIMIT]:
        if not isinstance(row,dict) or row.get("private") is True or row.get("disabled") is True:continue
        identity=row.get("id") or row.get("modelId")
        if not isinstance(identity,str) or not HF_ID.fullmatch(identity) or identity.split("/")[0].casefold()!=org.casefold():continue
        revision=row.get("sha")
        revision=revision if isinstance(revision,str) and SHA.fullmatch(revision) else None
        url="https://huggingface.co/"+identity
        records.append({"channel":"huggingface","url":url+("/tree/"+revision if revision else ""),
                        "title":identity,"revision":revision,"updated":row.get("lastModified"),
                        "access":"gated-metadata-only" if row.get("gated") else "metadata-only",
                        "suggested_domain":"K09"})
    return records

def discover(channel,topic,org,known,fetcher=fetch):
    # Exactly one HTTP request per invocation; no retries, pagination, or alternate endpoints.
    body=fetcher(endpoint(channel,topic,org))
    if len(body)>MAX_BYTES:raise ValueError("response exceeds limit")
    rows=parse_arxiv(body,topic) if channel=="arxiv" else parse_hf(body,org)
    seen=set(known);out=[]
    for row in rows:
        if row["url"] in seen:continue
        seen.add(row["url"])
        out.append({**row,"review_status":"unreviewed","reuse":"link-only"})
    return {"status":"candidate-only","channel":channel,"candidates":out,"errors":[]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--live",action="store_true")
    p.add_argument("--channel",choices=("arxiv","hf"),required=True);p.add_argument("--topic",choices=TOPICS,default="network");p.add_argument("--org",choices=ORGS,default="Qwen");a=p.parse_args()
    if not a.live:p.error("explicit --live required; run one arXiv request at a time, at least 3 seconds apart across all clients")
    known={x["url"] for x in json.loads((ROOT/"sources/registry.json").read_text(encoding="utf-8"))}
    try:r=discover(a.channel,a.topic,a.org,known)
    except (HTTPError,URLError,TimeoutError,OSError,ValueError,ElementTree.ParseError) as e:
        r={"status":"candidate-only","channel":a.channel,"candidates":[],"errors":[{"type":type(e).__name__,"http_status":getattr(e,"code",None)}]}
    print(json.dumps(r,ensure_ascii=False,indent=2))
    return 1 if r["errors"] else 0
if __name__=="__main__":raise SystemExit(main())
