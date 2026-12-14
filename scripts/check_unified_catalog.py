import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
src={r["id"] for r in load("sources/registry.json")}
index=load("data/catalog-index.json")
for kind,label in (("hardware","product"),("models","name")):
    rows=index[kind]
    assert len({r["id"] for r in rows})==len(rows)
    assert len({r[label].casefold() for r in rows})==len(rows)
    seen=set()
    for r in rows:
        assert r["source_ids"] and set(r["source_ids"])<=src
        for o in r["observations"]:
            key=(o["file"],o["id"])
            assert key not in seen and any(x["id"]==o["id"] for x in load(o["file"])),key
            seen.add(key)
    assert len(seen)==sum(len(load(p)) for p in {o["file"] for r in rows for o in r["observations"]})
print("PASS: unified catalog",len(index["hardware"]),"hardware identities,",len(index["models"]),"model identities")
