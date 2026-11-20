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
        self.assertNotIn("App Store", text)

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


if __name__ == "__main__":
    unittest.main()
