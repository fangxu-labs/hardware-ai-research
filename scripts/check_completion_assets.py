"""Check assets and catalog status, not scientific quality."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p):return json.loads((ROOT/p).read_text(encoding="utf-8"))
packs=load("data/project-workpacks.json")["packs"]
assert sum(x["weight"] for x in packs)==100
for x in packs:
    assert x["gap"] and all((ROOT/p).is_file() for p in x["evidence"]),x["id"]
idx=load("data/catalog-index.json")
hw={x["id"]:x for x in load("data/hardware.json")}
for x in idx["hardware"]:
    if x["id"] in hw:
        raw=hw[x["id"]]
        has=any(type(v) in (int,float) and v>0 for v in list(raw["memory"].values())+list(raw["compute"].values())+[raw["tdp_w"]])
        assert (x["status"]=="candidate")==has,x["id"]
assert sum(x["status"]=="candidate" for x in idx["hardware"])>=50
assert len(idx["models"])>=30
assert all(x["config_verification"] and (not x["revision"] or re.fullmatch(r"[a-f0-9]{40}",x["revision"])) for x in idx["models"])
for n in ("foundation","operations","ai-engineering","architecture","presales","researcher","management"):
    t=(ROOT/f"docs/academy/{n}.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^### 单元 ",t,re.M))==4 and "## 综合项目" in t and "## 考核规则" in t,n
print("PASS: workpack evidence paths, hardware/model states, seven course structures")
