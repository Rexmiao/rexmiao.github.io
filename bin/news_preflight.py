#!/usr/bin/env python3
"""Offline News link gate, shared by reviewed release plans and pre-deploy CI.

Same-site links use root-relative paths; external links keep the normal network
checker. Reflection targets must be in the plan or published in HEAD, never just
an unrelated draft in the worktree. After Jekyll builds, check local output too.
"""
from __future__ import annotations

import argparse
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

SITE_HOSTS = {"rexy.levyquant.ai", "rexmiao.github.io"}
REFLECTION_ROOT = "/projects/trading-reflections/"
SLUG = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\Z")


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for name, value in attrs if name in {"href", "src"} and value)


def link_targets(text):
    """News supports ordinary Markdown links/references/autolinks and HTML."""
    # Existing News also uses Jekyll's literal-path relative_url filter.
    text = re.sub(r"\{\{\s*(['\"])(/[^'\"\n]*)\1\s*\|\s*relative_url\s*\}\}",
                  lambda match: match[2], text)
    parser = HTMLLinks()
    parser.feed(text)
    links = list(parser.links)
    patterns = [
        r'!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))',
        r'^\s{0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|([^\s]+))',
        r'<((?:https?:)?//[^<>\s]+)>',
        # Bare same-site URLs are rendered by Jekyll's autolink extension too.
        r'(?<![\w/])((?:https?:)?//(?:rexy\.levyquant\.ai|rexmiao\.github\.io)(?=[:/\s<>)]|$)[^\s<>)]*)',
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.M | re.I):
            links.append(next(group for group in match.groups() if group is not None))
    return set(unescape(link) for link in links)


def committed_reflection(repo, slug):
    result = subprocess.run(
        ["git", "-c", f"safe.directory={repo.resolve().as_posix()}", "show",
         f"HEAD:_trading_reflections/{slug}.md"],
        cwd=repo, capture_output=True, encoding="utf-8")
    if result.returncode:
        return False
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", result.stdout, re.S)
    if not match:
        return False
    front = match[1]
    # Jekyll publishes by default; private drafts explicitly set published:false.
    return not re.search(r"^\s*['\"]?(?:published['\"]?\s*:\s*false\b|permalink['\"]?\s*:)",
                         front, re.M | re.I)


def check_news_links(repo, news_paths=None, planned_routes=(), site_dir=None):
    repo = Path(repo).resolve()
    paths = sorted((repo / "_news").glob("*.md")) if news_paths is None else [repo / path for path in news_paths]
    planned = set(planned_routes)
    cache = {}
    checked = 0
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for target in sorted(link_targets(text)):
            parts = urlsplit(target)
            if parts.hostname and parts.hostname.lower() in SITE_HOSTS:
                raise ValueError(f"{path.name}: use a root-relative News link instead of {target}")
            if parts.scheme or parts.netloc or target.startswith("#"):
                continue
            if not target.startswith("/"):
                raise ValueError(f"{path.name}: local News links must start with /: {target}")
            local = unquote(parts.path)
            if local.startswith("//") or "\\" in local or any(part in {".", ".."} for part in local.split("/")):
                raise ValueError(f"{path.name}: noncanonical local link: {target}")
            if local.startswith(REFLECTION_ROOT) and local != REFLECTION_ROOT:
                slug = local.removeprefix(REFLECTION_ROOT).removesuffix("/")
                if not local.endswith("/") or not SLUG.fullmatch(slug):
                    raise ValueError(f"{path.name}: invalid Reflection route: {target}")
                if local not in planned:
                    if slug not in cache:
                        cache[slug] = committed_reflection(repo, slug)
                    if not cache[slug]:
                        raise ValueError(f"{path.name}: Reflection target is neither planned nor published in HEAD: {target}")
            if site_dir is not None:
                root = Path(site_dir).resolve()
                output = (root / local.lstrip("/")).resolve()
                if not output.is_relative_to(root):
                    raise ValueError(f"{path.name}: output path escapes the generated site")
                if output.is_dir():
                    output /= "index.html"
                if not output.is_file() or not output.stat().st_size:
                    raise ValueError(f"{path.name}: missing generated News target: {target}")
            checked += 1
    return {"news_files": len(paths), "internal_links": checked}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--site-dir", type=Path)
    args = parser.parse_args()
    try:
        result = check_news_links(args.repo, site_dir=args.site_dir)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"News preflight failed: {exc}\n")
    print(f"News preflight passed: {result['news_files']} files, {result['internal_links']} internal links")


if __name__ == "__main__":
    main()
