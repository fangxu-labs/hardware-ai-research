"""Offline theory self-check and documented human rubric assessment."""
import argparse
import json
from pathlib import Path
from measurement_acceptance import load, require, nonempty

ROOT = Path(__file__).resolve().parents[1]
GATES = ("fabricated_evidence", "unauthorized_operation", "permission_violation", "material_unit_error")

def bank():
    data = load(ROOT / "data/academy-assessment.json")
    require(data["version"] == 1, "bank version")
    tracks = {t["id"]:t for t in data["tracks"]}
    require(set(tracks) == {f"L0{i}" for i in range(1,8)} and len(data["tracks"]) == 7, "track coverage")
    ids = set()
    for t in tracks.values():
        require(len(t["questions"]) == 3, "question coverage")
        require(len(t["rubric"]) == 4 and len({x["name"] for x in t["rubric"]}) == 4
                and all(type(x["weight"]) is int and x["weight"] > 0 and nonempty(x["criterion"])
                        for x in t["rubric"]) and sum(x["weight"] for x in t["rubric"]) == 100, "rubric weights")
        for q in t["questions"]:
            require(q["id"] not in ids and q["id"].startswith(t["id"]+"-"), "question identity")
            ids.add(q["id"])
            require(len(q["options"]) == 3 and len(set(q["options"])) == 3 and type(q["answer"]) is int
                    and 0 <= q["answer"] < 3 and nonempty(q["explanation"]) and nonempty(q["prompt"]), "invalid question")
            require((ROOT / "docs" / q["reading"]).is_file(), "reading missing")
    return tracks

def theory(track, answers):
    require(isinstance(answers, dict), "invalid answers")
    qs = track["questions"]
    require(set(answers) <= {q["id"] for q in qs}, "unknown question")
    require(all(type(v) is int and 0 <= v < 3 for v in answers.values()), "invalid option")
    feedback = [{"id":q["id"],"correct":answers.get(q["id"]) == q["answer"],
                 "answer":q["answer"],"explanation":q["explanation"]} for q in qs]
    return {"status":"self-check-only","correct":sum(x["correct"] for x in feedback),
            "total":len(qs),"feedback":feedback}

def project(track, review):
    require(isinstance(review, dict) and set(review) ==
            {"track","submission_ref","reviewer","gates","ratings"}, "review fields")
    require(review["track"] == track["id"] and nonempty(review["submission_ref"]) and nonempty(review["reviewer"]), "review identity")
    gates = review["gates"]
    require(isinstance(gates, dict) and set(gates) == set(GATES)
            and all(v in ("clear","fail","unknown") for v in gates.values()), "gate fields")
    ratings = review["ratings"]
    require(isinstance(ratings, dict) and set(ratings) == {r["name"] for r in track["rubric"]}, "missing/extra ratings")
    score = 0
    for row in track["rubric"]:
        rating = ratings[row["name"]]
        require(isinstance(rating, dict) and set(rating) == {"level","evidence","rationale"}
                and type(rating["level"]) is int and 0 <= rating["level"] <= 4
                and nonempty(rating["evidence"]) and nonempty(rating["rationale"]), "invalid rating")
        score += row["weight"] * rating["level"] / 4
    verdict = ("fail" if "fail" in gates.values() else "pending" if "unknown" in gates.values()
               else "candidate-pass" if score >= 80 else "fail")
    return {"score":score,"verdict":verdict,"certified":False,
            "note":"Human reviewer assertions; evidence authenticity and independence not verified by this tool."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("track", choices=[f"L0{i}" for i in range(1,8)])
    p.add_argument("mode", choices=["questions","rubric","theory","project"])
    p.add_argument("submission", nargs="?", type=Path)
    a = p.parse_args()
    try:
        t = bank()[a.track]
        if a.mode == "questions":
            result = [{k:v for k,v in q.items() if k not in ("answer","explanation")} for q in t["questions"]]
        elif a.mode == "rubric":
            result = t["rubric"]
        else:
            require(a.submission is not None, "submission file required")
            result = theory(t, load(a.submission)) if a.mode == "theory" else project(t, load(a.submission))
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        p.exit(2, f"REJECT: {exc}\n")

if __name__ == "__main__":
    main()
