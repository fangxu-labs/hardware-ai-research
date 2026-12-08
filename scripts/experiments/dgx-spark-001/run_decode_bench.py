#!/usr/bin/env python3
"""Retired EXP-001 prototype. Historical implementation: b744ab52c8c581333f0cfbe101246f66b28bc3fb.
No device commands, model loading, or file writes are permitted until a corrected protocol is reviewed.
"""
import sys
def main():
    print("BLOCKED: EXP-001 protocol revision required (GGUF / GPU offload / metric semantics). See docs/research/experiment-dgx-spark-001.md.", file=sys.stderr)
    return 2
if __name__ == "__main__":
    raise SystemExit(main())
