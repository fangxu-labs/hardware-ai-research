#!/usr/bin/env python3
"""Mock llama-bench for EXP-001 v2 fixture testing.

Prints canned llama-bench JSON (or a failure) so the bench wrapper and its
manifest logic can be tested without llama.cpp or any device. The canned
"ok" values are copied from the llama-bench README's own CSV example
(Qwen2.5-7B-Instruct-Q4_K_M.gguf on an RTX 4080) — they are NOT a DGX
Spark result and must never be quoted as one.

Usage:
    python mock_llama_bench.py --scenario ok|missing-fields|empty|fail
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mock llama-bench")
    ap.add_argument("--scenario", default="ok",
                    choices=("ok", "missing-fields", "empty", "fail"))
    ap.add_argument("--model-size", type=int, default=None,
                    help="override model_size in the canned output")
    ap.add_argument("--model-filename", default=None,
                    help="override model_filename in the canned output")
    args, _unknown = ap.parse_known_args(argv)  # ignore the wrapper's frozen args

    if args.scenario == "fail":
        print("mock llama-bench: simulated engine failure", file=sys.stderr)
        return 3
    if args.scenario == "empty":
        return 0
    name = ("llama-bench-ok.json" if args.scenario == "ok"
            else "llama-bench-missing-fields.json")
    with open(os.path.join(HERE, "fixtures", name)) as f:
        rows = json.load(f)
    for row in rows:
        if args.model_size is not None:
            row["model_size"] = args.model_size
        if args.model_filename is not None:
            row["model_filename"] = args.model_filename
    sys.stdout.write(json.dumps(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
