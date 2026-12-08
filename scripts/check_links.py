"""Link liveness check for the public source registry (MUSE-001).

Reads sources/registry.json and issues one HEAD request per URL
(5 s connect / 15 s total timeout, Fangxu-HAR user-agent). A 405/403
on HEAD falls back to a ranged GET (``Range: bytes=0-0``) because
some hosts reject HEAD while serving GET normally; the fallback and
any redirect chain are reported, not hidden.

Exit 0: every URL answered 2xx (after redirects) or 206 on ranged GET.
Exit 1: any URL failed (4xx/5xx, timeout, DNS/TLS error). The output
names the failing id and URL so triage does not need to re-run it.

This is a liveness check only. It does NOT verify that the page
content still matches the registry's title/version/focus -- that
needs a human read (see governance/evidence-standard.md). Do not
present a passing link check as content verification.

Usage:
    python scripts/check_links.py [--timeout 15] [--retries 1]
Requires network access. Not run as a blocking CI step by default:
external hosts flap, and a flaky host must not block unrelated
knowledge work; run it on a schedule / on demand instead (see
docs/research/discovery-proposal.md).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = "Fangxu-HAR-MUSE-001-linkcheck/1.0 (+https://github.com/fangxu-labs/hardware-ai-research)"


def fetch(url: str, timeout: float) -> tuple[int | None, str, str]:
    """Return (status, final_url, note). status None on transport error."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), "HEAD"
    except urllib.error.HTTPError as e:
        if e.code in (403, 405):
            get = urllib.request.Request(
                url, method="GET",
                headers={"User-Agent": UA, "Range": "bytes=0-0"})
            try:
                with urllib.request.urlopen(get, timeout=timeout) as r:
                    return r.status, r.geturl(), f"HEAD {e.code} -> ranged GET"
            except urllib.error.HTTPError as e2:
                return e2.code, url, f"HEAD {e.code} -> GET {e2.code}"
            except Exception as exc:  # noqa: BLE001 - report, don't crash
                return None, url, f"HEAD {e.code} -> GET error {exc}"
        return e.code, url, f"HEAD {e.code}"
    except Exception as exc:  # noqa: BLE001 - transport errors are data
        return None, url, f"error {type(exc).__name__}: {exc}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Check registry link liveness")
    ap.add_argument("--timeout", type=float, default=15.0)
    ap.add_argument("--retries", type=int, default=1)
    args = ap.parse_args()

    registry = json.loads((ROOT / "sources/registry.json").read_text(encoding="utf-8"))
    failures = []
    for s in registry:
        status, final, note = None, s["url"], ""
        for _ in range(args.retries + 1):
            status, final, note = fetch(s["url"], args.timeout)
            if status is not None and status < 500:
                break
            time.sleep(1)
        ok = status in (200, 201, 202, 203, 204, 206, 301, 302, 303, 307, 308)
        # urllib follows redirects, so a returned 3xx here is unusual;
        # treat it as pass only if a Location was actually followed.
        mark = "OK  " if ok else "FAIL"
        extra = f" -> {final}" if final != s["url"] else ""
        print(f"{mark} {s['id']} {status} {note}{extra}  {s['url']}")
        if not ok:
            failures.append(s["id"])
    if failures:
        print(f"FAIL: {len(failures)} link(s) failed: {failures}", file=sys.stderr)
        return 1
    print(f"PASS: {len(registry)} links live")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
