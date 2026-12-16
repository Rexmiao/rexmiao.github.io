#!/usr/bin/env python3
"""Publish one explicitly reviewed image packet using the existing X connection.

All manifests, evidence and receipts remain private. This command never connects
OAuth, starts a callback listener, reruns website QA, or falls back to text only.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path, PureWindowsPath
import re
import time

import trading_release as release
import trading_x as social
from trading_x_client import XClient, XClientError

ACCOUNT = social.DEFAULT_ACCOUNT
PNG_LIMIT = 5 * 1024 * 1024
HASH = re.compile(r"[a-f0-9]{64}")
POST_ID = re.compile(r"[0-9]{1,25}")


def utc():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    try:
        with Path(path).open("rb") as source:
            raw = source.read(2 * 1024 * 1024 + 1)
        if len(raw) > 2 * 1024 * 1024:
            raise ValueError()
        value = json.loads(raw.decode("utf-8"))
        if not isinstance(value, dict):
            raise ValueError()
        return value
    except (ValueError, UnicodeError):
        raise ValueError("Invalid private JSON document") from None


def save(path, value):
    for attempt in range(10):
        try:
            release.save_json(path, value)
            return
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(0.15)


def fingerprint(value):
    # Matches JSON.stringify({account, text, images}) used by the local renderer.
    selected = {key: value[key] for key in ("account", "text", "images")}
    return hashlib.sha256(json.dumps(selected, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def load_packet(path, approved_sha256=None):
    path = release.private_path(path)
    value = read_json(path)
    if (value.get("schema_version") != 2 or type(value.get("revision")) is not int
            or value["revision"] < 1 or value.get("account") != ACCOUNT):
        raise ValueError("Use a reviewed image manifest for the configured X account")
    route, language = value.get("route"), value.get("language")
    if not isinstance(route, str) or not re.fullmatch(r"/projects/trading-reflections/[a-z0-9-]+/", route):
        raise ValueError("Use a canonical Trading Reflections article route")
    post = {"route": route, "language": language, "text": value.get("text")}
    if "post_format" in value:
        post["post_format"] = value["post_format"]
    social.validate({"schema_version": 1, "account": ACCOUNT, "posts": [post]}, [{"route": route}])
    images = value.get("images")
    if not isinstance(images, list) or not 1 <= len(images) <= 4:
        raise ValueError("Every X packet must contain one to four reviewed PNG images")
    paths, seen = [], set()
    for index, image in enumerate(images, 1):
        if not isinstance(image, dict) or type(image.get("order")) is not int or image["order"] != index:
            raise ValueError("Image order differs from the reviewed packet")
        filename = image.get("filename")
        if (not isinstance(filename, str) or not filename or "\\" in filename
                or any(ord(char) < 32 for char in filename) or PureWindowsPath(filename).drive
                or filename.startswith("/") or Path(filename).is_absolute()
                or any(part in {"", ".", ".."} for part in filename.split("/"))):
            raise ValueError("Image paths must stay inside the private packet directory")
        image_path = (path.parent / filename).resolve(strict=True)
        if not image_path.is_relative_to(path.parent) or not image_path.is_file() or image_path.suffix.lower() != ".png":
            raise ValueError("Image paths must identify PNG files inside the private packet directory")
        if image_path in seen:
            raise ValueError("Do not repeat an image in the same packet")
        seen.add(image_path)
        if (not isinstance(image.get("sha256"), str) or not HASH.fullmatch(image["sha256"])
                or type(image.get("bytes")) is not int or not 0 < image["bytes"] <= PNG_LIMIT):
            raise ValueError("Each reviewed image needs its SHA-256 and byte count")
        with image_path.open("rb") as source:
            content = source.read(PNG_LIMIT + 1)
        if (not content.startswith(b"\x89PNG\r\n\x1a\n") or len(content) != image["bytes"]
                or len(content) > PNG_LIMIT or hashlib.sha256(content).hexdigest() != image["sha256"]):
            raise ValueError("Image bytes changed after the full preview was reviewed")
        paths.append(image_path)
    digest = fingerprint(value)
    if value.get("review_sha256") != digest:
        raise ValueError("The reviewed account, copy or image metadata changed")
    if approved_sha256 is not None and (not HASH.fullmatch(approved_sha256) or approved_sha256 != digest):
        raise ValueError("The explicit approval hash does not identify this exact image packet")
    return path, value, paths, digest


def verified_release(path, packet):
    path = release.private_path(path)
    state = read_json(path)
    plan = state.get("plan", {})
    if (not isinstance(plan, dict) or state.get("phase") != "verified" or plan.get("schema_version") != 1
            or plan.get("repository") != release.REPOSITORY or plan.get("branch") != "master"
            or plan.get("site_url") != social.SITE or state.get("approved_sha256") != release.payload_hash(plan)
            or not isinstance(state.get("http"), dict) or state["http"].get("success") is not True
            or not isinstance(state.get("browser"), dict) or state["browser"].get("success") is not True
            or not isinstance(state.get("source_sha"), str) or not re.fullmatch(r"[a-f0-9]{40}", state["source_sha"])):
        raise ValueError("A completed verified website-release state is required")
    articles = plan.get("articles")
    if (not isinstance(articles, list) or packet["route"] not in
            {article.get("route") for article in articles if isinstance(article, dict)}):
        raise ValueError("The verified website release does not include this article")
    release.require_deployment_success(state.get("deployment", {}), state["source_sha"])
    return {"path": str(path), "source_sha": state["source_sha"], "route": packet["route"]}


def validate_state(state, packet, digest):
    if (state.get("schema_version") != 1 or state.get("approved_sha256") != digest
            or state.get("account") != packet["account"]
            or state.get("status") not in {"approved", "pending", "rejected", "sending", "unknown", "posted"}
            or not isinstance(state.get("media"), list) or len(state["media"]) > len(packet["images"])):
        raise ValueError("The existing send receipt does not identify this approved packet")
    for index, media in enumerate(state["media"]):
        if (not isinstance(media, dict) or media.get("order") != index + 1
                or media.get("sha256") != packet["images"][index]["sha256"]
                or not isinstance(media.get("id"), str) or not POST_ID.fullmatch(media["id"])):
            raise ValueError("The saved media receipt differs from the reviewed image order")
        expiry = media.get("expires_utc", 0)
        if type(expiry) not in {int, float} or not math.isfinite(expiry):
            raise ValueError("The saved media expiry is invalid")
    if state["status"] == "posted":
        post_id = state.get("id")
        if (not isinstance(post_id, str) or not POST_ID.fullmatch(post_id)
                or state.get("url") != f"https://x.com/{ACCOUNT}/status/{post_id}"
                or len(state["media"]) != len(packet["images"])):
            raise ValueError("The posted receipt is incomplete; reconcile before retrying")
        if state.get("verification") == "confirmed":
            keys = state.get("verified_media_keys", [])
            if (not isinstance(keys, list) or not all(isinstance(key, str) for key in keys)
                    or [key.split("_", 1)[-1] for key in keys] != [item["id"] for item in state["media"]]):
                raise ValueError("The saved image verification does not match the media receipt")


def receipt_path(manifest_path, digest, requested=None):
    """One durable index per approved packet prevents a new --state from duplicating it."""
    requested = release.private_path(requested or manifest_path.parent / "send-state.json", exists=False)
    private = release.private_path(release.REPO.parent / ".work/trading-reflections", exists=False)
    index_path = private / ".x-image-receipts" / (digest + ".json")
    if index_path.exists():
        index = read_json(index_path)
        if index.get("approved_sha256") != digest or index.get("account") != ACCOUNT:
            raise ValueError("The packet receipt index is invalid")
        actual = release.private_path(index.get("state_path", ""))
        if requested != actual and requested.exists():
            raise ValueError("Another receipt already exists; use the indexed send state")
        return actual, index_path
    canonical = manifest_path.parent / "send-state.json"
    if canonical.exists() and requested != canonical:
        raise ValueError("Reuse the existing packet send-state.json instead of creating another receipt")
    return requested, index_path


def sync_manifest(path, value, state):
    updated = dict(value, approved=True, approved_utc=state["approved_utc"], status="posted",
                   live_posts_sent=1, posted_url=state["url"])
    if updated != value:
        save(path, updated)


def readback(client, state, packet):
    fields = "author_id,entities,attachments" + (",note_tweet" if packet.get("post_format") == "long" else "")
    query = "?tweet.fields=" + fields + "&expansions=attachments.media_keys&media.fields=media_key,type,url"
    actual = client._http("GET", "/tweets/" + state["id"] + query, token=client._token())
    data = actual.get("data", {}) if isinstance(actual, dict) else {}
    if (not isinstance(data, dict) or data.get("id") != state["id"] or data.get("author_id") != state["author_id"]
            or not isinstance(data.get("text"), str)):
        raise ValueError("Published post author or ID differs from the send receipt")
    content = data
    if packet.get("post_format") == "long":
        # X's data dictionary uses note_tweet; the newer lookup schema names
        # the same full-text object note_post. Neither may fall back to text.
        content = data.get("note_tweet", data.get("note_post"))
        if not isinstance(content, dict) or not isinstance(content.get("text"), str):
            raise ValueError("X did not return note_tweet/note_post full text for the long post; cannot confirm a truncated or different response model")
        if "note_tweet" in data and "note_post" in data and data["note_tweet"] != data["note_post"]:
            raise ValueError("X returned conflicting long-post full text; the approved copy could not be verified")
    text = content["text"]
    entities = content.get("entities", {})
    urls = entities.get("urls", []) if isinstance(entities, dict) else None
    if (not isinstance(urls, list) or any(not isinstance(item, dict) or not isinstance(item.get("url"), str)
            or not item["url"] or not isinstance(item.get("expanded_url"), str) for item in urls)):
        raise ValueError("X returned malformed post URL entities; the complete approved link could not be verified")
    for entity in sorted(urls, key=lambda item: len(item["url"]), reverse=True):
        expanded = entity.get("expanded_url", "")
        if expanded == social.SITE + packet["route"]:
            text = text.replace(entity["url"], expanded)
        elif re.fullmatch(r"https://(?:x|twitter)\.com/" + re.escape(ACCOUNT) + r"/status/" + state["id"] + r"/photo/[1-4]", expanded, re.I):
            text = text.replace(entity["url"], "").rstrip()
    if text != packet["text"]:
        raise ValueError("Published text differs from the approved copy and canonical link")
    keys = data.get("attachments", {}).get("media_keys", [])
    if (not isinstance(keys, list) or len(keys) != len(packet["images"])
            or not all(isinstance(key, str) for key in keys)
            or [key.split("_", 1)[-1] for key in keys] != [item["id"] for item in state["media"]]):
        raise ValueError("Published image count or order differs from the approved packet")
    included = {item["media_key"]: item for item in actual.get("includes", {}).get("media", [])}
    if not all(included.get(key, {}).get("type") == "photo" for key in keys):
        raise ValueError("X did not confirm the reviewed photo attachments")
    return {"verification": "confirmed", "verified_utc": utc(), "verified_media_keys": keys}


def result(state, packet, reused=False):
    return {"status": "posted", "id": state["id"], "url": state["url"], "images": len(packet["images"]),
            "verification": state.get("verification", "pending"), "reused_receipt": reused}


def confirmed_receipt(manifest, state_path=None):
    """Read local evidence only. Never refresh, upload, send or update a packet."""
    path, packet, _, digest = load_packet(manifest)
    saved, _ = receipt_path(path, digest, state_path)
    state = read_json(saved)
    validate_state(state, packet, digest)
    if (state["status"] != "posted" or state.get("verification") != "confirmed"
            or state.get("route") != packet["route"]):
        raise ValueError("No confirmed receipt for this article. Check the saved send state before any retry.")
    return dict(result(state, packet, reused=True), article_url=social.SITE + packet["route"])


def publish(manifest, approved_sha256, evidence, state_path=None, *, client=None, now=None, emit=None):
    if not isinstance(approved_sha256, str) or not HASH.fullmatch(approved_sha256):
        raise ValueError("Supply the exact approval hash explicitly after full text/image review")
    path, packet, paths, digest = load_packet(manifest, approved_sha256)
    now = now or time.time
    emit = emit or (lambda value: print(json.dumps(value), flush=True))
    with release.release_lock(state_path or path.parent / "send-state.json"):
        state_path, index_path = receipt_path(path, digest, state_path)
        state = read_json(state_path) if state_path.exists() else None
        if state is not None:
            validate_state(state, packet, digest)
            if state["status"] in {"sending", "unknown"}:
                raise RuntimeError("The earlier send is uncertain; reconcile it instead of sending again")
            if state["status"] == "posted" and state.get("verification") == "confirmed":
                if not index_path.exists():
                    save(index_path, {"schema_version": 1, "account": ACCOUNT, "approved_sha256": digest, "state_path": str(state_path)})
                sync_manifest(path, packet, state)
                return result(state, packet, reused=True)
        elif packet.get("status") == "posted" or packet.get("live_posts_sent", 0):
            raise RuntimeError("This packet reports a prior post; recover its receipt before any retry")
        proof = verified_release(evidence, packet)
        if state is None:
            state = {"schema_version": 1, "status": "approved", "account": ACCOUNT, "approved_sha256": digest,
                     "approved_utc": utc(), "approval": "Operator supplied the exact hash after full text/image review",
                     "route": packet["route"], "source_sha": proof["source_sha"], "verified_release": proof, "media": []}
        elif state.get("source_sha") != proof["source_sha"]:
            raise ValueError("Resume using the same verified website-release evidence")
        save(state_path, state)
        save(index_path, {"schema_version": 1, "account": ACCOUNT, "approved_sha256": digest, "state_path": str(state_path)})
        client = client or XClient(ACCOUNT)
        if not client.status().get("media_write"):
            state["connection"] = "needs_media_authorization"
            save(state_path, state)
            raise XClientError("The existing connection needs confirmed media.write; no OAuth flow was started")
        identity = client.whoami()
        if (not isinstance(identity.get("username"), str) or identity["username"].casefold() != ACCOUNT.casefold()
                or not POST_ID.fullmatch(str(identity.get("id", "")))
                or state.get("author_id", identity["id"]) != identity["id"]):
            raise ValueError("The connected X account differs from the approved author")
        state.update(author_id=identity["id"], connection="media_authorized")
        save(state_path, state)
        if state["status"] == "posted":
            state.update(readback(client, state, packet))
            save(state_path, state)
            sync_manifest(path, packet, state)
            return result(state, packet, reused=True)
        for index, (image, image_path) in enumerate(zip(packet["images"], paths)):
            if index < len(state["media"]):
                if state["media"][index].get("expires_utc", 0) > now() + 120:
                    continue
                state["media"] = state["media"][:index]
            load_packet(path, approved_sha256)
            media_id = client.upload_image(image_path, expected_sha256=image["sha256"])
            if not isinstance(media_id, str) or not POST_ID.fullmatch(media_id):
                raise RuntimeError("X did not confirm the uploaded image; no post was attempted")
            state["media"].append({"order": index + 1, "id": media_id, "sha256": image["sha256"], "expires_utc": now() + 3600})
            save(state_path, state)
            emit({"status": "image_uploaded", "image": index + 1, "total": len(paths)})
        load_packet(path, approved_sha256)
        state.update(status="sending", sending_utc=utc())
        save(state_path, state)
        try:
            created = client.create_post(packet["text"], media_ids=[item["id"] for item in state["media"]])
            if not isinstance(created.get("id"), str) or not POST_ID.fullmatch(created["id"]):
                raise RuntimeError("X post result was not confirmed")
        except Exception as error:
            definite = isinstance(error, XClientError) and not error.ambiguous
            state.update(status="rejected" if definite else "unknown", error="X rejected the post" if definite else "Reconcile the uncertain post before retrying")
            save(state_path, state)
            raise RuntimeError(state["error"]) from None
        state.update(status="posted", id=created["id"], url=f"https://x.com/{ACCOUNT}/status/{created['id']}", posted_utc=utc())
        try:
            emit(result(state, packet))  # Print the real ID before the durable receipt is written.
        finally:
            save(state_path, state)
        sync_manifest(path, packet, state)
        state.update(readback(client, state, packet))
        save(state_path, state)
        return result(state, packet)


def reconcile(manifest, approved_sha256, evidence, post_id, state_path=None, *, client=None):
    if not isinstance(approved_sha256, str) or not HASH.fullmatch(approved_sha256):
        raise ValueError("Supply the original explicitly approved image-packet hash")
    path, packet, _, digest = load_packet(manifest, approved_sha256)
    if not isinstance(post_id, str) or not POST_ID.fullmatch(post_id):
        raise ValueError("Specify a valid X post ID")
    with release.release_lock(state_path or path.parent / "send-state.json"):
        state_path, _ = receipt_path(path, digest, state_path)
        state = read_json(state_path)
        validate_state(state, packet, digest)
        if state["status"] not in {"sending", "unknown"} or len(state["media"]) != len(packet["images"]):
            raise ValueError("Only an uncertain send with all media receipts needs reconciliation")
        proof = verified_release(evidence, packet)
        if state.get("source_sha") != proof["source_sha"]:
            raise ValueError("Use the original verified-release evidence for reconciliation")
        client = client or XClient(ACCOUNT)
        identity = client.whoami()
        if (not isinstance(identity.get("username"), str) or identity["username"].casefold() != ACCOUNT.casefold()
                or identity.get("id") != state.get("author_id")):
            raise ValueError("The connected account differs from the uncertain post author")
        candidate = dict(state, id=post_id, url=f"https://x.com/{ACCOUNT}/status/{post_id}")
        candidate.update(readback(client, candidate, packet), status="posted", reconciled_utc=utc())
        candidate.pop("error", None)
        save(state_path, candidate)
        sync_manifest(path, packet, candidate)
        return result(candidate, packet, reused=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ["inspect", "receipt", "publish", "reconcile"]:
        sub = commands.add_parser(name)
        sub.add_argument("--manifest", required=True)
        if name in {"publish", "reconcile"}:
            sub.add_argument("--approved-sha256", required=True)
            sub.add_argument("--verified-release", required=True)
        if name != "inspect":
            sub.add_argument("--state")
        if name == "reconcile":
            sub.add_argument("--post-id", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect":
            _, value, _, digest = load_packet(args.manifest)
            output = {"status": "review_packet_valid", "account": value["account"], "text": value["text"],
                      "images": value["images"], "weighted_length": social.weight(value["text"]),
                      "post_format": value.get("post_format", "standard"), "review_sha256": digest}
        elif args.command == "receipt":
            output = confirmed_receipt(args.manifest, args.state)
        elif args.command == "publish":
            output = publish(args.manifest, args.approved_sha256, args.verified_release, args.state)
        else:
            output = reconcile(args.manifest, args.approved_sha256, args.verified_release, args.post_id, args.state)
        print(json.dumps(output, ensure_ascii=True), flush=True)
        return 0
    except (ValueError, RuntimeError, OSError, XClientError) as error:
        print(json.dumps({"status": "needs_attention", "error": str(error), "http_status": getattr(error, "status", None)}, ensure_ascii=True), flush=True)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
