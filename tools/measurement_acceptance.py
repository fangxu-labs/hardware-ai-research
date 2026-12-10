"""Offline structural acceptance of candidate local measurements; never runs hardware.

This is not authorization verification or independent scientific review.
Keep private raw evidence outside the public repository.
"""
import argparse
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

SHA = re.compile(r"[0-9a-f]{64}\Z")
FIELDS = ("model_sha256", "engine_revision", "precision", "workload_sha256",
          "protocol", "input_tokens", "output_tokens", "concurrency",
          "quality_rule", "measurement_boundary", "meter_method")
METRICS = ("output_tokens_per_s", "ttft_ms", "tpot_ms", "energy_j")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load(path):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            require(key not in out, "duplicate JSON key: " + key)
            out[key] = value
        return out
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique,
                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))

def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def number(value, positive=False):
    return type(value) in (float, int) and math.isfinite(value) and (value > 0 if positive else value >= 0)

def artifact(root, entry):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"}, "bad artifact")
    require(nonempty(entry["path"]) and valid_sha(entry["sha256"]), "bad artifact identity")
    relative = Path(entry["path"])
    require(not relative.is_absolute() and ".." not in relative.parts, "unsafe artifact path")
    root = root.resolve()
    p = root
    for part in relative.parts:
        p = p / part
        require(not p.is_symlink(), "symlink artifact")
    require(p.is_file() and p.resolve().is_relative_to(root), "missing/outside artifact")
    with p.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    require(digest == entry["sha256"], "artifact digest mismatch")
    return p

def validate(root):
    root = Path(root)
    m = load(root / "measurement.json")
    require(isinstance(m, dict) and set(m) == {"version", "kind", "run_id", "authorization_ref",
            "operator", "system", "configuration", "artifacts", "status", "reason"}, "manifest fields")
    require(type(m["version"]) is int and m["version"] == 1 and m["kind"] in
            ("local-measurement-candidate", "synthetic-fixture"), "unsupported evidence class")
    require(all(nonempty(m[k]) for k in ("run_id", "authorization_ref", "operator", "system")),
            "missing identity/authorization reference")
    c = m["configuration"]
    require(isinstance(c, dict) and set(c) == set(FIELDS), "configuration fields")
    require(all(valid_sha(c[k]) for k in ("model_sha256", "workload_sha256")), "unpinned input")
    require(all(type(c[k]) is int and c[k] > 0 for k in ("input_tokens","output_tokens","concurrency")),
            "invalid workload")
    require(c["output_tokens"] >= 2, "TPOT requires multiple output tokens")
    require(all(nonempty(c[k]) for k in FIELDS if k not in
            ("model_sha256","workload_sha256","input_tokens","output_tokens","concurrency")), "missing protocol metadata")
    a = m["artifacts"]
    require(isinstance(a, dict) and set(a) == {"raw", "environment", "samples"}, "artifact roles")
    raw = artifact(root, a["raw"])
    env = artifact(root, a["environment"])
    require(raw.stat().st_size > 0 and env.stat().st_size > 0 and raw != env, "empty or reused evidence")
    require(m["status"] in ("passed", "failed"), "invalid status")
    if m["status"] == "failed":
        require(nonempty(m["reason"]) and a["samples"] is None, "failed run cannot report metrics")
        return {"run_id": m["run_id"], "kind": m["kind"], "status": "failed-record",
                "configuration": c, "system": m["system"], "metrics": None, "approved": False}
    require(m["reason"] is None, "unexpected reason")
    samples_path = artifact(root, a["samples"])
    require(samples_path not in (raw, env), "reused evidence")
    rows = load(samples_path)
    require(isinstance(rows, list) and len(rows) >= 5, "need at least five repetitions")
    values = {k: [] for k in METRICS}
    for row in rows:
        require(isinstance(row, dict) and set(row) == {"elapsed_s","completed_output_tokens",
                "ttft_ms","tpot_ms","energy_j","quality_pass"}, "sample fields")
        require(row["quality_pass"] is True, "quality gate")
        require(number(row["elapsed_s"], True) and type(row["completed_output_tokens"]) is int
                and row["completed_output_tokens"] == c["output_tokens"] * c["concurrency"],
                "invalid throughput inputs or incomplete fixed workload")
        values["output_tokens_per_s"].append(row["completed_output_tokens"] / row["elapsed_s"])
        for k in ("ttft_ms","tpot_ms","energy_j"):
            require(number(row[k], True), "invalid metric: " + k)
            values[k].append(row[k])
    metrics = {}
    for k, v in values.items():
        mean = statistics.mean(v)
        sd = statistics.stdev(v)
        require(math.isfinite(mean) and math.isfinite(sd), "nonfinite aggregate")
        metrics[k] = {"mean": mean, "sample_sd": sd, "n": len(v), "cv": sd / mean}
    stable = all(x["cv"] <= .20 for x in metrics.values())
    return {"run_id":m["run_id"],"kind":m["kind"],"system":m["system"],"configuration":c,
            "status":"structural-pass" if stable else "unstable", "metrics":metrics,"approved":False}

def compare(a, b):
    require(a["kind"] == b["kind"] == "local-measurement-candidate", "synthetic or mixed evidence")
    require(a["status"] == b["status"] == "structural-pass", "non-passing run")
    require(a["configuration"] == b["configuration"], "different workload/protocol/boundary")
    require(a["run_id"] != b["run_id"], "duplicate run")
    return {"throughput_ratio": b["metrics"]["output_tokens_per_s"]["mean"] /
                                a["metrics"]["output_tokens_per_s"]["mean"],
            "energy_ratio": b["metrics"]["energy_j"]["mean"] / a["metrics"]["energy_j"]["mean"],
            "approved": False, "note": "Candidate system comparison; independent review required; no causal claim."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--compare", type=Path)
    args = p.parse_args()
    try:
        result = validate(args.directory)
        if args.compare:
            result = compare(result, validate(args.compare))
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0 if result.get("status", "structural-pass") == "structural-pass" else 2
    except (ValueError, OSError, TypeError, KeyError, OverflowError) as exc:
        p.exit(2, f"REJECT: {exc}\n")

if __name__ == "__main__":
    raise SystemExit(main())
