#!/usr/bin/env python3
"""Offline handoff for the personal site's GitHub connector. Never push or post."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

import trading_release as release


def checkout(repo):
    def git(*args):
        return release.git(["--literal-pathspecs", *args], repo).rstrip("\n")
    if (git("branch", "--show-current") != "master" or
            git("remote", "get-url", "origin") != f"https://github.com/{release.REPOSITORY}.git"):
        raise ValueError("Use the selected personal website master checkout")
    return git


def entries(plan, prepared, git, repo):
    """Describe changed blobs only. Check unchanged selected files as well."""
    names = [item["target"] for key in ("articles", "assets", "support_files") for item in plan[key]]
    if set(names) != set(prepared) or len(names) != len(prepared):
        raise ValueError("Unexpected preparation paths")
    base = plan["base_commit"]
    previous = {}
    for row in git("ls-tree", "-z", base, "--", *names).split("\0"):
        if row:
            meta, name = row.split("\t", 1)
            mode, kind, oid = meta.split()
            if kind != "blob" or mode not in ("100644", "100755"):
                raise ValueError("Expected a regular file")
            previous[name] = (mode, oid)
    changed = []
    for name in names:
        data = release.target_path(name, repo).read_bytes()
        if hashlib.sha256(data).hexdigest() != prepared[name]:
            raise ValueError("Prepared file changed: " + name)
        oid = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        mode, before = previous.get(name, ("100644", None))
        if oid != before:
            changed.append(dict(path=name, mode=mode, type="blob", sha=oid))
    if not changed:
        raise ValueError("No files changed. Reuse the existing release receipt.")
    return changed


def prepare(plan_path, approved, expected_head, repo=release.REPO):
    path = release.private_path(plan_path, repo)
    state_path = path.with_suffix(".state.json")
    git = checkout(repo)
    with release.release_lock(state_path, repo):
        if state_path.exists():
            raise ValueError("Existing state: use the saved connector entries, record or resume")
        plan = release.load_plan(path, repo)
        if (plan.get("x_debrief") is not None or plan["sha256"] != approved
                or expected_head != plan["base_commit"] or git("rev-parse", "HEAD") != expected_head):
            raise ValueError("Use the approved --no-x plan and its verified master SHA")
        if git("diff", "--cached", "--name-only"):
            raise ValueError("Preserve existing staged edits before preparing a release")
        hashes = release.prepare(plan, repo)
        changed = entries(plan, hashes, git, repo)
        handoff = {"base_tree": git("rev-parse", expected_head + "^{tree}"), "entries": changed}
        release.save_json(state_path, dict(schema_version=1, phase="awaiting_connector", plan=plan,
                          transport="native_github_connector", expected_head=expected_head, approved_sha256=approved,
                          prepared_hashes=hashes, connector=handoff))
    return {"state": str(state_path), "expected_head": expected_head, **handoff}


def record(state_path, source, repo=release.REPO):
    """After an explicit fetch, verify the actual tree before advancing local metadata."""
    path = release.private_path(state_path, repo)
    git = checkout(repo)
    with release.release_lock(path, repo):
        state = json.loads(path.read_text(encoding="utf-8"))
        plan = state["plan"]
        release.require_current_site(plan)
        base = state["expected_head"]
        if (state["phase"] != "awaiting_connector" or state.get("transport") != "native_github_connector"
                or plan["repository"] != release.REPOSITORY or plan["branch"] != "master"
                or plan["base_commit"] != base or release.payload_hash(plan) != state["approved_sha256"]
                or plan["sha256"] != state["approved_sha256"] or plan.get("x_debrief") is not None):
            raise ValueError("Expected a pending native connector state")
        if (not re.fullmatch("[0-9a-f]{40}", source) or git("rev-parse", "refs/remotes/origin/master") != source
                or git("rev-list", "--parents", "-1", source).split() != [source, base]):
            raise ValueError("Fetch the exact single-parent commit on origin/master first")
        changed = entries(plan, state["prepared_hashes"], git, repo)
        if changed != state["connector"]["entries"]:
            raise ValueError("Connector handoff changed")
        paths = [entry["path"] for entry in changed]
        actual = git("diff", "--no-renames", "--name-only", "-z", base, source).split("\0")
        if set(filter(None, actual)) != set(paths):
            raise ValueError("Connector commit changed the wrong paths")
        expected = {f"{e['mode']} blob {e['sha']}\t{e['path']}" for e in changed}
        if set(filter(None, git("ls-tree", "-z", source, "--", *paths).split("\0"))) != expected:
            raise ValueError("Connector blob bytes or modes differ from preparation")
        head = git("rev-parse", "HEAD")
        tree = git("rev-parse", source + "^{tree}")
        if head not in (base, source):
            raise ValueError("Local master moved independently")
        # Recover interruptions on either side of update-ref without resetting any files.
        if head == base and not git("diff", "--cached", "--name-only"):
            git("add", "--", *paths)
        if git("write-tree") != tree:
            raise ValueError("Preserve staged work. The index differs from the approved commit.")
        if head == base:
            git("update-ref", "-m", "Sync verified connector commit", "refs/heads/master", source, base)
        state.update(phase="pushed", source_sha=source)
        release.save_json(path, state)
    return {"state": str(path), "source_sha": source, "next": "resume"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare", help="Prepare a reviewed plan and list changed Git objects locally")
    prep.add_argument("--plan", required=True)
    prep.add_argument("--approved-sha256", required=True)
    prep.add_argument("--expected-head", required=True)
    rec = commands.add_parser("record", help="Verify the fetched connector commit and fast-forward local master")
    rec.add_argument("--state", required=True)
    rec.add_argument("--source-sha", required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            result = prepare(args.plan, args.approved_sha256, args.expected_head)
        else:
            result = record(args.state, args.source_sha)
    except (KeyError, OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Connector handoff stopped: {exc}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
