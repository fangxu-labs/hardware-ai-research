"""Check the browser catalog snapshot matches the canonical identity and source registries."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path):return json.loads((ROOT/path).read_text(encoding="utf-8"))
def snapshot():
    i=load("data/catalog-index.json"); s=load("sources/registry.json"); aliases=load("data/catalog-aliases.json")
    h=load("data/hardware/infrastructure.json")["records"]; m=load("data/models/modalities.json")["records"]
    ids={x["id"] for x in i["hardware"]+i["models"]+h+m}
    if not set(aliases)<=ids:raise ValueError("unknown alias identity")
    return {"infrastructure":[{"id":x["id"],"name":x["name"],"category":x["kind"],"status":x["status"],"scope":x["evidence"],"source_ids":[x["source_id"],*x.get("additional_source_ids",[])],"aliases":aliases.get(x["id"],[]),"specs":x["specs"],"note":x["note"],"vendor":x["vendor"]} for x in h],
            "modalities":[{"id":x["id"],"name":x["name"],"category":x["task"],"status":x["config_status"],"scope":x["input"]+" → "+x["output"],"revision":x["revision"],"source_ids":[x["source_id"],*x.get("additional_source_ids",[])],"aliases":aliases.get(x["id"],[]),"note":x["evaluation"]+"；"+x.get("access_observation",""),"license":x["license_label_observation"],"specs":x.get("config_observation")} for x in m],
            "hardware":[{"id":x["id"],"name":x["product"],"category":x["category"],"status":x["status"],"scope":x["scope"],"source_ids":x["source_ids"],"aliases":aliases.get(x["id"],[])} for x in i["hardware"]],
            "models":[{"id":x["id"],"name":x["name"],"category":x.get("architecture"),"status":x["config_verification"],"scope":x.get("attention"),"revision":x["revision"],"source_ids":x["source_ids"],"aliases":aliases.get(x["id"],[])} for x in i["models"]],
            "sources":[{"id":x["id"],"name":x["title"],"category":x["domain"],"status":x["license"]["status"],"scope":x["version"],"url":x["url"]} for x in s]}
def main():
    path=ROOT/"docs/tools/browser/catalog-data.js"
    expected=snapshot()
    if sys.argv[1:]==["--write"]:
        path.write_text("window.HarCatalog = "+json.dumps(expected,ensure_ascii=False,indent=2)+";\n",encoding="utf-8")
    actual=json.loads(path.read_text(encoding="utf-8").removeprefix("window.HarCatalog = ").strip().removesuffix(";"))
    if actual!=expected:raise SystemExit("FAIL: regenerate catalog snapshot with --write")
    print("PASS: searchable catalog snapshot matches all canonical identities and URLs")
if __name__=="__main__":main()
