"""Offline X approval, publication-order and duplicate-prevention regressions."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trading_x as x
import trading_release as release


class DefaultPreferencesTests(unittest.TestCase):
    def test_only_explicit_valid_nonsecret_defaults_are_accepted(self):
        scratch = Path(__file__).resolve().parents[3] / ".work/trading-pipeline-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as folder:
            repo = Path(folder) / "source"
            repo.mkdir()
            path = repo.parent / ".work/trading-reflections/x-preferences.json"
            self.assertEqual(release.x_preferences(repo), {})
            path.parent.mkdir(parents=True)
            chosen = {"schema_version": 1, "enabled": True, "account": "Rexy69492164", "language": "en"}
            path.write_text(json.dumps(chosen), encoding="utf-8")
            self.assertEqual(release.x_preferences(repo), chosen)
            path.write_text(json.dumps(dict(chosen, enabled=False)), encoding="utf-8")
            self.assertEqual(release.x_preferences(repo), {})
            for invalid in [dict(chosen, language="invalid"), dict(chosen, token="do-not-store-secrets"), dict(chosen, enabled="yes")]:
                path.write_text(json.dumps(invalid), encoding="utf-8")
                with self.assertRaises(ValueError):
                    release.x_preferences(repo)

    def test_cli_uses_defaults_but_explicit_override_or_no_x_takes_precedence(self):
        with tempfile.TemporaryDirectory() as folder:
            for extra, expected in [([], "en"), (["--x-language", "zh"], "zh"), (["--no-x"], None)]:
                with self.subTest(extra=extra), \
                        mock.patch.object(release, "x_preferences", return_value={"account": "Rexy69492164", "language": "en"}) as preferences, \
                        mock.patch.object(release, "private_path", side_effect=lambda path, **kwargs: Path(path)), \
                        mock.patch.object(release, "create_plan", return_value={"sha256": "x", "articles": [], "assets": []}) as create, \
                        mock.patch.object(release, "save_json"), mock.patch.object(release, "emit"):
                    self.assertEqual(release.main(["plan", "--manifest", "input.json", "--out", str(Path(folder) / "plan.json"), *extra]), 0)
                    self.assertEqual(create.call_args.kwargs["x_language"], expected)
                    self.assertEqual(create.call_args.kwargs["x_account"], "Rexy69492164")
                    if extra == ["--no-x"]:
                        preferences.assert_not_called()


class DebriefTests(unittest.TestCase):
    def setUp(self):
        self.articles = [{"route": "/projects/trading-reflections/2026-11-27-note/",
                          "description": "Entry timing matters when trading 0DTE options.",
                          "description_zh": "交易零日期权时，需要重视入场时机。"}]
        self.spec = x.draft(self.articles)
        self.state = {"phase": "verified", "plan": {"articles": self.articles, "x_debrief": self.spec},
                      "http": {"success": True}, "browser": {"success": True}}
        self.client = mock.Mock()
        self.client.whoami.return_value = {"id": "7", "username": x.DEFAULT_ACCOUNT}
        self.client.create_post.return_value = {"id": "123", "text": self.spec["posts"][0]["text"]}
        self.saved = []
        self.save = lambda path, value: self.saved.append(copy.deepcopy(value))

    def publish(self):
        return x.publish(self.state, Path("private-state.json"), self.save, self.client)

    def prepare_receipt(self, *posts):
        self.state["x_debrief"] = {"sha256": x.fingerprint(self.state["plan"]["x_debrief"]),
                                   "posts": copy.deepcopy(list(posts))}

    def test_generated_copy_reuses_bilingual_descriptions_and_canonical_urls(self):
        self.assertEqual(x.SITE, "https://rexy.levyquant.ai")
        self.assertEqual(release.SITE, x.SITE)
        value = x.draft(self.articles, "both")
        self.assertEqual([p["language"] for p in value["posts"]], ["en", "zh"])
        for post in value["posts"]:
            self.assertLessEqual(x.weight(post["text"]), 280)
            self.assertTrue(post["text"].endswith(x.SITE + self.articles[0]["route"]))
        self.assertEqual(x.weight("中文"), 4)
        self.assertEqual(x.weight("abc"), 3)

    def test_canonical_url_weight_is_23_and_budget_boundary_is_enforced(self):
        route = self.articles[0]["route"]
        url = "https://rexy.levyquant.ai" + route
        self.assertEqual(x.weight(url), 23)
        self.assertEqual(x.weight("note\n" + url), 28)
        for prefix in ["a" * 256, "中" * 128]:
            spec = copy.deepcopy(self.spec)
            spec["posts"][0]["text"] = prefix + "\n" + url
            self.assertEqual(x.weight(spec["posts"][0]["text"]), 280)
            x.validate(spec, self.articles)
            spec["posts"][0]["text"] = "a" + spec["posts"][0]["text"]
            with self.assertRaisesRegex(ValueError, "280-character"):
                x.validate(spec, self.articles)
        for suffix in ["extra/", "?query=x", "#fragment"]:
            self.assertGreater(x.weight(url + suffix), 23)

    def test_old_github_host_copy_is_rejected_unchanged_before_any_x_action(self):
        legacy_url = "https://rexmiao.github.io" + self.articles[0]["route"]
        spec = copy.deepcopy(self.spec)
        spec["posts"][0]["text"] = "Historical debrief\n" + legacy_url
        self.assertEqual(x.weight(legacy_url), len(legacy_url))
        original = copy.deepcopy(spec)
        with self.assertRaisesRegex(ValueError, "canonical article URL on https://rexy.levyquant.ai"):
            x.validate(spec, self.articles)
        self.state["plan"]["x_debrief"] = spec
        with self.assertRaises(ValueError):
            self.publish()
        self.assertEqual(spec, original)
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])

    def test_only_explicit_long_format_accepts_full_copy_without_rewriting(self):
        spec = copy.deepcopy(self.spec)
        post = spec["posts"][0]
        post["text"] = "中" * 200 + "\n" + x.SITE + self.articles[0]["route"]
        for value in [None, "standard"]:
            candidate = copy.deepcopy(spec)
            if value is not None:
                candidate["posts"][0]["post_format"] = value
            with self.assertRaisesRegex(ValueError, "280-character"):
                x.validate(candidate, self.articles)
        post["post_format"] = "long"
        original = copy.deepcopy(spec)
        self.assertEqual(x.validate(spec, self.articles), original)
        self.assertEqual(spec, original)
        self.client.assert_not_called()

    def test_long_budget_boundary_and_invalid_formats_are_rejected(self):
        spec = copy.deepcopy(self.spec)
        post = spec["posts"][0]
        post.update(post_format="long", text="a" * 24976 + "\n" + x.SITE + self.articles[0]["route"])
        self.assertEqual(x.weight(post["text"]), 25000)
        x.validate(spec, self.articles)
        post["text"] = "a" + post["text"]
        with self.assertRaisesRegex(ValueError, "25000-character"):
            x.validate(spec, self.articles)
        for value in [None, "Long", "thread", True, []]:
            post["post_format"] = value
            with self.assertRaisesRegex(ValueError, "post_format"):
                x.validate(spec, self.articles)

    def test_long_copy_is_shortened_without_another_url_or_claim(self):
        for language in ["en", "zh"]:
            article = dict(self.articles[0], description="words " * 300, description_zh="入场时机" * 200)
            text = x.draft([article], language)["posts"][0]["text"]
            self.assertLessEqual(x.weight(text), 280)
            self.assertIn("…\nhttps://", text)

    def test_other_links_wrong_routes_duplicate_copy_and_overbudget_rejected(self):
        for edit in [lambda s: s["posts"].append(copy.deepcopy(s["posts"][0])),
                     lambda s: s["posts"][0].update(route="/other/"),
                     lambda s: s["posts"][0].update(text="https://evil.example/\n" + s["posts"][0]["text"]),
                     lambda s: s["posts"][0].update(text="a" * 281 + "\n" + x.SITE + self.articles[0]["route"]),
                     lambda s: s.update(account="bad account")]:
            spec = copy.deepcopy(self.spec)
            edit(spec)
            with self.assertRaises(ValueError):
                x.validate(spec, self.articles)

    def test_account_text_and_language_are_bound_to_approval_hash(self):
        baseline = release.payload_hash(self.state["plan"])
        for field, value in [("account", "another")]:
            spec = copy.deepcopy(self.spec)
            spec[field] = value
            self.assertNotEqual(baseline, release.payload_hash(dict(self.state["plan"], x_debrief=spec)))
        changed = copy.deepcopy(self.state["plan"])
        changed["x_debrief"]["posts"][0]["text"] = "Reviewed: " + self.spec["posts"][0]["text"]
        self.assertNotEqual(baseline, release.payload_hash(changed))

    def test_without_x_intent_never_constructs_or_calls_client(self):
        del self.state["plan"]["x_debrief"]
        with mock.patch("trading_x_client.XClient") as factory:
            self.assertEqual(self.publish(), {"status": "disabled"})
            factory.assert_not_called()
        self.client.whoami.assert_not_called()

    def test_no_post_before_all_live_checks_succeed(self):
        for field, value in [("phase", "deployed"), ("http", {"success": False}), ("browser", {"success": False})]:
            previous = self.state[field]
            self.state[field] = value
            with self.assertRaises(ValueError):
                self.publish()
            self.state[field] = previous
        self.client.create_post.assert_not_called()

    def test_verified_text_only_plan_requires_images_without_connection_or_mutation(self):
        previous = copy.deepcopy(self.state)
        with mock.patch("trading_x_client.XClient") as factory:
            result = x.publish(self.state, "private-state.json", mock.Mock(side_effect=AssertionError("must not save")))
            factory.assert_not_called()
        self.assertEqual(result, {"status": "needs_image_packet", "tool": "bin/trading_x_images.py"})
        self.assertEqual(self.state, previous)
        self.client.assert_not_called()

    def test_incomplete_or_rejected_legacy_receipts_require_images_without_retry(self):
        self.state["plan"]["x_debrief"] = x.draft(self.articles, "both")
        for items in [[], [{"status": "pending"}], [{"status": "rejected", "error": "historical error"}],
                      [{"status": "posted", "id": "123", "url": "https://x.com/Rexy69492164/status/123"}]]:
            with self.subTest(items=items):
                self.prepare_receipt(*items)
                previous = copy.deepcopy(self.state)
                self.assertEqual(self.publish()["status"], "needs_image_packet")
                self.assertEqual(self.state, previous)
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])

    def test_completed_legacy_receipt_returns_urls_offline_and_resume_skips(self):
        url = "https://x.com/Rexy69492164/status/123"
        self.prepare_receipt({"status": "posted", "id": "123", "url": url})
        previous = copy.deepcopy(self.state)
        with mock.patch("trading_x_client.XClient") as factory:
            for _ in range(2):
                self.assertEqual(self.publish(), {"status": "posted", "urls": [url]})
            factory.assert_not_called()
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.state, previous)
        self.assertEqual(self.saved, [])

    def test_legacy_uncertain_receipts_always_require_reconciliation_without_retry(self):
        for status in ["sending", "unknown"]:
            with self.subTest(status=status):
                self.prepare_receipt({"status": status, "author_id": "7"})
                previous = copy.deepcopy(self.state)
                for _ in range(2):
                    self.assertEqual(self.publish(), {"status": "needs_reconciliation", "post_index": 0})
                self.assertEqual(self.state, previous)
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])

    def test_later_uncertain_receipt_is_not_hidden_by_an_earlier_pending_post(self):
        self.state["plan"]["x_debrief"] = x.draft(self.articles, "both")
        self.prepare_receipt({"status": "pending"}, {"status": "unknown", "author_id": "7"})
        self.assertEqual(self.publish(), {"status": "needs_reconciliation", "post_index": 1})
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])

    def test_changed_receipt_hash_and_malformed_receipts_fail_without_side_effects(self):
        receipts = [{"sha256": "changed", "posts": []},
                    {"sha256": x.fingerprint(self.spec), "posts": "not a list"},
                    {"sha256": x.fingerprint(self.spec), "posts": [None]},
                    {"sha256": x.fingerprint(self.spec), "posts": [{"status": "posted"}]}]
        for receipt in receipts:
            with self.subTest(receipt=receipt):
                self.state["x_debrief"] = receipt
                previous = copy.deepcopy(self.state)
                with self.assertRaises(ValueError):
                    self.publish()
                self.assertEqual(self.state, previous)
        self.client.whoami.assert_not_called()
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])

    def test_reconcile_requires_matching_author_and_expanded_exact_copy(self):
        self.prepare_receipt({"status": "unknown", "author_id": "7"})
        text = self.spec["posts"][0]["text"]
        url = x.SITE + self.articles[0]["route"]
        self.client.get_post.return_value = {"id": "123", "author_id": "7", "text": text.replace(url, "https://t.co/abc"),
                                            "entities": {"urls": [{"url": "https://t.co/abc", "expanded_url": url}]}}
        x.reconcile(self.state, 0, "123", self.client, self.save, "private-state.json")
        self.assertEqual(self.publish()["status"], "posted")
        self.client.create_post.assert_not_called()
        self.client.whoami.assert_called_once()
        self.client.get_post.assert_called_once_with("123")
        self.assertEqual(len(self.saved), 1)

    def test_reconcile_rejects_different_content_or_author(self):
        self.prepare_receipt({"status": "sending", "author_id": "7"})
        for actual in [{"author_id": "8", "text": self.spec["posts"][0]["text"]}, {"author_id": "7", "text": "different"}]:
            self.client.get_post.return_value = actual
            with self.assertRaises(ValueError):
                x.reconcile(self.state, 0, "123", self.client, self.save, "private-state.json")
        self.client.create_post.assert_not_called()
        self.assertEqual(self.saved, [])


if __name__ == "__main__":
    unittest.main()
