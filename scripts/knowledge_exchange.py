"""Offline candidate knowledge pack: fixed git snapshot, allowlist, integrity, bounded retrieval."""
import argparse
import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
POLICY = "exchange/allowlist.json"
MAX_FILE = 4 * 1024 * 1024
MAX_TOTAL = 32 * 1024 * 1024
MAX_ENTRIES = 1000
MAX_QUERY = 300
MAX_CHARS = 30000
ALLOWED = re.compile(r"(?:docs/(?:academy|research|hardware|models|knowledge|industry|solutions)/[a-zA-Z0-9_-]+\.md|data/(?:domains|catalog-index|hardware|models)\.json|data/(?:hardware|models)/catalog\.json|data/hardware/infrastructure\.json|data/models/modalities\.json|sources/registry\.json|LICENSE-(?:CODE|DOCS))\Z")
HEX = re.compile(r"[0-9a-f]{40}\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")
STATUS = "candidate-unreviewed"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")

def git(*args, root=ROOT):
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout

def validate_path(path):
    if not isinstance(path, str) or not ALLOWED.fullmatch(path):
        raise ValueError("path outside exact export boundary: " + repr(path))
    return path

def git_blob(commit, path, root):
    if not HEX.fullmatch(commit):
        raise ValueError("full commit SHA required")
    result = git("ls-tree", commit, "--", path, root=root).decode().strip()
    match = re.fullmatch(r"100(?:644|755) blob ([0-9a-f]{40})\t(.+)", result)
    if not match or match.group(2) != path:
        raise ValueError("not a regular committed file: " + path)
    oid = match.group(1)
    size = int(git("cat-file", "-s", oid, root=root))
    if size > MAX_FILE:
        raise ValueError("file too large: " + path)
    data = git("cat-file", "blob", oid, root=root)
    data.decode("utf-8")
    return data

def snapshot(ref, root=ROOT):
    commit = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}", root=root).decode().strip()
    if not HEX.fullmatch(commit):
        raise ValueError("invalid commit")
    policy = json.loads(git_blob(commit, POLICY, root))
    if policy.get("version") != 1 or policy.get("status") != "candidate-only; not release authorization":
        raise ValueError("unsupported policy or status")
    rows = policy["files"]
    if not rows or len(rows) > MAX_ENTRIES:
        raise ValueError("invalid file count")
    files = {}
    for item in rows:
        path = validate_path(item["path"])
        if path in files:
            raise ValueError("duplicate path")
        files[path] = git_blob(commit, path, root)
    if sum(map(len, files.values())) > MAX_TOTAL:
        raise ValueError("pack too large")
    return commit, files

def manifest_for(commit, files):
    if not HEX.fullmatch(commit):
        raise ValueError("invalid commit")
    return {"format":1,"commit":commit,"status":STATUS,"publication_authorized":False,
            "files":[{"path":validate_path(path),"sha256":sha(data),"bytes":len(data)} for path,data in sorted(files.items())]}

def export_pack(ref, output, root=ROOT):
    commit, files = snapshot(ref, root)
    manifest = manifest_for(commit, files)
    # Exclusive creation prevents accidental overwrite. ZIP uses fixed timestamp and stored bytes.
    with Path(output).open("xb") as out:
        with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_STORED) as z:
            for path,data in [("manifest.json",encoded(manifest)), *sorted(files.items())]:
                info=zipfile.ZipInfo(path, date_time=(1980,1,1,0,0,0))
                info.create_system=3
                info.external_attr=0o100644 << 16
                z.writestr(info,data)
    return {"commit":commit,"files":len(files),"status":STATUS,"archive_sha256":sha(Path(output).read_bytes())}

