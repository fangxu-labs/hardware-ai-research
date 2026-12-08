"""Registry consistency guard (MUSE-001 original improvement).

Problem: the same facts are written in three places by hand --
``sources/registry.json`` (machine-readable), ``docs/sources.md``
(human table) and ``docs/knowledge/index.md`` (per-domain counts).
Nothing in the baseline checks that the three agree, so a later edit
to one file silently drifts from the others. This script is the
single-source-of-truth guard: the registry is authoritative, the two
Markdown files must match it exactly, and CI fails on drift.

It is deliberately stricter than check_registry.py (which only checks
format and ID uniqueness) and deliberately separate from it, so a
failure here names the drift instead of hiding inside a format error.

Checks:
  1. Every SRC id in the registry appears exactly once in
     docs/sources.md, and no other SRC id appears there.
  2. Every registry URL appears in docs/sources.md.
  3. Per-domain counts in docs/knowledge/index.md equal the registry
     counts, for all 12 domains including the zero-count ones.
  4. Every domain in data/domains.json appears in the knowledge table.

Warnings (do not fail the build, but are printed):
  * version == "rolling" (unreproducible; record a dated snapshot).
  * checked_on older than 90 days (stale entry; re-verify or re-date).

Usage: python scripts/check_consistency.py
Exit 0 = consistent; exit 1 = drift found (message names the mismatch).
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STALE_DAYS = 90


def fail(msg: str, errors: list) -> None:
    errors.append(msg)
    print(f"FAIL: {msg}", file=sys.stderr)


def main() -> int:
    registry = json.loads((ROOT / "sources/registry.json").read_text(encoding="utf-8"))
    domains = json.loads((ROOT / "data/domains.json").read_text(encoding="utf-8"))
    sources_md = (ROOT / "docs/sources.md").read_text(encoding="utf-8")
    knowledge_md = (ROOT / "docs/knowledge/index.md").read_text(encoding="utf-8")
    errors: list = []

    reg_ids = [s["id"] for s in registry]
    md_ids = re.findall(r"SRC-\d+", sources_md)
    if Counter(md_ids) != Counter(reg_ids):
        fail(f"sources.md SRC ids {sorted(set(md_ids))} != registry "
             f"{sorted(set(reg_ids))} (duplicates in md: "
             f"{[i for i, c in Counter(md_ids).items() if c > 1]})", errors)
    for s in registry:
        if s["url"] not in sources_md:
            fail(f"registry URL missing from docs/sources.md: "
                 f"{s['id']} {s['url']}", errors)

    counts = Counter(s["domain"] for s in registry)
    table = dict(re.findall(r"\| (K\d+) \|[^|]+\|[^|]+\| (\d+) \|", knowledge_md))
    for d in domains:
        want = counts.get(d["id"], 0)
        got = table.get(d["id"])
        if got is None:
            fail(f"knowledge table missing domain {d['id']}", errors)
        elif int(got) != want:
            fail(f"knowledge table {d['id']} says {got}, registry says "
                 f"{want}", errors)
    extra = set(table) - {d["id"] for d in domains}
    if extra:
        fail(f"knowledge table has unknown domains: {sorted(extra)}", errors)

    today = date.today()
    for s in registry:
        if s["version"] == "rolling":
            print(f"WARN: {s['id']} version is 'rolling' (unreproducible)")
        try:
            checked = date.fromisoformat(s["checked_on"])
            if (today - checked).days > STALE_DAYS:
                print(f"WARN: {s['id']} checked_on {s['checked_on']} is "
                      f"older than {STALE_DAYS} days")
        except ValueError:
            fail(f"{s['id']} checked_on is not a valid date: "
                 f"{s['checked_on']}", errors)

    if errors:
        print(f"FAIL: {len(errors)} consistency error(s)", file=sys.stderr)
        return 1
    print(f"PASS: registry, sources.md and knowledge table agree "
          f"({len(registry)} sources, {len(domains)} domains)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
