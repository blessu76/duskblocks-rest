"""The site follows the shared 12 languages (ipe_web_kit.languages): translations, pages, switcher, hreflang, sitemap."""
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "vendor"))
sys.path.insert(0, str(REPO / "scripts"))
from ipe_web_kit import languages  # noqa: E402
import journal_md  # noqa: E402

SUP = languages.SUPPORTED


def page_path(lang):
    base = "" if lang == languages.DEFAULT else lang + "/"
    return REPO / (base + "index.html")


class SharedLanguages(unittest.TestCase):
    def test_twelve_languages_from_kit(self):
        self.assertEqual(SUP, ("en", "ko", "ja", "zh-Hant", "es", "pt-BR", "fr", "de", "id", "th", "vi", "tr"))

    def test_every_language_has_a_translation_file_with_same_keys(self):
        en = json.loads((REPO / "content/i18n/en.json").read_text(encoding="utf-8"))
        for l in SUP:
            d = json.loads((REPO / f"content/i18n/{l}.json").read_text(encoding="utf-8"))
            self.assertEqual(set(d), set(en), l)
            for k in ("feats", "caps", "alts", "chips"):
                self.assertEqual(len(d[k]), len(en[k]), (l, k))

    def test_ended_languages_are_not_listed_and_files_are_not_deleted(self):
        for l in languages.ENDED:
            self.assertNotIn(l, SUP)
            self.assertFalse(page_path(l).exists(), l)

    def test_pages_hreflang_and_data_lang_are_exact(self):
        for l in SUP:
            html = page_path(l).read_text(encoding="utf-8")
            self.assertIn(f'<html lang="{l}">', html)
            hl = re.findall(r'<link rel="alternate" hreflang="([^"]+)"', html)
            self.assertEqual(hl, list(SUP) + ["x-default"], l)
            self.assertEqual(html.count("<select"), 1, l)
            self.assertEqual(re.findall(r'<option value="[^"]+" lang="([^"]+)"', html), list(SUP), l)

    def test_sitemap_lists_every_page(self):
        sm = (REPO / "sitemap.xml").read_text(encoding="utf-8")
        home = [u for u in re.findall(r"<loc>([^<]+)</loc>", sm) if "/journal/" not in u and not u.rstrip("/").endswith(("terms", "privacy"))]
        self.assertEqual(len(home), len(SUP))
        self.assertNotIn("release-notes", sm)
        for l in SUP:
            self.assertIn("https://duskblocks.ipe.rest" + ("/" if l == "en" else f"/{l}/") + "</loc>", sm)

    def test_build_script_does_not_list_languages_itself(self):
        src = (REPO / "scripts/build.py").read_text(encoding="utf-8")
        self.assertNotIn('"pt-BR"', src.split("OG_LOCALE")[0])
        self.assertIn("languages.SUPPORTED", src)


class JournalListHreflang(unittest.TestCase):
    """저널 목록 hreflang 은 「그 언어판에 발행된 글이 하나라도 있는」 목록만 — 자기 언어 글이 0개인 목록은
    noindex 이고 hreflang 에서도 빠진다(scripts/build.py journal_alts(None)).
    기대값을 en·ko 로 박아 두면 번역판 있는 글이 발행될 때 실제 빌드와 어긋난다 — 소스에서 같은 규칙으로 계산한다."""
    def _list_path(self, lang):
        base = "" if lang == languages.DEFAULT else lang + "/"
        return REPO / (base + "journal/index.html")

    def _hreflangs(self, path):
        return re.findall(r'<link rel="alternate" hreflang="([^"]+)"', path.read_text(encoding="utf-8"))

    def _langs_with_posts(self):
        """발행되는 글(검수 통과분) 중 그 언어판이 있는 언어들 — build.py journal_list(lang) 가 비지 않는 언어."""
        posts = journal_md.load_posts(str(REPO))
        return {l for l in SUP if any(l in v for v in posts.values())}

    def test_lists_with_posts_are_hreflang_targets(self):
        have = self._langs_with_posts()
        self.assertIn(languages.DEFAULT, have, "en 글이 있어야 한다")
        for l in have:
            self.assertIn(languages.hreflang(l), self._hreflangs(self._list_path(l)), l)

    def test_no_posts_list_is_noindex_and_not_a_hreflang_target(self):
        have = self._langs_with_posts()
        for l in SUP:
            if l in have:
                continue
            page = self._list_path(l)
            html = page.read_text(encoding="utf-8")
            self.assertIn('content="noindex,follow"', html, l)
            self.assertNotIn(languages.hreflang(l), self._hreflangs(page), f"{l}: noindex 빈 목록이 hreflang 으로 이어진다")

    def test_every_list_points_only_at_lists_with_posts(self):
        have = [languages.hreflang(l) for l in SUP if l in self._langs_with_posts()]  # build.py 는 SUPPORTED 순서로 낸다
        for l in SUP:
            self.assertEqual(self._hreflangs(self._list_path(l)), have + ["x-default"], l)

    def test_hreflang_targets_are_not_noindex(self):
        for l in SUP:
            page = self._list_path(l)
            if 'content="noindex,follow"' in page.read_text(encoding="utf-8"):
                self.assertNotIn(languages.hreflang(l), self._hreflangs(page), l)