def read_pack(path):
    with zipfile.ZipFile(path) as z:
        infos=z.infolist()
        names=[x.filename for x in infos]
        if len(infos)>MAX_ENTRIES+1 or len(set(names))!=len(names) or "manifest.json" not in names:
            raise ValueError("invalid archive inventory")
        if any(x.file_size>MAX_FILE or x.is_dir() or x.flag_bits&1 or ((x.external_attr>>16)&0o170000)==0o120000 for x in infos) or sum(x.file_size for x in infos)>MAX_TOTAL+MAX_FILE:
            raise ValueError("invalid archive member")
        for name in names:
            if name!="manifest.json":
                validate_path(name)
        m=json.loads(z.read("manifest.json"))
        if m.get("format")!=1 or m.get("status")!=STATUS or m.get("publication_authorized") is not False or not HEX.fullmatch(m.get("commit","")):
            raise ValueError("invalid manifest or publication status")
        files={}
        for row in m["files"]:
            name=validate_path(row["path"])
            if name in files or name not in names or not HASH.fullmatch(row["sha256"]):
                raise ValueError("invalid manifest member")
            data=z.read(name)
            if len(data)!=row["bytes"] or sha(data)!=row["sha256"]:
                raise ValueError("hash or length mismatch: "+name)
            data.decode("utf-8")
            files[name]=data
        if set(names)!=(set(files)|{"manifest.json"}):
            raise ValueError("undeclared files")
        return m,files

def chunks(text):
    # Keep line anchors; cap each passage so a long table cannot dominate a context window.
    lines=text.splitlines()
    start=0
    heading=""
    for i,line in enumerate(lines):
        if re.match(r"^#{1,6} ",line) and i>start:
            yield from sections(lines,start,i,heading)
            start=i
        if re.match(r"^#{1,6} ",line):
            heading=line.lstrip("# ")
    yield from sections(lines,start,len(lines),heading)

def sections(lines,start,end,heading):
    for a in range(start,end,24):
        b=min(a+24,end)
        body="\n".join(lines[a:b])
        if body.strip():
            yield a+1,b,heading,body

def query_pack(path, text, limit=5, max_chars=12000):
    if not text.strip() or len(text)>MAX_QUERY or not 1<=limit<=30 or not 1<=max_chars<=MAX_CHARS:
        raise ValueError("invalid retrieval limits")
    m,files=read_pack(path)
    q=text.casefold().strip()
    terms=list(dict.fromkeys(q.split()))
    hits=[]
    for name,data in files.items():
        if not name.endswith(".md"):
            continue
        for start,end,heading,body in chunks(data.decode("utf-8")):
            low=(heading+"\n"+body).casefold()
            score=sum(low.count(term) for term in terms)+4*low.count(q)
            if score:
                hits.append((score,name,start,end,heading,body))
    hits.sort(key=lambda x:(-x[0],x[1],x[2]))
    rows=[]
    remaining=max_chars
    for score,name,start,end,heading,body in hits[:limit]:
        if remaining<=0:break
        selected=[]
        for line in body.splitlines():
            extra=len(line)+(1 if selected else 0)
            if extra>remaining:break
            selected.append(line)
            remaining-=extra
        if not selected:continue
        rows.append({"path":name,"line_start":start,"line_end":start+len(selected)-1,"heading":heading,
                     "excerpt":"\n".join(selected),"sha256":sha(files[name]),"score":score,
                     "truncated":len(selected)<len(body.splitlines()),
                     "citation_url":"https://github.com/fangxu-labs/hardware-ai-research/blob/"+m["commit"]+"/"+name+"#L"+str(start)+"-L"+str(start+len(selected)-1)})
    return {"commit":m["commit"],"status":STATUS,"query":text,"matches":len(rows),"passages":rows,
            "note":"Keyword retrieval only; candidate evidence, no factual or commercial clearance. Check original sources."}

EXTENDED = (("infrastructure","data/hardware/infrastructure.json","INF-"),
            ("modality","data/models/modalities.json","MOD-"))

def extended_source_ids(item):
    extra=item.get("additional_source_ids",[])
    if not isinstance(extra,list) or any(not isinstance(x,str) for x in extra):
        raise ValueError("invalid additional source ids")
    refs=[item.get("source_id"),*extra]
    if any(not isinstance(x,str) or not x for x in refs) or len(set(refs))!=len(refs):
        raise ValueError("missing or duplicate extended sources")
    return refs

