"""Offline delta transport for verified candidate knowledge packs. No automatic publishing."""
import argparse
import base64
import json
import zipfile
from pathlib import Path
import knowledge_exchange as ex

MAX_DELTA = 48 * 1024 * 1024

def file_changes(old, new):
    return {"added": sorted(new.keys()-old.keys()),
            "removed": sorted(old.keys()-new.keys()),
            "modified": sorted(p for p in old.keys() & new.keys() if old[p]!=new[p])}

def compare(old_path,new_path):
    old, a=ex.read_pack(old_path); new,b=ex.read_pack(new_path)
    changes=file_changes(a,b)
    return {"base_commit":old["commit"],"target_commit":new["commit"],"status":ex.STATUS,
            **changes,"unchanged":len(a)-len(changes["removed"])-len(changes["modified"]),
            "changed_payload_bytes":sum(len(b[p]) for p in changes["added"]+changes["modified"])}

def create_delta(old_path,new_path,output):
    old,a=ex.read_pack(old_path); new,b=ex.read_pack(new_path)
    changes=file_changes(a,b)
    payload={"format":1,"status":ex.STATUS,"publication_authorized":False,
             "base_manifest_sha256":ex.sha(ex.encoded(old)),"target_manifest":new,
             "removed":changes["removed"],"changed":{p:base64.b64encode(b[p]).decode("ascii") for p in changes["added"]+changes["modified"]}}
    data=ex.encoded(payload)
    if len(data)>MAX_DELTA:
        raise ValueError("delta exceeds size limit")
    with Path(output).open("xb") as out:
        out.write(data)
    return {"base_commit":old["commit"],"target_commit":new["commit"],"status":ex.STATUS,
            "changed_files":len(payload["changed"]),"removed_files":len(payload["removed"]),
            "delta_bytes":len(data),"sha256":ex.sha(data)}

def read_delta(path):
    with Path(path).open("rb") as f:
        data=f.read(MAX_DELTA+1)
    if len(data)>MAX_DELTA:
        raise ValueError("delta too large")
    payload=json.loads(data)
    if set(payload)!={"format","status","publication_authorized","base_manifest_sha256","target_manifest","removed","changed"} or payload["format"]!=1 or payload["status"]!=ex.STATUS or payload["publication_authorized"] is not False:
        raise ValueError("invalid delta format or status")
    return payload

def apply_delta(old_path,delta_path,output,expected_target):
    old,files=ex.read_pack(old_path); d=read_delta(delta_path)
    target=d["target_manifest"]
    if not ex.HEX.fullmatch(expected_target) or target.get("commit")!=expected_target:
        raise ValueError("target commit does not match independently selected SHA")
    if d["base_manifest_sha256"]!=ex.sha(ex.encoded(old)):
        raise ValueError("base manifest mismatch")
    removed=d["removed"]; changed=d["changed"]
    if not isinstance(removed,list) or not isinstance(changed,dict) or len(removed)+len(changed)>2*ex.MAX_ENTRIES:
        raise ValueError("invalid change inventory")
    for path in removed:
        ex.validate_path(path)
        if path not in files or path in changed:
            raise ValueError("invalid removal")
        del files[path]
    total=sum(map(len,files.values()))
    for path,b64 in changed.items():
        ex.validate_path(path)
        if not isinstance(b64,str) or len(b64)>4*((ex.MAX_FILE+2)//3):
            raise ValueError("encoded member too large")
        data=base64.b64decode(b64,validate=True)
        data.decode("utf-8")
        if len(data)>ex.MAX_FILE:
            raise ValueError("member too large")
        total+=len(data)-len(files.get(path,b""))
        if total>ex.MAX_TOTAL:
            raise ValueError("target too large")
        files[path]=data
    if not files or len(files)>ex.MAX_ENTRIES:
        raise ValueError("invalid target inventory")
    expected=ex.manifest_for(expected_target,files)
    if target!=expected:
        raise ValueError("target manifest or content hash mismatch")
    # Identical ZIP convention to the full export; old archive is never overwritten.
    with Path(output).open("xb") as out:
        with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_STORED) as z:
            for path,data in [("manifest.json",ex.encoded(expected)),*sorted(files.items())]:
                info=zipfile.ZipInfo(path,date_time=(1980,1,1,0,0,0))
                info.create_system=3;info.external_attr=0o100644<<16
                z.writestr(info,data)
    return {"commit":expected_target,"status":ex.STATUS,"files":len(files),
            "archive_sha256":ex.sha(Path(output).read_bytes()),"authenticity":"not-verified"}

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    for name in ("diff","delta"):
        a=s.add_parser(name);a.add_argument("old");a.add_argument("new")
        if name=="delta":a.add_argument("--output",required=True)
    a=s.add_parser("apply");a.add_argument("old");a.add_argument("delta");a.add_argument("--output",required=True);a.add_argument("--expected-target",required=True)
    args=p.parse_args()
    try:
        if args.cmd=="diff":r=compare(args.old,args.new)
        elif args.cmd=="delta":r=create_delta(args.old,args.new,args.output)
        else:r=apply_delta(args.old,args.delta,args.output,args.expected_target)
    except (ValueError,KeyError,TypeError,OSError,zipfile.BadZipFile) as e:
        p.exit(2,"ERROR: "+str(e)+"\n")
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
