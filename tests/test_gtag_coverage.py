"""GA4 coverage — every built public HTML page carries the gtag loader once, guarded against localhost.

Run after scripts/build.py: python3 -m unittest tests.test_gtag_coverage (or discover tests/).
404.html is excluded on purpose: it is a hand-written noindex error page, not a built public page.
"""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GA_ID = "G-XG4BH800J0"
EXCLUDE = {"404.html"}


def public_pages():
    out = []
    for p in sorted(REPO.rglob("*.html")):
        rel = p.relative_to(REPO)
        if rel.parts[0] in ("vendor", ".git") or rel.as_posix() in EXCLUDE:
            continue
        out.append(p)
    return out


class GtagCoverage(unittest.TestCase):
    def test_there_are_public_pages(self):
        self.assertGreaterEqual(len(public_pages()), 50)

    def test_every_public_page_has_the_loader_config_guard_and_id_once(self):
        for p in public_pages():
            html = p.read_text(encoding="utf-8")
            rel = p.relative_to(REPO).as_posix()
            with self.subTest(page=rel):
                self.assertEqual(html.count(GA_ID), 1, f"{rel}: measurement ID must appear exactly once")
                self.assertIn("googletagmanager.com/gtag/js?id='+id", html, f"{rel}: gtag loader missing")
                self.assertIn("gtag('config',id)", html, f"{rel}: gtag config call missing")
                self.assertRegex(html, r"test\(location\.hostname\)\)return;", f"{rel}: localhost guard missing")
                self.assertRegex(html, r"localhost\|127\\\.0\\\.0\\\.1", f"{rel}: localhost/127.0.0.1 pattern missing")

    def test_guard_runs_before_loader_is_injected(self):
        html = (REPO / "index.html").read_text(encoding="utf-8")
        guard = html.index("location.hostname")
        loader = html.index("googletagmanager.com/gtag/js")
        self.assertLess(guard, loader)
        self.assertEqual(len(re.findall(r"<script async", html)), 0, "loader must be injected by script, not a static async tag")


if __name__ == "__main__":
    unittest.main()