def extended_records(files, source_ids):
    """Yield explicitly admitted extension records; old packs remain readable."""
    seen=set()
    for kind,path,prefix in EXTENDED:
        if path not in files:
            continue
        data=json.loads(files[path])
        if data.get("version")!=1 or not isinstance(data.get("records"),list):
            raise ValueError("invalid extended catalog: "+path)
        for item in data["records"]:
            if not isinstance(item,dict):
                raise ValueError("invalid extended observation")
            ident=item.get("id")
            if not isinstance(ident,str) or not re.fullmatch(prefix+r"[0-9]{4}",ident) or ident in seen:
                raise ValueError("invalid or duplicate extended identity")
            if not set(extended_source_ids(item))<=source_ids or item.get("status")!="candidate":
                raise ValueError("extended source or maturity mismatch")
            if kind=="modality" and (item.get("reuse")!="link-only" or item.get("commercial_clearance")!="not-assessed"):
                raise ValueError("extended model clearance mismatch")
            seen.add(ident)
            yield kind,path,item

def lookup_pack(path, identifier):
    """Resolve canonical identities to original observations and source records without inference."""
    if not isinstance(identifier,str) or not re.fullmatch(r"(?:HW|MDL|SRC|INF|MOD)-[A-Z0-9._-]{1,100}",identifier):
        raise ValueError("invalid identifier")
    m,files=read_pack(path)
    sources=json.loads(files["sources/registry.json"])
    index=json.loads(files["data/catalog-index.json"])
    source_map={x["id"]:x for x in sources}
    if identifier.startswith("SRC-"):
        record=source_map.get(identifier)
        return {"commit":m["commit"],"status":STATUS,"record":record,"note":"Original source record; access does not imply permission."}
    if identifier.startswith(("INF-","MOD-")):
        observations=list(extended_records(files,set(source_map)))
        hit=next((x for x in observations if x[2]["id"]==identifier),None)
        if hit is None:
            return {"commit":m["commit"],"status":STATUS,"record":None}
        kind,name,record=hit
        return {"commit":m["commit"],"status":STATUS,"kind":kind,"record":record,
                "observations":[{"path":name,"sha256":sha(files[name]),"record":record}],
                "sources":[source_map[x] for x in extended_source_ids(record)],
                "note":"Candidate extension; published specification or model-card observation, not deployment approval."}
    group="hardware" if identifier.startswith("HW-") else "models"
    record=next((x for x in index[group] if x["id"]==identifier),None)
    if record is None:
        return {"commit":m["commit"],"status":STATUS,"record":None}
    observations=[]
    for o in record["observations"]:
        name=validate_path(o["file"])
        if not name.endswith(".json") or name not in files:
            raise ValueError("missing observation dataset")
        rows=json.loads(files[name])
        raw=next((x for x in rows if x["id"]==o["id"]),None)
        if raw is None:
            raise ValueError("missing original observation")
        observations.append({"path":name,"sha256":sha(files[name]),"record":raw})
    refs=[source_map[x] for x in record["source_ids"]]
    return {"commit":m["commit"],"status":STATUS,"record":record,"observations":observations,"sources":refs,
            "note":"Independent observations may disagree; no automatic reconciliation or factual approval."}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sp=ap.add_subparsers(dest="command",required=True)
    e=sp.add_parser("export");e.add_argument("--ref",required=True);e.add_argument("--output",required=True);e.add_argument("--accept-candidate",action="store_true",required=True)
    v=sp.add_parser("verify");v.add_argument("archive")
    q=sp.add_parser("query");q.add_argument("archive");q.add_argument("--text",required=True);q.add_argument("--limit",type=int,default=5);q.add_argument("--max-chars",type=int,default=12000)
    l=sp.add_parser("lookup");l.add_argument("archive");l.add_argument("--id",required=True)
    a=ap.parse_args()
    try:
        if a.command=="export":
            result=export_pack(a.ref,a.output)
        elif a.command=="verify":
            m,files=read_pack(a.archive);result={"commit":m["commit"],"status":m["status"],"files":len(files),"integrity":"pass","authenticity":"not-verified"}
        elif a.command=="lookup":result=lookup_pack(a.archive,a.id)
        else:result=query_pack(a.archive,a.text,a.limit,a.max_chars)
    except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError,zipfile.BadZipFile) as exc:
        ap.exit(2,"ERROR: "+str(exc)+"\n")
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
