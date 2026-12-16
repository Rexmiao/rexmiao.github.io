"""Offline reviewed-image publication, recovery and duplicate-prevention tests."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trading_x_images as x
from trading_x_client import XClientError


class Client:
    def __init__(self, packet):
        self.packet = packet
        self.uploads, self.posts, self.reads = [], [], []
        self.identity = {"id": "7", "username": x.ACCOUNT}
        self.media_write = True
        self.create_error = None
        self.readback_author = "7"
        self.media_ids = []
        self.reverse_images = False
        self.note_mode = "full"

    def status(self):
        return {"media_write": self.media_write}

    def whoami(self):
        return self.identity

    def upload_image(self, path, expected_sha256=None):
        if expected_sha256 != hashlib.sha256(path.read_bytes()).hexdigest():
            raise XClientError("Image changed before upload")
        self.uploads.append(path.name)
        return str(1000 + int(path.stem))

    def create_post(self, text, media_ids):
        self.posts.append({"text": text, "media_ids": media_ids})
        self.media_ids = media_ids
        if self.create_error:
            raise self.create_error
        return {"id": "1234567", "text": text}

    def _token(self):
        return "test-only-token"

    def _http(self, method, path, token):
        if method != "GET":
            raise AssertionError("Only post readback is expected")
        self.reads.append(path)
        ids = list(reversed(self.media_ids)) if self.reverse_images else self.media_ids
        keys = ["3_" + value for value in ids]
        url = x.social.SITE + self.packet["route"]
        text = self.packet["text"].replace(url, "https://t.co/article") + " https://t.co/photo"
        actual = {"data": {"id": "1234567", "author_id": self.readback_author, "text": text,
                         "entities": {"urls": [{"url": "https://t.co/article", "expanded_url": url},
                                                {"url": "https://t.co/photo", "expanded_url": f"https://x.com/{x.ACCOUNT}/status/1234567/photo/1"}]},
                         "attachments": {"media_keys": keys}},
                "includes": {"media": [{"media_key": key, "type": "photo"} for key in keys]}}
        if self.packet.get("post_format") == "long":
            self.assert_note_requested(path)
            data = actual["data"]
            note = {"text": text, "entities": copy.deepcopy(data["entities"])}
            data["text"] = text[:80] + "…"
            data["entities"] = {"urls": []}  # Full text must use its own entities.
            if self.note_mode == "full":
                data["note_tweet"] = note
            elif self.note_mode == "renamed":
                data["note_post"] = note
            elif self.note_mode == "changed":
                data["note_tweet"] = dict(note, text="Changed " + text)
            elif self.note_mode == "malformed":
                data["note_tweet"] = dict(note, entities={"urls": [None]})
            elif self.note_mode == "conflicting":
                data["note_tweet"] = note
                data["note_post"] = dict(note, text="Changed " + text)
            elif self.note_mode != "missing":
                raise AssertionError("Unknown fake readback mode")
        return actual

    @staticmethod
    def assert_note_requested(path):
        if "tweet.fields=author_id,entities,attachments,note_tweet&" not in path:
            raise AssertionError("Long post readback must request note_tweet")


class ImagePublicationTests(unittest.TestCase):
    def setUp(self):
        private = Path(__file__).resolve().parents[3] / ".work/trading-reflections/image-tool-tests"
        private.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=private)
        self.base = Path(self.temp.name).resolve()
        self.assertTrue(self.base.is_relative_to(private.resolve()))
        self.addCleanup(self.temp.cleanup)
        self.repo = self.base / "source"
        self.repo.mkdir()
        self.folder = self.base / "packet"
        self.folder.mkdir()
        self.manifest = self.folder / "review-manifest.json"
        self.receipt = self.folder / "send-state.json"
        self.evidence = self.base / "verified.state.json"
        original_lock = x.release.release_lock
        patcher = mock.patch.object(x.release, "REPO", self.repo)
        patcher.start()
        self.addCleanup(patcher.stop)
        patcher = mock.patch.object(x.release, "release_lock", side_effect=lambda path: original_lock(path, repo=self.repo))
        patcher.start()
        self.addCleanup(patcher.stop)
        self.make_packet(2)
        self.make_evidence()
        self.client = Client(self.packet)
        self.output = []

    def write(self, path, value):
        path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def make_packet(self, count):
        route = "/projects/trading-reflections/2026-11-27-gex-framework/"
        self.packet = {"schema_version": 2, "revision": 1, "account": x.ACCOUNT, "language": "zh", "route": route,
                       "text": "GEX / Max Pain，先记录假设。\nLévy Quant 量化社区｜研究与复盘。\n" + x.social.SITE + route,
                       "status": "draft_awaiting_user_review", "approved": False, "live_posts_sent": 0, "images": []}
        for index in range(1, count + 1):
            content = b"\x89PNG\r\n\x1a\n" + bytes([index]) * 20
            filename = f"{index:02}.png"
            (self.folder / filename).write_bytes(content)
            self.packet["images"].append({"order": index, "filename": filename, "alt": "方法示意",
                                           "sha256": hashlib.sha256(content).hexdigest(), "bytes": len(content)})
        self.digest = x.fingerprint(self.packet)
        self.packet["review_sha256"] = self.digest
        self.write(self.manifest, self.packet)

    def make_evidence(self):
        plan = {"schema_version": 1, "repository": x.release.REPOSITORY, "branch": "master", "site_url": x.social.SITE,
                "articles": [{"route": self.packet["route"]}]}
        names = ["Deploy site", "Prettier code formatter", "Check for broken links", "Check for broken links on site", "pages build and deployment"]
        self.site = {"phase": "verified", "plan": plan, "approved_sha256": x.release.payload_hash(plan),
                     "source_sha": "a" * 40, "http": {"success": True}, "browser": {"success": True},
                     "deployment": {"status": "succeeded", "source_sha": "a" * 40, "generated_sha": "b" * 40,
                                    "generated_source_verified": True,
                                    "workflows": [{"name": name, "status": "completed", "conclusion": "success"} for name in names]}}
        self.write(self.evidence, self.site)

    def publish(self, client=None, evidence=None, state=None):
        return x.publish(self.manifest, self.digest, evidence or self.evidence, state or self.receipt,
                         client=client or self.client, now=lambda: 1000, emit=self.output.append)

    def state(self):
        return json.loads(self.receipt.read_text(encoding="utf-8"))

    def make_long_packet(self):
        self.packet.update(post_format="long", text="底部需要确认，历史规律只是背景。\n" * 30 + x.social.SITE + self.packet["route"])
        self.digest = x.fingerprint(self.packet)
        self.packet["review_sha256"] = self.digest
        self.write(self.manifest, self.packet)
        self.client = Client(self.packet)

    def test_explicit_long_format_is_validated_without_changing_packet_hash_fields(self):
        baseline = self.digest
        self.packet["post_format"] = "long"
        self.assertEqual(x.fingerprint(self.packet), baseline)
        self.make_long_packet()
        original = copy.deepcopy(self.packet)
        self.assertEqual(x.load_packet(self.manifest)[1], original)
        self.packet.pop("post_format")
        self.write(self.manifest, self.packet)
        with self.assertRaisesRegex(ValueError, "280-character"):
            x.load_packet(self.manifest)
        self.assertEqual(self.client.posts, [])

    def test_long_readback_verifies_complete_note_text_link_and_order(self):
        self.make_long_packet()
        self.assertEqual(self.publish()["verification"], "confirmed")
        self.assertEqual(self.client.posts[0]["text"], self.packet["text"])
        self.assertEqual(self.state()["verified_media_keys"], ["3_1001", "3_1002"])
        self.assertEqual(len(self.client.posts), 1)

    def test_long_readback_accepts_new_documented_note_post_name(self):
        self.make_long_packet()
        self.client.note_mode = "renamed"
        self.assertEqual(self.publish()["verification"], "confirmed")

    def test_long_readback_missing_full_text_retries_only_read_and_reuses_receipt(self):
        self.make_long_packet()
        self.client.note_mode = "missing"
        with self.assertRaisesRegex(ValueError, "full text"):
            self.publish()
        self.assertEqual(self.state()["status"], "posted")
        with self.assertRaisesRegex(ValueError, "full text"):
            self.publish()
        self.assertEqual(len(self.client.posts), 1)
        self.client.note_mode = "full"
        self.assertEqual(self.publish()["verification"], "confirmed")
        with mock.patch.object(x, "XClient", side_effect=AssertionError("No network client expected")), \
                mock.patch.object(x, "verified_release", side_effect=AssertionError("No repeated website check")):
            self.assertTrue(x.publish(self.manifest, self.digest, self.base / "absent.json", self.receipt)["reused_receipt"])
        self.assertEqual(len(self.client.posts), 1)

    def test_long_readback_rejects_changed_copy_malformed_entities_and_conflict(self):
        self.make_long_packet()
        for mode, message in [("changed", "Published text"), ("malformed", "malformed"), ("conflicting", "conflicting")]:
            with self.subTest(mode=mode):
                self.client.note_mode = mode
                with self.assertRaisesRegex(ValueError, message):
                    self.publish()
                self.assertNotEqual(self.state().get("verification"), "confirmed")
        self.assertEqual(len(self.client.posts), 1)

    def test_long_unknown_send_needs_full_readback_to_reconcile_without_resending(self):
        self.make_long_packet()
        self.client.create_error = XClientError("Unknown outcome", ambiguous=True)
        with self.assertRaisesRegex(RuntimeError, "uncertain"):
            self.publish()
        with self.assertRaisesRegex(RuntimeError, "reconcile"):
            self.publish()
        self.client.note_mode = "missing"
        with self.assertRaisesRegex(ValueError, "full text"):
            x.reconcile(self.manifest, self.digest, self.evidence, "1234567", self.receipt, client=self.client)
        self.assertEqual(self.state()["status"], "unknown")
        self.client.note_mode = "full"
        result = x.reconcile(self.manifest, self.digest, self.evidence, "1234567", self.receipt, client=self.client)
        self.assertEqual(result["verification"], "confirmed")
        self.assertEqual(len(self.client.posts), 1)

    def test_two_images_exact_text_community_link_and_order_are_published_and_read_back(self):
        result = self.publish()
        self.assertEqual(result["verification"], "confirmed")
        self.assertEqual(self.client.uploads, ["01.png", "02.png"])
        self.assertEqual(self.client.posts, [{"text": self.packet["text"], "media_ids": ["1001", "1002"]}])
        self.assertEqual(self.state()["verified_media_keys"], ["3_1001", "3_1002"])
        self.assertTrue(json.loads(self.manifest.read_text(encoding="utf-8"))["approved"])

    def test_three_images_are_supported_without_new_implementation(self):
        self.make_packet(3)
        self.client = Client(self.packet)
        result = self.publish()
        self.assertEqual(result["images"], 3)
        self.assertEqual(self.client.posts[0]["media_ids"], ["1001", "1002", "1003"])

    def test_offline_receipt_is_read_only_and_requires_confirmed_media(self):
        self.publish()  # Synthetic client, local fixtures only.
        before = {p: p.read_bytes() for p in self.base.rglob("*") if p.is_file()}
        with mock.patch.object(x, "XClient", side_effect=AssertionError), \
                mock.patch.object(x, "verified_release", side_effect=AssertionError), \
                mock.patch.object(x, "save", side_effect=AssertionError):
            result = x.confirmed_receipt(self.manifest)
            self.assertEqual(result["url"], self.state()["url"])
            self.assertEqual(result["article_url"], x.social.SITE + self.packet["route"])
            self.assertEqual(before, {p: p.read_bytes() for p in self.base.rglob("*") if p.is_file()})
            for change in [dict(verification="pending"), dict(route="/different/"), dict(verified_media_keys=[])]:
                self.write(self.receipt, dict(json.loads(before[self.receipt]), **change))
                with self.assertRaises(ValueError):
                    x.confirmed_receipt(self.manifest)

    def test_posted_confirmed_receipt_is_reused_without_network_or_website_checks(self):
        self.publish()
        with mock.patch.object(x, "XClient", side_effect=AssertionError("No network client expected")), \
                mock.patch.object(x, "verified_release", side_effect=AssertionError("No repeated website check")):
            result = x.publish(self.manifest, self.digest, self.base / "deleted-evidence.json", self.receipt)
        self.assertTrue(result["reused_receipt"])
        self.assertEqual(len(self.client.posts), 1)

    def test_existing_legacy_receipt_shape_is_reused_without_plan_sha_field(self):
        self.publish()
        state = self.state()
        state.pop("verified_release")
        state.pop("route")
        self.write(self.receipt, state)
        result = self.publish()
        self.assertTrue(result["reused_receipt"])
        self.assertEqual(len(self.client.posts), 1)

    def test_changed_copy_even_with_manifest_self_approval_cannot_use_old_approval_hash(self):
        changed = copy.deepcopy(self.packet)
        changed["approved"] = True
        changed["text"] = "Changed\n" + changed["text"]
        changed["review_sha256"] = x.fingerprint(changed)
        self.write(self.manifest, changed)
        with self.assertRaisesRegex(ValueError, "explicit approval"):
            self.publish()
        self.assertEqual(self.client.posts, [])

    def test_changed_image_bytes_are_rejected_before_upload(self):
        (self.folder / "01.png").write_bytes(b"\x89PNG\r\n\x1a\nchanged")
        with self.assertRaisesRegex(ValueError, "Image bytes changed"):
            self.publish()
        self.assertEqual(self.client.uploads, [])

    def test_changed_image_order_and_zero_image_text_fallback_are_rejected(self):
        for images in [list(reversed(self.packet["images"])), []]:
            with self.subTest(images=len(images)):
                changed = dict(self.packet, images=images)
                changed["review_sha256"] = x.fingerprint(changed)
                self.write(self.manifest, changed)
                with self.assertRaises(ValueError):
                    self.publish()
        self.assertEqual(self.client.posts, [])

    def test_image_escape_and_duplicate_path_are_rejected(self):
        for filename in ["../outside.png", "C:/outside.png", "C:\\outside.png", "/outside.png"]:
            with self.subTest(filename=filename):
                changed = copy.deepcopy(self.packet)
                changed["images"][0]["filename"] = filename
                changed["review_sha256"] = x.fingerprint(changed)
                self.write(self.manifest, changed)
                with self.assertRaisesRegex(ValueError, "paths"):
                    x.load_packet(self.manifest)
        changed = copy.deepcopy(self.packet)
        changed["images"][1] = dict(changed["images"][0], order=2)
        changed["review_sha256"] = x.fingerprint(changed)
        self.write(self.manifest, changed)
        with self.assertRaisesRegex(ValueError, "repeat an image"):
            x.load_packet(self.manifest)

    def test_site_evidence_must_be_completed_exact_commit_and_include_article(self):
        for edit in [lambda v: v.update(phase="deployed"),
                     lambda v: v["browser"].update(success=False),
                     lambda v: v["deployment"].update(source_sha="c" * 40),
                     lambda v: v["plan"]["articles"].clear()]:
            with self.subTest(edit=edit):
                changed = copy.deepcopy(self.site)
                edit(changed)
                changed["approved_sha256"] = x.release.payload_hash(changed["plan"])
                self.write(self.evidence, changed)
                with self.assertRaises((ValueError, RuntimeError)):
                    self.publish()
        self.assertEqual(self.client.posts, [])

    def test_missing_media_grant_and_wrong_account_stop_without_upload_or_oauth(self):
        self.client.media_write = False
        with self.assertRaises(XClientError):
            self.publish()
        self.assertEqual(self.client.uploads, [])
        self.client.media_write = True
        self.client.identity["username"] = "somebody_else"
        with self.assertRaisesRegex(ValueError, "account"):
            self.publish()
        self.assertEqual(self.client.uploads, [])

    def test_partial_upload_resume_reuses_valid_media_and_never_resends_post(self):
        saved = {"schema_version": 1, "status": "approved", "account": x.ACCOUNT, "approved_sha256": self.digest,
                 "approved_utc": "2026-11-29T00:00:00Z", "source_sha": "a" * 40,
                 "media": [{"order": 1, "id": "1001", "sha256": self.packet["images"][0]["sha256"], "expires_utc": 4000}]}
        self.write(self.receipt, saved)
        self.publish()
        self.assertEqual(self.client.uploads, ["02.png"])
        self.assertEqual(self.client.posts[0]["media_ids"], ["1001", "1002"])

    def test_ambiguous_post_is_not_blindly_retried_and_can_be_reconciled_read_only(self):
        self.client.create_error = XClientError("Unknown outcome", ambiguous=True)
        with self.assertRaisesRegex(RuntimeError, "uncertain"):
            self.publish()
        self.assertEqual(self.state()["status"], "unknown")
        with self.assertRaisesRegex(RuntimeError, "reconcile"):
            self.publish()
        self.assertEqual(len(self.client.posts), 1)
        result = x.reconcile(self.manifest, self.digest, self.evidence, "1234567", self.receipt, client=self.client)
        self.assertEqual(result["verification"], "confirmed")
        self.assertEqual(len(self.client.posts), 1)

    def test_wrong_readback_author_or_order_cannot_confirm_or_cause_a_second_post(self):
        self.client.readback_author = "99"
        with self.assertRaisesRegex(ValueError, "author"):
            self.publish()
        self.assertEqual(self.state()["status"], "posted")
        self.client.readback_author = "7"
        self.client.reverse_images = True
        with self.assertRaisesRegex(ValueError, "order"):
            self.publish()
        self.assertEqual(len(self.client.posts), 1)
        self.client.reverse_images = False
        self.assertEqual(self.publish()["verification"], "confirmed")
        self.assertEqual(len(self.client.posts), 1)

    def test_image_change_during_upload_stops_before_public_post(self):
        upload = self.client.upload_image
        def change_after_upload(path, expected_sha256=None):
            media_id = upload(path, expected_sha256=expected_sha256)
            path.write_bytes(b"\x89PNG\r\n\x1a\nmodified")
            return media_id
        self.client.upload_image = change_after_upload
        with self.assertRaisesRegex(ValueError, "Image bytes changed"):
            self.publish()
        self.assertEqual(self.client.posts, [])

    def test_different_state_or_copied_packet_cannot_duplicate_the_same_approval(self):
        self.publish()
        alternate = self.base / "alternate-receipt.json"
        self.assertTrue(self.publish(state=alternate)["reused_receipt"])
        self.assertFalse(alternate.exists())
        copied = self.base / "copied-packet"
        copied.mkdir()
        for image in self.packet["images"]:
            (copied / image["filename"]).write_bytes((self.folder / image["filename"]).read_bytes())
        copied_manifest = copied / "review-manifest.json"
        self.write(copied_manifest, self.packet)
        outcome = x.publish(copied_manifest, self.digest, self.evidence, client=self.client)
        self.assertTrue(outcome["reused_receipt"])
        self.assertFalse((copied / "send-state.json").exists())
        self.assertEqual(len(self.client.posts), 1)

    def test_read_only_inspection_rejects_old_host_and_has_no_approval_side_effect(self):
        with mock.patch.object(x, "XClient", side_effect=AssertionError("No network client expected")):
            path, packet, images, digest = x.load_packet(self.manifest)
        self.assertEqual(digest, self.digest)
        self.assertFalse(packet["approved"])
        self.assertFalse(self.receipt.exists())
        changed = copy.deepcopy(self.packet)
        changed["text"] = changed["text"].replace(x.social.SITE, "https://rexmiao.github.io")
        changed["review_sha256"] = x.fingerprint(changed)
        self.write(self.manifest, changed)
        with self.assertRaisesRegex(ValueError, "canonical"):
            x.load_packet(self.manifest)


    def test_manifest_self_approval_cannot_replace_explicit_operator_hash(self):
        self.packet.update(approved=True, approved_sha256=self.digest)
        self.write(self.manifest, self.packet)
        with self.assertRaisesRegex(ValueError, "explicitly"):
            x.publish(self.manifest, None, self.evidence, client=self.client)
        self.assertFalse(self.receipt.exists())
        self.assertEqual(self.client.uploads, [])

    def test_non_nfc_oversize_or_extra_url_copy_needs_a_corrected_preview(self):
        for text in ["Cafe\u0301\n" + x.social.SITE + self.packet["route"],
                     "中" * 140 + "\n" + x.social.SITE + self.packet["route"],
                     "https://example.com\n" + self.packet["text"]]:
            with self.subTest(text=text[:20]):
                changed = dict(self.packet, text=text)
                changed["review_sha256"] = x.fingerprint(changed)
                self.write(self.manifest, changed)
                with self.assertRaises(ValueError):
                    x.load_packet(self.manifest)
        self.assertEqual(self.client.posts, [])


if __name__ == "__main__":
    unittest.main()
