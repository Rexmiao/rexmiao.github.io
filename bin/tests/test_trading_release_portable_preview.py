"""Offline portable preview tests with a synthetic Ruby renderer and packet."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trading_portable_preview as preview
import trading_x_images as packets


class PortablePreviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        repo = root / "source"
        repo.mkdir()
        self.base = root / ".work/trading-reflections/example"
        self.base.mkdir(parents=True)
        self.draft = self.base / "2000-01-01-example.md"
        self.draft.write_bytes(b"Synthetic test draft")
        self.digest = preview.release.sha(self.draft)
        self.out = self.base / "output"
        self.name = "2000-01-01-materials/assets/example.png"
        self.image = self.base / self.name
        self.image.parent.mkdir(parents=True)
        self.data = b"\x89PNG\r\n\x1a\n" + b"synthetic"
        self.image.write_bytes(self.data)
        self.source = self.name
        self.meta = dict(title="Example & test", title_zh="示例", description="Text", description_zh="文字")
        private_path = preview.release.private_path
        for target, kwargs in (
            ("private_path", dict(side_effect=lambda p, exists=True: private_path(p, repo, exists))),
            ("inspect_draft", dict(return_value=({"sha256": self.digest}, {"metadata": self.meta}))),
            ("run", dict(side_effect=self.fake_ruby)),
        ):
            mock = patch.object(preview.release, target, **kwargs)
            mock.start()
            self.addCleanup(mock.stop)

    def fake_ruby(self, args):
        scratch = args[-1]
        self.assertNotEqual(scratch, self.draft)
        self.assertEqual(scratch.read_bytes(), self.draft.read_bytes())
        img = f'<a href="{self.source}"><img src="{self.source}"></a>'
        markup = (f'<style>main{{margin:auto}}</style><article id="entry-0">'
                  f'<div class="reflection-body" data-lang="en" lang="en">{img}</div>'
                  f'<div class="reflection-body" data-lang="zh" lang="zh-CN" hidden="">{img}</div></article>')
        (scratch.parent / "trading-reflections-review.html").write_text(markup, encoding="utf-8")

    def packet(self, **updates):
        route = "/projects/trading-reflections/" + self.draft.stem + "/"
        packet = dict(schema_version=2, revision=1, language="zh", route=route, approved=False,
                      account=packets.ACCOUNT, source_draft_sha256=self.digest,
                      text="A & B\n" + preview.release.SITE + route,
                      images=[dict(order=1, filename=self.name, bytes=len(self.data),
                                   sha256=hashlib.sha256(self.data).hexdigest())])
        packet.update(updates)
        packet["review_sha256"] = packets.fingerprint(packet)
        f = self.base / "review-manifest.json"
        f.write_text(json.dumps(packet), encoding="utf-8")
        return f

    def test_bilingual_static_views_and_original_image(self):
        original = self.base / "trading-reflections-review.html"
        original.write_text("existing", encoding="utf-8")
        result = preview.build(self.draft, self.out)
        self.assertEqual(original.read_text(), "existing")
        self.assertEqual(result["images"], 1)
        metadata = json.loads((self.out / "reviewed-website-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["assets"][0]["sha256"], preview.release.sha(self.image))
        self.assertEqual(metadata["drafts"][0]["sha256"], self.digest)
        for lang, title, hidden in [("en", "Example &amp; test", "zh-CN"), ("zh", "示例", "en")]:
            page = (self.out / f"preview-{lang}.html").read_text(encoding="utf-8")
            self.assertIn(f"<h1>{title}</h1>", page)
            self.assertIn(f'lang="{hidden}" hidden', page)
            self.assertIn("sessionStorage", page)
            self.assertNotIn("localStorage", page)
            self.assertIn("default-src 'none'", page)
            self.assertNotIn(self.name, page)
            self.assertEqual(page.count(preview.data_url(self.data, "image/png")), 2)
        with self.assertRaises(FileExistsError):
            preview.build(self.draft, self.out)

    def test_optional_x_packet_is_checked_read_only(self):
        packet = self.packet()
        before = packet.read_bytes()
        result = preview.build(self.draft, self.out, packet)
        self.assertEqual(result["x_review_sha256"], json.loads(before)["review_sha256"])
        self.assertEqual(packet.read_bytes(), before)
        page = (self.out / "x-preview.html").read_text(encoding="utf-8")
        self.assertIn('A &amp; B\n<a href="', page)
        self.assertEqual(page.count(preview.data_url(self.data, "image/png")), 1)

    def test_invalid_pending_packets_leave_no_output(self):
        for change in (dict(approved=True), dict(status="posted"), dict(source_draft_sha256="0" * 64)):
            with self.assertRaises(ValueError):
                preview.build(self.draft, self.out, self.packet(**change))
        packet = self.packet()
        self.image.write_bytes(self.data + b"x")
        with self.assertRaisesRegex(ValueError, "bytes changed"):
            preview.build(self.draft, self.out, packet)
        self.assertFalse(self.out.exists())

    def test_private_only_and_no_image_traversal(self):
        with self.assertRaises(ValueError):
            preview.build(self.draft, self.base.parents[2] / "outside")
        for self.source in ("../other.png", "https://example.invalid/photo.png", "2000-01-01-materials/assets/../secret.png"):
            with self.assertRaisesRegex(ValueError, "private journal image"):
                preview.build(self.draft, self.out)
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
