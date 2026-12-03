"""Offline regression tests for source and generated News publication gates."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import news_preflight as news


SLUG = "2026-12-02-execution-review"
ROUTE = f"{news.REFLECTION_ROOT}{SLUG}/"
NEWS_PATH = "_news/review.md"


class NewsPreflightTests(unittest.TestCase):
    def setUp(self):
        if not shutil.which("git"):
            self.skipTest("Git is required for committed-source boundary tests")
        temp = tempfile.TemporaryDirectory(prefix="news-preflight-")
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "source"
        self.repo.mkdir()
        self.news = self.repo / NEWS_PATH
        self.news.parent.mkdir()
        self.site = Path(temp.name) / "generated"
        self.site.mkdir()
        self.git("init", "-b", "master")
        self.git("config", "user.name", "Offline News Test")
        self.git("config", "user.email", "offline@example.invalid")
        self.git("commit", "--allow-empty", "-m", "Baseline")

    def git(self, *args):
        return subprocess.run(
            ["git", "-c", f"safe.directory={self.repo.as_posix()}", *args],
            cwd=self.repo, check=True, capture_output=True, encoding="utf-8").stdout

    def write_news(self, body):
        self.news.write_text("---\nlayout: post\ninline: true\n---\n\n" + body,
                             encoding="utf-8", newline="\n")

    def write_reflection(self, front="published: true", commit=True):
        path = self.repo / "_trading_reflections" / f"{SLUG}.md"
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"---\ntitle: Reviewed Reflection\n{front}\n---\n\nPublic body.\n",
                        encoding="utf-8", newline="\n")
        if commit:
            self.git("add", "--", path.relative_to(self.repo).as_posix())
            self.git("commit", "-m", "Reflection fixture")
        return path

    def check(self, **kwargs):
        return news.check_news_links(self.repo, [NEWS_PATH], **kwargs)

    def test_markdown_html_reference_and_autolink_syntax_are_extracted(self):
        text = (
            '[ordinary](/one/ "Title") ![picture](/asset.png)\n'
            '[angle](</two/>)\n[reference][r]\n[r]: /three/ "Title"\n'
            '<a href="/four/?a=1&amp;b=2">HTML</a><img src="/five.png">\n'
            '<https://external.invalid/article>\n'
            'https://rexy.levyquant.ai/bare/\n')
        self.assertEqual(news.link_targets(text), {
            "/one/", "/asset.png", "/two/", "/three/", "/four/?a=1&b=2",
            "/five.png", "https://external.invalid/article",
            "https://rexy.levyquant.ai/bare/"})

    def test_same_site_absolute_links_fail_in_every_supported_form(self):
        forms = [
            "[article]({url})", '<a href="{url}">article</a>',
            "[article][r]\n[r]: {url}", "<{url}>", "{url}"]
        for host in ["rexy.levyquant.ai", "rexmiao.github.io", "REXY.LEVYQUANT.AI"]:
            for scheme in ["https://", "http://", "//"]:
                for form in forms:
                    with self.subTest(host=host, scheme=scheme, form=form):
                        self.write_news(form.format(url=scheme + host + ROUTE))
                        with self.assertRaisesRegex(ValueError, "root-relative News link"):
                            self.check(planned_routes=[ROUTE])

    def test_new_planned_reflection_passes_without_existing_file_or_git_read(self):
        self.write_news(f"[New article]({ROUTE})")
        with mock.patch.object(news.subprocess, "run", side_effect=AssertionError("Unexpected Git read")):
            result = self.check(planned_routes=[ROUTE])
        self.assertEqual(result, {"news_files": 1, "internal_links": 1})
        self.assertFalse((self.repo / "_trading_reflections").exists())

    def test_literal_liquid_relative_url_links_resolve_in_markdown_and_html(self):
        for quote in ["'", '"']:
            expression = "{{ " + quote + ROUTE + quote + " | relative_url }}"
            with self.subTest(quote=quote):
                self.write_news(f'[Article]({expression})\n<a href="{expression}">Article</a>')
                self.assertEqual(self.check(planned_routes=[ROUTE]),
                                 {"news_files": 1, "internal_links": 1})
                output = self.site / ROUTE.lstrip("/") / "index.html"
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text("<title>Article</title>", encoding="utf-8")
                self.assertEqual(self.check(planned_routes=[ROUTE], site_dir=self.site)["internal_links"], 1)

    def test_missing_untracked_and_staged_only_reflections_are_not_public(self):
        self.write_news(f"[Article]({ROUTE})")
        with self.assertRaisesRegex(ValueError, "neither planned nor published"):
            self.check()
        path = self.write_reflection(commit=False)
        with self.assertRaisesRegex(ValueError, "neither planned nor published"):
            self.check()
        self.git("add", "--", path.relative_to(self.repo).as_posix())
        with self.assertRaisesRegex(ValueError, "neither planned nor published"):
            self.check()

    def test_published_head_is_used_instead_of_unrelated_worktree_edits(self):
        self.write_news(f"[Article]({ROUTE}?lang=zh#capital-bases)")
        path = self.write_reflection()
        path.write_text("---\npublished: false\n---\nUncommitted replacement.", encoding="utf-8")
        self.assertEqual(self.check()["internal_links"], 1)

    def test_unpublished_or_custom_permalink_head_does_not_establish_route(self):
        self.write_news(f"[Article]({ROUTE})")
        for front in ["published: false", "published: false # private", "published : false",
                      '"published": false', "'published': false", "permalink: /different-route/",
                      '"permalink": /different-route/', "'permalink': /different-route/"]:
            with self.subTest(front=front):
                self.write_reflection(front=front)
                self.write_reflection(front="published: true", commit=False)
                with self.assertRaisesRegex(ValueError, "neither planned nor published"):
                    self.check()

    def test_query_fragment_and_external_links_preserve_normal_behavior(self):
        self.write_reflection()
        self.write_news(
            f"[Article]({ROUTE}?lang=zh#capital-bases)\n"
            "[External](https://research.levyquant.ai/?note=credit)\n"
            "[Other](//external.invalid/note/)\n"
            "[Mail](mailto:hello@example.invalid) [Section](#details)")
        self.assertEqual(self.check(), {"news_files": 1, "internal_links": 1})

    def test_noncanonical_and_misspelled_reflection_routes_fail(self):
        targets = [
            ROUTE.rstrip("/"), ROUTE + "extra/", ROUTE.replace("review/", "reveiw/"),
            "/projects/trading-reflections/../outside/", "/%2e%2e/private/",
            "/projects/%2E/trading-reflections/", "/projects/%5cprivate/",
            "/%2fexternal.invalid/article/", "/projects\\private/", "projects/article/"]
        for target in targets:
            with self.subTest(target=target):
                self.write_news(f"[Article]({target})")
                with self.assertRaises(ValueError):
                    self.check(planned_routes=[ROUTE])

    def test_generated_target_must_exist_and_be_nonempty_even_for_known_source(self):
        self.write_reflection()
        self.write_news(f"[Article]({ROUTE}?lang=zh#capital)")
        with self.assertRaisesRegex(ValueError, "missing generated News target"):
            self.check(site_dir=self.site)
        output = self.site / ROUTE.lstrip("/") / "index.html"
        output.parent.mkdir(parents=True)
        output.touch()
        with self.assertRaisesRegex(ValueError, "missing generated News target"):
            self.check(site_dir=self.site)
        output.write_text("<!doctype html><title>Reviewed article</title>", encoding="utf-8")
        self.assertEqual(self.check(site_dir=self.site)["internal_links"], 1)

    def test_generated_generic_internal_target_and_selected_news_scope(self):
        self.write_news("[Projects](/projects/) [Portrait](/assets/portrait.webp)")
        projects = self.site / "projects" / "index.html"
        projects.parent.mkdir()
        projects.write_text("<title>Projects</title>", encoding="utf-8")
        asset = self.site / "assets" / "portrait.webp"
        asset.parent.mkdir()
        asset.write_bytes(b"nonempty fixture")
        other = self.news.with_name("other.md")
        other.write_text("[Missing](/projects/trading-reflections/2099-01-01-missing/)", encoding="utf-8")
        self.assertEqual(self.check(site_dir=self.site), {"news_files": 1, "internal_links": 2})
        with self.assertRaisesRegex(ValueError, "neither planned nor published"):
            news.check_news_links(self.repo, site_dir=self.site)


if __name__ == "__main__":
    unittest.main()
