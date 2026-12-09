"""Offline regression checks for receipt storage and selected News scope."""
from __future__ import annotations

import errno
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trading_release as release


def windows_error(code):
    error = PermissionError(errno.EACCES, "Temporary Windows sharing conflict")
    error.winerror = code
    return error


class ReceiptStorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "receipt.json"
        self.previous = {"phase": "verified", "receipt": "existing"}
        self.path.write_text(json.dumps(self.previous), encoding="utf-8")
        self.next = {"phase": "verified", "receipt": "new", "label": "已验证"}
        self.staged = self.path.with_name(self.path.name + f".{os.getpid()}.tmp")

    def test_save_replaces_valid_receipt_atomically(self):
        release.save_json(self.path, self.next)
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), self.next)
        self.assertFalse(self.staged.exists())

    def test_transient_windows_conflicts_retry_the_existing_complete_temp(self):
        original = Path.replace
        attempts = []

        def replace(source, target):
            attempts.append(json.loads(source.read_text(encoding="utf-8")))
            if len(attempts) <= 2:
                self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), self.previous)
                raise windows_error([5, 32][len(attempts) - 1])
            return original(source, target)

        with mock.patch.object(Path, "replace", replace), mock.patch.object(release.time, "sleep") as sleep:
            release.save_json(self.path, self.next)
        self.assertEqual(attempts, [self.next] * 3)
        self.assertEqual(sleep.call_args_list, [mock.call(0.1), mock.call(0.25)])
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), self.next)

    def test_exhausted_retries_preserve_old_receipt_and_complete_temp(self):
        with mock.patch.object(Path, "replace", side_effect=windows_error(33)) as replace, \
                mock.patch.object(release.time, "sleep") as sleep, self.assertRaises(PermissionError):
            release.save_json(self.path, self.next)
        self.assertEqual(replace.call_count, 5)
        self.assertEqual(sleep.call_count, 4)
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), self.previous)
        self.assertEqual(json.loads(self.staged.read_text(encoding="utf-8")), self.next)

    def test_other_permission_errors_fail_without_waiting_or_truncating(self):
        for error in [PermissionError(errno.EACCES, "Permanent denial"), windows_error(87)]:
            with self.subTest(error=getattr(error, "winerror", None)), \
                    mock.patch.object(Path, "replace", side_effect=error) as replace, \
                    mock.patch.object(release.time, "sleep") as sleep, self.assertRaises(PermissionError):
                release.save_json(self.path, self.next)
            replace.assert_called_once()
            sleep.assert_not_called()
            self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), self.previous)

    def test_non_permission_error_is_not_retried(self):
        with mock.patch.object(Path, "replace", side_effect=OSError(errno.EIO, "Storage failure")) as replace, \
                mock.patch.object(release.time, "sleep") as sleep, self.assertRaises(OSError):
            release.save_json(self.path, self.next)
        replace.assert_called_once()
        sleep.assert_not_called()


class SelectedNewsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        (self.repo / "_news").mkdir()
        self.route = "/projects/trading-reflections/2026-12-07-sample-review/"

    def item(self, name, text):
        path = self.repo / name
        path.write_text(text, encoding="utf-8", newline="\n")
        return {"target": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}

    def test_no_selected_news_keeps_legacy_scope_empty(self):
        self.item("_news/unrelated.md", "[Unrelated](https://rexy.levyquant.ai/bad/)")
        self.assertEqual(release.selected_news_routes({}, self.repo), [])

    def test_only_selected_news_routes_are_checked_and_deduplicated(self):
        other = "/projects/trading-reflections/2026-11-30-earlier-review/"
        self.item("_news/unselected.md", f"[Not selected]({other})")
        selected = self.item("_news/selected.md", f"[Review]({self.route})\n"
                             + f'<a href="{{{{ \'{self.route}\' | relative_url }}}}">Again</a>\n'
                             + "[External](https://example.com/)\n[Other project](/projects/elsewhere/)\n")
        support = self.item("WEBSITE_SPEC.md", f"[Not a News announcement]({other})")
        self.assertEqual(release.selected_news_routes({"support_files": [selected, support]}, self.repo), [self.route])

    def test_selected_existing_article_does_not_need_to_be_a_new_draft(self):
        selected = self.item("_news/selected.md", f"[Earlier article]({self.route})")
        self.assertEqual(release.selected_news_routes({"articles": [], "support_files": [selected]}, self.repo), [self.route])

    def test_changed_selected_news_is_rejected(self):
        selected = self.item("_news/selected.md", f"[Review]({self.route})")
        (self.repo / selected["target"]).write_text("Changed", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "News changed"):
            release.selected_news_routes({"support_files": [selected]}, self.repo)

    def test_noncanonical_selected_reflection_route_is_rejected(self):
        selected = self.item("_news/selected.md", f"[Review]({self.route}?lang=zh)")
        with self.assertRaisesRegex(ValueError, "noncanonical"):
            release.selected_news_routes({"support_files": [selected]}, self.repo)


if __name__ == "__main__":
    unittest.main()
