"""Verify candidate pack against local Git and report record-level changes. Offline only."""
import argparse
import json
import subprocess
import zipfile
from collections import Counter
import knowledge_exchange as ex
import knowledge_sync as sync

def verify_origin(archive,ref,root=ex.ROOT):
    manifest,actual=ex.read_pack(archive)
    commit,expected=ex.snapshot(ref,root)
    if commit!=manifest["commit"]:
        raise ValueError("archive commit differs from selected local Git commit")
    if actual!=expected:
        raise ValueError("archive differs from committed export allowlist or blob content")
    return {"commit":commit,"files":len(actual),"status":ex.STATUS,
            "verification":"matches-local-git-snapshot",
            "note":"Git commit trust must be established independently; not signature or publication approval."}

def records(files):
    idx=json.loads(files["data/catalog-index.json"])
    sources=json.loads(files["sources/registry.json"])
    out={}
    for category in ("hardware","models"):
        for row in idx[category]:
            key=row["id"]
            if key in out:raise ValueError("duplicate identity: "+key)
            observations=[]
            for o in row["observations"]:
                path=ex.validate_path(o["file"])
                if not path.endswith(".json") or path not in files:
                    raise ValueError("missing observation dataset")
                raw=next((x for x in json.loads(files[path]) if x["id"]==o["id"]),None)
                if raw is None:raise ValueError("missing observation")
                observations.append({"path":path,"record":raw})
            out[key]={"kind":category,"identity":row,"observations":observations}
    for kind,path,row in ex.extended_records(files,{x["id"] for x in sources}):
        key=row["id"]
        if key in out:raise ValueError("duplicate extended identity: "+key)
        out[key]={"kind":kind,"record":row}
    for row in sources:
        key=row["id"]
        if key in out:raise ValueError("duplicate source identity")
        out[key]={"kind":"source","record":row}
    return out

def record_diff(old_path,new_path):
    ma,a=ex.read_pack(old_path);mb,b=ex.read_pack(new_path)
    left=records(a);right=records(b)
    changes=[]
    for key in sorted(left.keys()|right.keys()):
        old=left.get(key);new=right.get(key)
        if old==new:continue
        kind=(new or old)["kind"]
        if old is None:action="added";fields=[]
        elif new is None:action="removed";fields=[]
        else:
            action="modified"
            # Identify meaningful top-level record changes, not unrelated file hashes.
            fields=sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))
            for name in ("identity","record"):
                if name in fields and isinstance(old.get(name),dict) and isinstance(new.get(name),dict):
                    fields.extend(name+"."+k for k in sorted(old[name].keys()|new[name].keys()) if old[name].get(k)!=new[name].get(k))
        changes.append({"id":key,"kind":kind,"action":action,"changed_fields":fields})
    return {"base_commit":ma["commit"],"target_commit":mb["commit"],"status":ex.STATUS,
            "file_changes":sync.file_changes(a,b),"records":changes,
            "counts":dict(Counter(x["kind"]+":"+x["action"] for x in changes)),
            "note":"Structural comparison, not fact correction, source reassessment or proof of semantic identity."}

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("origin");a.add_argument("archive");a.add_argument("--ref",required=True)
    a=s.add_parser("records");a.add_argument("old");a.add_argument("new")
    args=p.parse_args()
    try:
        result=verify_origin(args.archive,args.ref) if args.cmd=="origin" else record_diff(args.old,args.new)
    except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError,zipfile.BadZipFile) as e:
        p.exit(2,"ERROR: "+str(e)+"\n")
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
