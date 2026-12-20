import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "vendor"))
import journal_md  # noqa: E402
from ipe_web_kit import languages  # noqa: E402

# 킷이 정한 12개 언어 — 저널 글의 언어판은 이 목록의 부분집합이어야 한다.
LANGS = set(languages.SUPPORTED)

# 글 본문의 내부 저널 링크(예: /journal/slug/ · /ko/journal/slug/ · /ja/journal/slug/)를 잡는다.
# 경로 앞 언어 조각은 지원 언어일 때만 인정한다 — 모르는 언어(/xx/journal/…)는 목록에 없는 글로 취급돼 걸린다.
def journal_link_re():
    known = "|".join(re.escape(l) for l in languages.SUPPORTED)
    return re.compile(r"\]\(/(?:(?:" + known + r")/)?journal/([^/)]+)/\)")


class Md(unittest.TestCase):
    def test_front_matter_and_render(self):
        meta, body = journal_md.parse('---\ntitle: "A"\ndate: 2026-11-13\n---\n\n## H\n\ntext **b** `c`\n\n- x\n- y\n')
        self.assertEqual((meta["title"], meta["date"]), ("A", "2026-11-13"))
        out = journal_md.render(body)
        self.assertIn("<h2>H</h2>", out)
        self.assertIn("<strong>b</strong>", out)
        self.assertIn("<ul><li>x</li><li>y</li></ul>", out)

    def test_escapes_html(self):
        self.assertIn("&lt;script&gt;", journal_md.inline("<script>"))


class Posts(unittest.TestCase):
    def test_every_post_has_en_and_ko_with_matching_slug(self):
        posts = journal_md.load_posts(str(REPO))
        self.assertTrue(posts)
        for slug, v in posts.items():
            self.assertIn("en", v, slug)
            self.assertIn("ko", v, slug)
            self.assertTrue(set(v) <= LANGS, f"{slug}: 지원하지 않는 언어판 {sorted(set(v) - LANGS)}")
            for lang, (m, _) in v.items():
                self.assertEqual(m["slug"], slug)
                self.assertEqual(m["lang"], lang)
                self.assertTrue(m["title"] and m["description"] and m["date"])

    def test_internal_links_point_to_existing_posts(self):
        posts = journal_md.load_posts(str(REPO))
        rx = journal_link_re()
        for slug, v in posts.items():
            for lang, (_, body) in v.items():
                for target in rx.findall(body):
                    self.assertIn(target, posts, f"{slug}/{lang} → /journal/{target}/")


class PostRules(unittest.TestCase):
    """en·ko 필수 + 지원 언어만 + 내부 링크 검사 규칙을 임시 글 폴더로 확인한다(실제 글은 건드리지 않는다)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def make_post(self, slug, files):
        d = self.tmp / "content" / "journal" / slug
        d.mkdir(parents=True)
        for lang, text in files.items():
            (d / f"{lang}.md").write_text(text, encoding="utf-8")

    def post(self, slug, lang):
        return (f'---\ntitle: "{lang} title"\ndescription: "{lang} desc"\n'
                f'date: 2026-12-12\nlang: {lang}\nslug: {slug}\n---\n\nbody\n')

    def reviewed(self, slug, lang):
        return (f'---\ntitle: "{lang} title"\ndescription: "{lang} desc"\n'
                f'date: 2026-12-12\nlang: {lang}\nslug: {slug}\ncopy_review: iris 2026-12-12\n---\n\nbody\n')

    def load(self):
        return journal_md.load_posts(str(self.tmp))

    def lang_check_ok(self, posts, slug):
        """실제 시험(test_every_post_has_en_and_ko_with_matching_slug)과 같은 규칙 — 통과하면 True."""
        v = posts.get(slug, {})
        return "en" in v and "ko" in v and set(v) <= LANGS

    def test_reviewed_translations_pass(self):
        self.make_post("a", {"en": self.post("a", "en"), "ko": self.post("a", "ko"),
                             "ja": self.reviewed("a", "ja")})
        posts = self.load()
        self.assertEqual(set(posts["a"]), {"en", "ko", "ja"})
        self.assertTrue(self.lang_check_ok(posts, "a"))

    def test_all_supported_translations_pass(self):
        files = {l: (self.post("a", l) if l in ("en", "ko") else self.reviewed("a", l))
                 for l in languages.SUPPORTED}
        self.make_post("a", files)
        posts = self.load()
        self.assertEqual(set(posts["a"]), LANGS)
        self.assertTrue(self.lang_check_ok(posts, "a"))

    def test_missing_en_fails(self):
        self.make_post("a", {"ko": self.post("a", "ko")})
        self.assertFalse(self.lang_check_ok(self.load(), "a"))

    def test_missing_ko_fails(self):
        self.make_post("a", {"en": self.post("a", "en")})
        self.assertFalse(self.lang_check_ok(self.load(), "a"))

    def test_unknown_language_fails(self):
        # 지원 목록에 없는 언어판이 글에 섞이면(검수 표시가 있어도) 규칙에 어긋나 실패해야 한다
        self.make_post("a", {"en": self.post("a", "en"), "ko": self.post("a", "ko"),
                             "xx": self.reviewed("a", "xx")})
        posts = self.load()
        self.assertIn("xx", posts["a"])
        self.assertFalse(self.lang_check_ok(posts, "a"))

    def test_unreviewed_translation_is_dropped(self):
        self.make_post("a", {"en": self.post("a", "en"), "ko": self.post("a", "ko"),
                             "ja": self.post("a", "ja")})
        self.assertEqual(set(self.load()["a"]), {"en", "ko"})

    def test_internal_link_accepts_supported_language_paths(self):
        rx = journal_link_re()
        for path, slug in (("/journal/other/", "other"), ("/ko/journal/other/", "other"),
                           ("/ja/journal/other/", "other"), ("/zh-Hant/journal/other/", "other")):
            body = f"[읽기 →]({path})"
            self.assertEqual(rx.findall(body), [slug], path)

    def test_internal_link_rejects_unknown_language_path(self):
        # 모르는 언어 경로는 링크로 인식되지 않아(잡히지 않아) 검사에서 빠진다 → 통과로 오인하지 않는다
        self.assertEqual(journal_link_re().findall("[읽기 →](/xx/journal/other/)"), [])

    def test_internal_link_matches_real_posts_only(self):
        self.make_post("real", {"en": self.post("real", "en"), "ko": self.post("real", "ko")})
        other = self.tmp / "content" / "journal" / "linking"
        other.mkdir(parents=True)
        (other / "en.md").write_text(
            self.post("linking", "en").replace("body", "[가기 →](/ko/journal/missing/)"), encoding="utf-8")
        (other / "ko.md").write_text(self.post("linking", "ko"), encoding="utf-8")
        posts = self.load()
        rx = journal_link_re()
        found = [t for slug, v in posts.items() for _, (_, body) in v.items() for t in rx.findall(body)]
        self.assertIn("missing", found)
        self.assertNotIn("missing", posts)


if __name__ == "__main__":
    unittest.main()
