import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/"data/benchmarks/public-results.json").read_text())["records"]
snap=json.loads((ROOT/"docs/tools/browser/benchmark-data.js").read_text().strip().removeprefix("window.HarBenchmarks = ").removesuffix(";"))
assert rows==snap,"benchmark snapshot drift"
print("PASS: benchmark browser snapshot",len(rows))
