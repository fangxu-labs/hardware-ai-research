"""Export verified candidate knowledge as UTF-8 JSONL, and expand curated terminology."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path
import knowledge_exchange as ex

GLOSSARY=Path(__file__).resolve().parents[1]/"exchange/terminology.json"
ORIGIN="https://github.com/fangxu-labs/hardware-ai-research/blob/"
MAX_RECORD_CHARS=12000

def records(archive):
    meta,files=ex.read_pack(archive)
    commit=meta["commit"]
    def row(identifier,kind,path,body,**kwargs):
        return {"schema_version":1,"id":identifier,"kind":kind,"status":ex.STATUS,
                "commit":commit,"path":path,"file_sha256":ex.sha(files[path]),
                "citation_url":ORIGIN+commit+"/"+path,"text":body,
                "source_policy":"retain-original-source-terms; link-only for third-party sources",**kwargs}
    sources=json.loads(files["sources/registry.json"])
    source_ids={x["id"] for x in sources}
    index=json.loads(files["data/catalog-index.json"])
    for path,data in sorted(files.items()):
        if not path.endswith(".md"):continue
        for start,end,heading,body in ex.chunks(data.decode("utf-8")):
            for offset in range(0,len(body),MAX_RECORD_CHARS):
                excerpt=body[offset:offset+MAX_RECORD_CHARS]
                r=row(f"{path}:{start}:{end}:{offset}","passage",path,excerpt,
                      heading=heading,line_start=start,line_end=end,section_char_offset=offset,
                      source_ids=sorted(set(re.findall(r"\bSRC-\d+\b",excerpt)) & source_ids))
                r["citation_url"]+=f"#L{start}-L{end}"
                yield r
    for category in ("hardware","models"):
        for item in index[category]:
            refs=item["source_ids"]
            if not set(refs)<=source_ids:raise ValueError("unknown source reference")
            observations=[]
            for o in item["observations"]:
                path=ex.validate_path(o["file"])
                raw=next((x for x in json.loads(files[path]) if x["id"]==o["id"]),None)
                if raw is None:raise ValueError("missing observation")
                observations.append({"path":path,"file_sha256":ex.sha(files[path]),"record":raw})
            body=json.dumps({"identity":item,"observations":observations},ensure_ascii=False,sort_keys=True)
            yield row(item["id"],category,"data/catalog-index.json",body,source_ids=refs)
    for kind,path,item in ex.extended_records(files,source_ids):
        yield row(item["id"],kind,path,json.dumps(item,ensure_ascii=False,sort_keys=True),source_ids=ex.extended_source_ids(item))
    for item in sources:
        yield row(item["id"],"source","sources/registry.json",json.dumps(item,ensure_ascii=False,sort_keys=True),source_ids=[item["id"]])

def export_jsonl(archive,output):
    digest=hashlib.sha256(); counts={}; ids=set()
    # Validate inventory and references before opening destination; no partial file on bad input.
    rows=list(records(archive))
    if any(r["id"] in ids or ids.add(r["id"]) for r in rows):
        raise ValueError("duplicate record ID")
    with Path(output).open("xb") as f:
        for r in rows:
            b=(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode("utf-8")
            f.write(b);digest.update(b)
            counts[r["kind"]]=counts.get(r["kind"],0)+1
    return {"records":len(rows),"by_kind":counts,"sha256":digest.hexdigest(),"status":ex.STATUS,
            "note":"Candidate retrieval corpus; no embeddings, upload, or third-party ingestion performed."}

def expand(text,glossary_path=GLOSSARY):
    if not text.strip() or len(text)>ex.MAX_QUERY:raise ValueError("invalid search term")
    terms=json.loads(Path(glossary_path).read_text(encoding="utf-8"))["terms"]
    key=text.strip().casefold()
    match=next((r for r in terms if key in {s.casefold() for s in [r["en"],r["zh"],*r["aliases"]]}),None)
    return {"original":text,"matches":[] if match is None else list(dict.fromkeys([match["en"],match["zh"],*match["aliases"]])),
            "status":"terminology-only; not translated factual content"}

def search(archive,text,limit=5,max_chars=12000):
    if not 1<=limit<=30 or not 1<=max_chars<=ex.MAX_CHARS:raise ValueError("invalid retrieval limits")
    e=expand(text)
    terms=e["matches"] or [text]
    hits={}
    for term in terms:
        r=ex.query_pack(archive,term,limit,max_chars)
        for p in r["passages"]:
            key=(p["path"],p["line_start"],p["line_end"])
            if key not in hits or p["score"]>hits[key]["score"]:hits[key]=p
    selected=[]; remaining=max_chars
    for p in sorted(hits.values(),key=lambda x:(-x["score"],x["path"],x["line_start"])):
        if len(selected)>=limit:break
        if len(p["excerpt"])<=remaining:
            selected.append(p);remaining-=len(p["excerpt"])
    return {"commit":r["commit"],"status":ex.STATUS,"query":text,"expanded_terms":terms,
            "matches":len(selected),"passages":selected,"note":"Curated alias matching only; excerpts remain in their original language."}

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("jsonl");a.add_argument("archive");a.add_argument("--output",required=True)
    a=s.add_parser("terms");a.add_argument("--text",required=True)
    a=s.add_parser("search");a.add_argument("archive");a.add_argument("--text",required=True);a.add_argument("--limit",type=int,default=5);a.add_argument("--max-chars",type=int,default=12000)
    args=p.parse_args()
    try:
        if args.cmd=="jsonl":r=export_jsonl(args.archive,args.output)
        elif args.cmd=="terms":r=expand(args.text)
        else:r=search(args.archive,args.text,args.limit,args.max_chars)
    except (ValueError,KeyError,TypeError,OSError,zipfile.BadZipFile) as e:
        p.exit(2,"ERROR: "+str(e)+"\n")
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
