"""GEO — llms.txt exists and lists the public pages; JSON-LD on home (VideoGame) and posts (Article).

No store links, prices, release dates or ratings before the store launch.
"""
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = "https://duskblocks.ipe.rest"
FORBIDDEN = re.compile(r"apps\.apple\.com|itunes\.apple|aggregateRating|\"offers\"|\"price\"|releaseDate", re.I)
# llms.txt 금지어(대소문자 무시): 가격 숫자($·₩·€·£·¥·USD·KRW·EUR 뒤 숫자) · price·가격 · release date·releaseDate·출시일 ·
# app store·apps.apple.com·play.google.com·testflight.apple.com · rating·평점·★
LLMS_FORBIDDEN = re.compile(
    r"(?:[$₩€£¥]|USD|KRW|EUR)\s?\d"
    r"|\d[\d,.]*\s?(?:usd|krw|eur|dollars?|euros?|달러|원)"
    r"|\bprices?\b|\bpricing\b|가격"
    r"|release\s*date|releasedate|출시일"
    r"|app\s*store|apps\.apple\.com|play\.google\.com|google\s*play|testflight\.apple\.com|itunes\.apple"
    r"|\bratings?\b|평점|★",
    re.I,
)


def jsonld_blocks(html):
    return [json.loads(m) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]


class Geo(unittest.TestCase):
    def test_llms_txt_exists_and_lists_home_and_journal(self):
        text = (REPO / "llms.txt").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Dusk Blocks"))
        self.assertIn(f"]({SITE}/)", text)
        self.assertIn(f"]({SITE}/ko/)", text)
        self.assertIn(f"]({SITE}/journal/)", text)
        self.assertIn(f"]({SITE}/privacy/)", text)

    def test_llms_txt_has_no_store_or_price_or_release_claims(self):
        text = (REPO / "llms.txt").read_text(encoding="utf-8")
        self.assertIsNone(FORBIDDEN.search(text))
        hit = LLMS_FORBIDDEN.search(text)
        self.assertIsNone(hit, f"forbidden claim in llms.txt: {hit and hit.group(0)}")
        self.assertNotIn("App Store", text)

    def test_llms_forbidden_word_boundaries_and_currency_forms(self):
        for ok in ("operating system", "generating", "priceless", "decorating"):
            with self.subTest(text=ok):
                self.assertIsNone(LLMS_FORBIDDEN.search(ok))
        for bad in ("4.99 USD", "1,200원", "9달러", "Google Play", "price", "rating", "가격", "$4"):
            with self.subTest(text=bad):
                self.assertIsNotNone(LLMS_FORBIDDEN.search(bad))

    def test_llms_forbidden_pattern_catches_each_claim_kind(self):
        for bad in ["$4.99", "₩1,200", "€3", "USD 9", "price: free", "Price", "가격 정보", "Release Date: soon",
                    "releaseDate", "출시일 미정", "App Store", "apps.apple.com/app/x", "play.google.com/store",
                    "testflight.apple.com/join/x", "Rating 5", "평점 4.8", "★★★★★"]:
            with self.subTest(text=bad):
                self.assertIsNotNone(LLMS_FORBIDDEN.search(bad))
        self.assertIsNone(LLMS_FORBIDDEN.search("It is not released yet; made by ipe()."))

    def test_home_pages_have_videogame_jsonld_without_offers(self):
        for home in [REPO / "index.html"] + [REPO / l / "index.html" for l in ("ko", "ja", "de", "tr")]:
            blocks = jsonld_blocks(home.read_text(encoding="utf-8"))
            vg = [b for b in blocks if b.get("@type") == "VideoGame"]
            with self.subTest(page=home.relative_to(REPO).as_posix()):
                self.assertEqual(len(vg), 1)
                self.assertEqual(vg[0]["name"], "Dusk Blocks")
                self.assertNotIn("offers", vg[0])
                self.assertNotIn("datePublished", vg[0])
                self.assertIsNone(FORBIDDEN.search(json.dumps(vg[0])))

    def test_journal_posts_have_article_jsonld(self):
        posts = sorted((REPO / "journal").glob("*/index.html"))
        self.assertTrue(posts)
        for p in posts:
            arts = [b for b in jsonld_blocks(p.read_text(encoding="utf-8")) if b.get("@type") == "Article"]
            with self.subTest(page=p.relative_to(REPO).as_posix()):
                self.assertEqual(len(arts), 1)
                self.assertTrue(arts[0]["headline"])
                self.assertTrue(arts[0]["datePublished"])


class GeoWiring(unittest.TestCase):
    """geo.json + robots.txt — 킷 v0.10.0 geo 모듈과 정합(GEO 점검 geocheck 가 통과하는 토대)."""

    def setUp(self):
        import sys
        sys.path.insert(0, str(REPO / "vendor"))
        from ipe_web_kit import geo, languages
        self.geo, self.languages = geo, languages
        self.cfg = json.loads((REPO / "geo.json").read_text(encoding="utf-8"))

    def test_geo_json_matches_site_and_languages(self):
        self.assertEqual(self.cfg["host"], (REPO / "CNAME").read_text(encoding="utf-8").strip())
        self.assertEqual(self.cfg["langs"], list(self.languages.SUPPORTED))

    def test_repo_robots_matches_kit_render(self):
        want = self.geo.render_robots(self.cfg)
        self.assertEqual((REPO / "robots.txt").read_text(encoding="utf-8"), want)
        self.assertEqual(self.geo.check_robots(self.cfg, (REPO / "robots.txt").read_text(encoding="utf-8")), [])

    def test_robots_allows_all_ai_bots_and_lists_sitemap(self):
        text = (REPO / "robots.txt").read_text(encoding="utf-8")
        for bot in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot"):
            self.assertIn(f"User-agent: {bot}", text)
        self.assertIn(f"Sitemap: {SITE}/sitemap.xml", text)
        self.assertNotIn("Disallow: /", text)


if __name__ == "__main__":
    unittest.main()
