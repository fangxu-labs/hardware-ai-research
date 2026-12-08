"""Check basic invariants of the public source registry."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sources = json.loads((ROOT / "sources/registry.json").read_text(encoding="utf-8"))
domains = json.loads((ROOT / "data/domains.json").read_text(encoding="utf-8"))
schema = json.loads((ROOT / "schemas/source.schema.json").read_text(encoding="utf-8"))
from jsonschema import Draft202012Validator, FormatChecker
validator = Draft202012Validator(schema, format_checker=FormatChecker())
domain_ids = {d["id"] for d in domains}
if domain_ids != {f"K{i:02d}" for i in range(1, 13)} or len(domains) != 12:
    raise SystemExit("Invalid domain baseline")
seen = set()
for source in sources:
    validator.validate(source)
    if source["id"] in seen or source["domain"] not in domain_ids:
        raise SystemExit(f"Duplicate ID or unknown domain: {source['id']}")
    seen.add(source["id"])
print(f"PASS: {len(sources)} source records, {len(domains)} domains")
