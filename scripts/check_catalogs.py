#!/usr/bin/env python3
"""Validate the hardware and model catalogs (data/*.json).

Covers the MUSE-004 files (data/hardware.json, data/models.json) and the
PR #8 files merged via PR #10 (data/hardware/catalog.json,
data/models/catalog.json).

Checks, all without network access:
- all four files parse as JSON lists;
- data/hardware.json >= 20 records, data/models.json >= 30 records;
- record IDs are unique within each file;
- every record in the MUSE-004 files has a link-only license and at
  least one source entry;
- no product-name overlap between the two hardware files, and no
  model-name overlap between the two model files except the three
  known same-version duplicates (warned, not failed);
- valid-spec hardware identities across both hardware files >= 50
  (a record counts when it carries at least one numeric spec:
  memory size/bandwidth/bus width, compute, or TDP);
- null fields are counted and reported (not an error).

Exit 0 on pass, 1 on failure. Run from the repo root.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Models in data/models/catalog.json that data/models.json also carries
# as independently verified duplicates (same version; dedup later by
# model version). Warned, not failed.
KNOWN_MODEL_DUP_NAMES = {
    "Qwen2.5-7B-Instruct", "Qwen2.5-72B-Instruct", "DeepSeek-V2",
}


def load(rel):
    with open(ROOT / rel, encoding="utf-8") as f:
        return json.load(f)


def hw_has_spec(r):
    m, c = r["memory"], r["compute"]
    return any([m["size_gb"], m["bandwidth_gb_s"], m["bus_width_bits"],
                c["fp16_tflops"], c["bf16_tflops"], c["fp8_tflops"],
                c["int8_tops"], r["tdp_w"]])


def cat_has_spec(r):
    return r.get("memory_gb") is not None or r.get("bandwidth_gb_s") is not None


def main():
    errors = []
    hw = load("data/hardware.json")
    md = load("data/models.json")
    hw_cat = load("data/hardware/catalog.json")
    md_cat = load("data/models/catalog.json")

    if not isinstance(hw, list) or len(hw) < 20:
        errors.append("hardware.json: need >= 20 records, got %s"
                      % (len(hw) if isinstance(hw, list) else type(hw)))
    if not isinstance(md, list) or len(md) < 30:
        errors.append("models.json: need >= 30 records, got %s"
                      % (len(md) if isinstance(md, list) else type(md)))

    for label, rows in (("hardware.json", hw), ("models.json", md),
                        ("hardware/catalog.json", hw_cat),
                        ("models/catalog.json", md_cat)):
        ids = [r.get("id") for r in rows]
        if len(set(ids)) != len(ids):
            errors.append("%s: duplicate IDs" % label)

    for label, rows in (("hardware.json", hw), ("models.json", md)):
        for r in rows:
            lic = r.get("license")
            if isinstance(lic, dict):
                ok_link = lic.get("reuse") == "link-only"
            else:
                # Model records carry the weight license as a string plus
                # a license_note stating the link-only reuse rule.
                ok_link = (isinstance(lic, str) and
                           r.get("license_note", "").startswith("link-only"))
            if not ok_link:
                errors.append("%s %s: license reuse is not link-only"
                              % (label, r.get("id")))
            if not r.get("sources"):
                errors.append("%s %s: no sources" % (label, r.get("id")))

    for r in hw_cat:
        if not r.get("source_id") or not r.get("evidence"):
            errors.append("hardware/catalog.json %s: missing source_id/evidence"
                          % r.get("id"))
    for r in md_cat:
        if not r.get("source_ids"):
            errors.append("models/catalog.json %s: missing source_ids"
                          % r.get("id"))

    hw_names = {r["product"].casefold() for r in hw}
    for r in hw_cat:
        if r["name"].casefold() in hw_names:
            errors.append("hardware %s duplicates hardware.json product %r"
                          % (r.get("id"), r.get("name")))
    md_names = {r["name"] for r in md}
    for r in md_cat:
        if r["name"] in md_names and r["name"] not in KNOWN_MODEL_DUP_NAMES:
            errors.append("models/catalog.json %s duplicates models.json %r"
                          % (r.get("id"), r.get("name")))
    for r in md:
        if r.get("name") in KNOWN_MODEL_DUP_NAMES:
            print("WARN: model %s duplicates catalog.json model %r "
                  "(independent verification; dedup later)"
                  % (r.get("id"), r.get("name")))

    valid_specs = (sum(1 for r in hw if hw_has_spec(r)) +
                   sum(1 for r in hw_cat if cat_has_spec(r)))
    if valid_specs < 50:
        errors.append("valid-spec hardware identities: need >= 50, got %d"
                      % valid_specs)

    nulls = 0
    for rows in (hw, md):
        for r in rows:
            nulls += sum(1 for v in r.values() if v is None)
    print("hardware.json: %d records; hardware/catalog.json: %d records; "
          "valid-spec identities: %d"
          % (len(hw), len(hw_cat), valid_specs))
    print("models.json: %d records; models/catalog.json: %d records; "
          "top-level nulls: %d" % (len(md), len(md_cat), nulls))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("PASS: catalogs valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
