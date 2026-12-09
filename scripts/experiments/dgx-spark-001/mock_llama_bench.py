#!/usr/bin/env python3
"""Mock llama-bench for EXP-001 v2 fixture testing.

Prints canned llama-bench JSON (or a failure) so the bench wrapper and its
manifest logic can be tested without llama.cpp or any device. The canned
"ok" values are copied from the llama-bench README's own CSV example
(Qwen2.5-7B-Instruct-Q4_K_M.gguf on an RTX 4080) — they are NOT a DGX
Spark result and must never be quoted as one.

Scenarios:
  ok            valid pp + tg rows (README values)
  missing-fields  tg row missing avg_ns
  empty         no stdout at all
  fail          non-zero exit code
  timeout       sleeps 120 s, then prints the ok rows (the wrapper's
                --timeout is expected to kill it first)
  unstable      tg samples with stddev/mean ~0.49, above the 0.20 gate
  ngl-mismatch  both rows report n_gpu_layers 999, not the requested value
  offload-log   ok rows plus a SIMULATED stderr load-log line carrying
                offload evidence; the line format is a placeholder for the
                parser and has NOT been verified against a real llama.cpp
                load log — it only exercises the parsing path.

Usage:
    python mock_llama_bench.py --scenario ok|missing-fields|empty|fail|timeout|unstable|ngl-mismatch|offload-log
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

SCENARIO_FILES = {
    "ok": "llama-bench-ok.json",
    "missing-fields": "llama-bench-missing-fields.json",
    "unstable": "llama-bench-unstable.json",
    "ngl-mismatch": "llama-bench-ngl-mismatch.json",
    "offload-log": "llama-bench-ok.json",
    "timeout": "llama-bench-ok.json",
}

# Simulated stderr load-log line for the offload-log scenario. The wording
# is a placeholder: it exercises the wrapper's offload parser, but this
# exact line has NOT been observed in a real llama.cpp load log.
SIMULATED_OFFLOAD_LINE = (
    "llama_model_load: offloaded 28/28 layers to GPU "
    "(SIMULATED line; format not verified against real llama.cpp logs)")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mock llama-bench")
    ap.add_argument("--scenario", default="ok", choices=tuple(
        ["fail", "empty"] + sorted(SCENARIO_FILES)))
    ap.add_argument("--model-size", type=int, default=None,
                    help="override model_size in the canned output")
    ap.add_argument("--model-filename", default=None,
                    help="override model_filename in the canned output")
    ap.add_argument("--sleep", type=float, default=0,
                    help="seconds to sleep before printing (timeout tests)")
    ap.add_argument("--stderr-line", action="append", default=[],
                    help="extra line to print to stderr (repeatable)")
    args, _unknown = ap.parse_known_args(argv)  # ignore the wrapper's frozen args

    if args.scenario == "fail":
        print("mock llama-bench: simulated engine failure", file=sys.stderr)
        return 3
    if args.scenario == "empty":
        return 0
    if args.scenario == "timeout":
        # Sleep far longer than any test timeout so the wrapper's
        # --timeout kills this process first.
        time.sleep(120)
    if args.sleep:
        time.sleep(args.sleep)
    name = SCENARIO_FILES[args.scenario]
    with open(os.path.join(HERE, "fixtures", name)) as f:
        rows = json.load(f)
    for row in rows:
        if args.model_size is not None:
            row["model_size"] = args.model_size
        if args.model_filename is not None:
            row["model_filename"] = args.model_filename
    for line in args.stderr_line:
        print(line, file=sys.stderr)
    if args.scenario == "offload-log":
        print(SIMULATED_OFFLOAD_LINE, file=sys.stderr)
    sys.stdout.write(json.dumps(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
