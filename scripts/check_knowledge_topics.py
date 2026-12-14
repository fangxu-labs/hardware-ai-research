"""Verify the finite topic map and generated browser copy, not global knowledge mastery."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p):return json.loads((ROOT/p).read_text(encoding="utf-8"))
def main():
    topics=load("data/knowledge-topics.json")["topics"];domains={x["id"] for x in load("data/domains.json")}
    ids={x["id"] for x in topics}
    assert len(ids)==len(topics) and {x["domain"] for x in topics}==domains
    for t in topics:
        assert t["outcome"] and set(t["prerequisites"])<=ids and t["id"] not in t["prerequisites"]
        if t["reading"]:
            path=(ROOT/"docs"/t["reading"]).resolve()
            assert path.is_relative_to((ROOT/"docs").resolve()) and path.is_file(),t
            assert t["status"]=="candidate-reading-mapped"
        else:assert t["status"]=="gap"
    actual=json.loads((ROOT/"docs/academy/learning-data.js").read_text(encoding="utf-8").removeprefix("window.HarLearningTopics = ").strip().removesuffix(";"))
    assert actual==topics
    print("PASS: finite topic map",len(topics),"mapped",sum(bool(t["reading"]) for t in topics),"gaps",sum(not t["reading"] for t in topics))
if __name__=="__main__":main()
