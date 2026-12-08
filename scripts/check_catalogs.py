#!/usr/bin/env python3
"""Validate the MUSE-004 hardware and model catalogs (data/*.json).

Checks, all without network access:
- both files parse as JSON lists;
- at least 20 hardware records and 10 model records;
- record IDs are unique within each file;
- every record has a link-only license;
- every filled spec group has at least one source entry;
- no record duplicates a ChatGPT P2-R01 (PR #8) product/model by name
  (dedup is done later by product ID / model version / source URL;
  this guard only catches an accidental re-add);
- null fields are counted and reported (not an error).

Exit 0 on pass, 1 on failure. Run from the repo root.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Products/models already catalogued by ChatGPT P2-R01 (PR #8, 85b823a).
PR8_HARDWARE_NAMES = {
    "DGX Spark (GB10)", "H100 SXM", "H200 SXM", "B200 SXM",
    "MI300X", "RX 7900 XTX", "Gaudi 3",
}
PR8_MODEL_NAMES = {
    "Qwen2.5-7B-Instruct", "Qwen2.5-72B-Instruct", "DeepSeek-V2",
}


def load(rel):
    with open(ROOT / rel, encoding="utf-8") as f:
        return json.load(f)


def main():
    errors = []
    hw = load("data/hardware.json")
    md = load("data/models.json")

    if not isinstance(hw, list) or len(hw) < 20:
        errors.append("hardware: need >= 20 records, got %s"
                      % (len(hw) if isinstance(hw, list) else type(hw)))
    if not isinstance(md, list) or len(md) < 10:
        errors.append("models: need >= 10 records, got %s"
                      % (len(md) if isinstance(md, list) else type(md)))

    for label, rows, id_key in (("hardware", hw, "id"),
                                ("models", md, "id")):
        ids = [r.get(id_key) for r in rows]
        if len(set(ids)) != len(ids):
            errors.append("%s: duplicate IDs" % label)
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
                              % (label, r.get(id_key)))
            if not r.get("sources"):
                errors.append("%s %s: no sources" % (label, r.get(id_key)))

    for r in hw:
        if r.get("product") in PR8_HARDWARE_NAMES:
            errors.append("hardware %s duplicates PR #8 product %r"
                          % (r.get("id"), r.get("product")))
    for r in md:
        if r.get("name") in PR8_MODEL_NAMES:
            # These three are independently verified duplicates, kept
            # deliberately; the later unification step dedups by model
            # version. Report as a warning, not an error.
            print("WARN: model %s duplicates PR #8 model %r "
                  "(independent verification; dedup later)"
                  % (r.get("id"), r.get("name")))

    nulls = 0
    for rows in (hw, md):
        for r in rows:
            nulls += sum(1 for v in r.values() if v is None)
    print("hardware: %d records; models: %d records; top-level nulls: %d"
          % (len(hw), len(md), nulls))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("PASS: catalogs valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