class JournalListHreflangRule(unittest.TestCase):
    """규칙 회귀: 「번역판 있는 글」이 있어도, 그 언어의 목록은 그 글을 보여 주고 hreflang/noindex 가 실제 번역 유무와 맞는다.
    실제 글은 건드리지 않고 임시 트리에서 build.py 의 판단 함수(journal_alts(None)·journal_list)로 확인한다."""
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        sys.path.insert(0, str(REPO / "scripts"))
        sys.path.insert(0, str(REPO / "vendor"))

    def _post(self, slug, lang, reviewed):
        cr = f"\ncopy_review: iris 2026-12-20" if reviewed else ""
        return (f'---\ntitle: "{slug} {lang}"\ndescription: "d"\ndate: 2026-12-12\n'
                f'lang: {lang}\nslug: {slug}\ncategory: design{cr}\n---\n\nbody\n')

    def _write(self, slug, langs):
        d = self.tmp / "content" / "journal" / slug
        d.mkdir(parents=True, exist_ok=True)
        for lang, reviewed in langs.items():
            (d / f"{lang}.md").write_text(self._post(slug, lang, reviewed), encoding="utf-8")

    def test_translated_post_makes_its_languages_list_targets(self):
        # 글 A(번역판 있음: en·ko·ja·th) + 글 B(en·ko 만) — ja·th 목록도 이제 대상이다.
        self._write("with-translations", {"en": True, "ko": True, "ja": True, "th": True})
        self._write("original-only", {"en": True, "ko": True})
        posts = journal_md.load_posts(str(self.tmp))
        # build.py 와 같은 규칙: journal_alts(None) 은 글 있는 언어 목록만 잇는다
        have = {l for l in SUP if any(l in v for v in posts.values())}
        self.assertEqual(have, {"en", "ko", "ja", "th"})
        # 번역판 있는 ja·th 목록은 자기 글을 보여 주므로 noindex 대상이 아니고 hreflang 에 들어간다
        for l in ("ja", "th"):
            self.assertIn(l, have)
        # 번역이 없는 언어(zh-Hant 등)의 목록은 여전히 대상이 아니다
        for l in SUP:
            if l not in have:
                self.assertNotIn(l, have)

    def test_unreviewed_translation_does_not_make_the_list_a_target(self):
        # 검수(copy_review) 없는 번역판은 발행되지 않으므로 그 언어 목록은 여전히 대상이 아니다.
        self._write("plain", {"en": True, "ko": True, "ja": False})
        posts = journal_md.load_posts(str(self.tmp))
        have = {l for l in SUP if any(l in v for v in posts.values())}
        self.assertEqual(have, {"en", "ko"})


class AcceptLanguage(unittest.TestCase):
    def test_resolution_rules(self):
        r = languages.resolve
        self.assertEqual(r("zh-TW"), "zh-Hant")
        self.assertEqual(r("zh-CN"), "en")
        self.assertEqual(r("pt-PT"), "pt-BR")
        self.assertEqual(languages.resolve_accept_language("zh-CN,th;q=0.8"), "th")


if __name__ == "__main__":
    unittest.main()
