"""Tests for the browser calculators (MUSE-002).

Run: python -m unittest discover -s tools -v
Requires Node.js (node >= 18) for the JS consistency check.

The browser implementation lives at docs/tools/browser/capacity.js
(served by the MkDocs site at tools/browser/capacity.html) and the
shared cases at tools/browser/consistency.json, generated from the
Python implementation by tools/browser/generate_consistency.py.
"""

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BROWSER_DIR = ROOT / "docs" / "tools" / "browser"


class TestBrowserConsistency(unittest.TestCase):
    def test_consistency_json_is_fresh(self):
        """The checked-in shared cases must match a fresh generation.

        If a formula changed, regenerate with
        ``python tools/browser/generate_consistency.py`` and commit
        the result; a stale file means Python and JS are being
        compared against different expectations.
        """
        sys.path.insert(0, str(HERE / "browser"))
        try:
            import generate_consistency as gen  # noqa: WPS433 - test import
            fresh = gen.build()
        finally:
            sys.path.pop(0)
        checked_in = json.loads(
            (HERE / "browser" / "consistency.json").read_text(
                encoding="utf-8"))
        self.assertEqual(checked_in, fresh)

    @unittest.skipUnless(shutil.which("node"), "node is required")
    def test_node_consistency_passes(self):
        r = subprocess.run(
            ["node", str(HERE / "browser" / "test_consistency.js")],
            capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0,
                         f"node stdout:\n{r.stdout}\nstderr:\n{r.stderr}")
        self.assertIn("PASS", r.stdout)

    def test_browser_tool_has_no_backend_or_cdn(self):
        """The tool must work offline: no fetch/XHR, no http(s) URLs."""
        html = (BROWSER_DIR / "capacity.html").read_text(encoding="utf-8")
        js = (BROWSER_DIR / "capacity.js").read_text(encoding="utf-8")
        for name, text in [("capacity.html", html), ("capacity.js", js)]:
            self.assertNotIn("fetch(", text, name)
            self.assertNotIn("XMLHttpRequest", text, name)
            self.assertNotIn("https://", text, name)
            self.assertNotIn("http://", text, name)
        self.assertIn('src="capacity.js"', html)
        self.assertIn("HarCapacity", js)

    def test_browser_tool_is_served_by_mkdocs_build(self):
        """A plain mkdocs build must copy the tool into site/."""
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run(
                [sys.executable, "-m", "mkdocs", "build", "--strict",
                 "-d", tmp],
                cwd=ROOT, capture_output=True, text=True, timeout=180)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            built = Path(tmp) / "tools" / "browser" / "capacity.html"
            self.assertTrue(built.exists())
            self.assertIn('src="capacity.js"',
                          built.read_text(encoding="utf-8"))
            self.assertTrue(
                (Path(tmp) / "tools" / "browser" / "capacity.js").exists())


if __name__ == "__main__":
    unittest.main()
