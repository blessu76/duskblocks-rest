"""GA4 coverage — every built public HTML page carries the gtag loader once, allowed only on the production host.

Run after scripts/build.py: python3 -m unittest tests.test_gtag_coverage (or discover tests/).
404.html is excluded on purpose: it is a hand-written noindex error page, not a built public page.
"""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GA_ID = "G-XG4BH800J0"
GA_HOST = "duskblocks.ipe.rest"
GUARD = f"location.hostname!=='{GA_HOST}')return;"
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
                self.assertIn(GUARD, html, f"{rel}: production-host allowlist guard missing")
                self.assertEqual(html.count("location.hostname"), 1, f"{rel}: exactly one hostname guard")

    def test_guard_runs_before_loader_is_injected(self):
        html = (REPO / "index.html").read_text(encoding="utf-8")
        guard = html.index("location.hostname")
        loader = html.index("googletagmanager.com/gtag/js")
        self.assertLess(guard, loader)
        self.assertEqual(len(re.findall(r"<script async", html)), 0, "loader must be injected by script, not a static async tag")

    def test_production_host_matches_cname(self):
        cname = (REPO / "CNAME").read_text(encoding="utf-8").strip()
        self.assertEqual(cname, GA_HOST)
        build = (REPO / "scripts" / "build.py").read_text(encoding="utf-8")
        self.assertIn(f'GA_HOST = "{GA_HOST}"', build)

    def test_root_page_loader_is_after_language_redirect_and_skips_redirecting_visitors(self):
        html = (REPO / "index.html").read_text(encoding="utf-8")
        lang = html.index('src="/assets/ipe-lang.js')
        self.assertIn("data-redirect", html[lang:lang + 120], "ipe-lang.js must carry data-redirect on the root page")
        loader = html.index("googletagmanager.com/gtag/js")
        self.assertLess(lang, loader, "gtag snippet must come after ipe-lang.js on the root page")
        skip = html.index("window.IpeLang")
        self.assertLess(lang, skip)
        self.assertLess(skip, loader)
        snippet = html[html.rindex("<script>(function(){if(location.hostname", 0, loader):loader]
        for needle in ("script[data-redirect]", "L.stored()", "L.pick(", "cur.lang===want",
                       "sel.options[i].value)return;", "navigator.userAgent"):
            self.assertIn(needle, snippet, f"redirect skip condition missing: {needle}")

    def test_root_redirect_check_runs_on_domcontentloaded_not_at_parse_time(self):
        # 인라인 스크립트는 defer 가 듣지 않는다 — 판단은 DOMContentLoaded 리스너 안에서만 돈다(defer 스크립트 실행 뒤).
        html = (REPO / "index.html").read_text(encoding="utf-8")
        loader = html.index("googletagmanager.com/gtag/js")
        snippet = html[html.rindex("<script>(function(){if(location.hostname", 0, loader):loader]
        listener = snippet.index("addEventListener('DOMContentLoaded'")
        self.assertLess(listener, snippet.index("window.IpeLang"), "redirect check must be inside the DOMContentLoaded listener")
        self.assertLess(listener, snippet.index("script[data-redirect]"))
        self.assertLess(listener, loader)

    def test_no_inline_defer_script_anywhere(self):
        # defer 는 src 있는 외부 스크립트에만 효과가 있다. src 없는 <script defer> 는 생성 HTML 어디에도 없어야 한다.
        pat = re.compile(r"<script\b(?![^>]*\bsrc=)[^>]*\bdefer\b[^>]*>", re.I)
        for p in public_pages():
            html = p.read_text(encoding="utf-8")
            with self.subTest(page=p.relative_to(REPO).as_posix()):
                self.assertIsNone(pat.search(html), "inline <script defer> has no effect; wrap in DOMContentLoaded instead")

    def test_bot_pattern_matches_ipe_lang_js(self):
        build = (REPO / "scripts" / "build.py").read_text(encoding="utf-8")
        m = re.search(r'^GA_BOT = "([^"]+)"$', build, re.M)
        self.assertIsNotNone(m)
        lang_js = (REPO / "assets" / "ipe-lang.js").read_text(encoding="utf-8")
        self.assertIn(f"var BOT = /{m.group(1)}/i;", lang_js)

    def test_non_root_pages_load_gtag_inline_without_redirect_check(self):
        for p in public_pages():
            html = p.read_text(encoding="utf-8")
            if "data-redirect" in html:
                continue
            with self.subTest(page=p.relative_to(REPO).as_posix()):
                self.assertNotIn("IpeLang", html)


if __name__ == "__main__":
    unittest.main()
