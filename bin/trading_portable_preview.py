#!/usr/bin/env python3
"""Render one private bilingual draft and an optional pending X packet offline."""
import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import re
import secrets
import tempfile

import trading_release as release
from trading_x_images import load_packet


STYLE = """
main{max-width:1000px}body{font-variant-numeric:tabular-nums}
.language{display:flex;width:fit-content;gap:2px;background:var(--panel);padding:4px;border-radius:40px}
.language button{min-width:52px;border:0;border-radius:40px;padding:5px 12px}
.language button[aria-pressed="true"]{background:var(--mint);color:var(--bg)}
h2{border-top:1px solid var(--line);padding-top:21px}article strong,td.gain{color:var(--mint)}
article img{width:100%;max-width:840px;cursor:zoom-in}td.loss{color:#ff9289}
td,th{padding:10px}tbody tr:nth-child(even){background:#ffffff08}
dialog{padding:0;max-width:100vw;max-height:100vh;background:var(--bg);overflow:auto}
dialog img{width:max(100vw,970px);max-width:none;margin:0}
dialog button{position:fixed;right:1rem;top:1rem;border-radius:40px}
.copy{white-space:pre-wrap;overflow-wrap:anywhere}
@media(max-width:700px){tbody td:first-child,th:first-child{position:sticky;left:0;background:var(--panel)}}
"""

SCRIPT = """
const keyed = 'reflection-preview-' + document.body.dataset.slug;
const article = document.querySelector('article');
const buttons = document.querySelectorAll('.language button');
function show(lang) {
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  for (const body of article.querySelectorAll('.reflection-body')) body.hidden = body.dataset.lang !== lang;
  for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
  document.title = document.querySelector('h1').textContent = article.getAttribute('data-title-' + lang);
  document.querySelector('#description').textContent = article.getAttribute('data-description-' + lang);
  document.querySelector('.status').textContent = lang === 'zh' ? '本地预览 · 尚未发布' : 'Local preview · Unpublished';
  if (window.MathJax?.startup?.promise) {
    MathJax.startup.promise.then(() => MathJax.typesetPromise([article.querySelector('.reflection-body:not([hidden])')]));
  }
}
for (const button of buttons) button.onclick = () => {
  try { sessionStorage.setItem(keyed, button.dataset.lang); } catch {}
  show(button.dataset.lang);
};
for (const table of article.querySelectorAll('table')) {
  const box = document.createElement('div');
  box.className = 'table-scroll'; table.before(box); box.append(table);
}
for (const cell of article.querySelectorAll('td:last-child')) {
  if (/^[+−-]/.test(cell.textContent)) cell.classList.add(cell.textContent.startsWith('+') ? 'gain' : 'loss');
}
let lang = new URL(location.href).searchParams.get('lang');
if (!lang && document.documentElement.lang !== 'zh-CN') {
  try { lang = sessionStorage.getItem(keyed); } catch {}
}
show(lang === 'en' || lang === 'zh' ? lang : document.documentElement.lang.split('-')[0]);
"""

ZOOM = """
const viewer = document.querySelector('dialog');
viewer.querySelector('button').onclick = () => viewer.close();
for (const pic of document.querySelectorAll('article img')) {
  (pic.closest('a') || pic).onclick = event => {
    event.preventDefault();
    const full = viewer.querySelector('img');
    full.src = pic.src; full.alt = pic.alt;
    viewer.showModal(); viewer.scrollTo(0, 0);
  };
}
"""


def data_url(data, mime):
    return f"data:{mime};base64," + base64.b64encode(data).decode("ascii")


def page(lang, title, body, css, math="", slug=""):
    nonce = secrets.token_hex(16)
    scripts = (SCRIPT if slug else "") + ZOOM
    return f"""<!doctype html><html lang="{'zh-CN' if lang == 'zh' else 'en'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'nonce-{nonce}'; base-uri 'none'; form-action 'none'">
<title>{title}</title><style>{css}{STYLE}</style>{math.replace('<script', f'<script nonce="{nonce}"')}</head>
<body data-slug="{html.escape(slug)}"><main><div class="eyebrow">TRADING REFLECTIONS · LÉVY QUANT</div>{body}</main>
<dialog><button aria-label="Close / 关闭">×</button><img alt=""></dialog>
<script nonce="{nonce}">{scripts}</script></body></html>"""


def render(draft, digest):
    # The Ruby reviewer writes a fixed sibling filename. Isolate it from past versions.
    with tempfile.TemporaryDirectory(dir=draft.parent) as tmp:
        scratch = Path(tmp) / draft.name
        scratch.write_bytes(draft.read_bytes())
        if release.sha(scratch) != digest:
            raise ValueError("Draft changed before rendering")
        release.run(["ruby", release.REPO / "bin/review_trading_reflections.rb", scratch])
        document = (scratch.parent / "trading-reflections-review.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", document, re.S)
        article = re.search(r'<article id="entry-0".*</article>', document, re.S)
        if not css or not article:
            raise ValueError("Unexpected Ruby preview template")
        markup = article[0]
        math = ""
        if any(delimiter in markup for delimiter in (r"\(", r"\[", "$$")):
            config = re.search(r"<script>window.MathJax = .*?</script>", document)
            runtime = re.search(r'<script defer id="MathJax-script" src="([^"]+)">', document)
            if not config or not runtime:
                raise ValueError("Missing local math runtime")
            js = release.private_path(scratch.parent / html.unescape(runtime[1]))
            script = data_url(js.read_bytes(), "application/javascript")
            math = config[0] + f'<script src="{script}"></script>'
        return css[1], markup, math


def embed(markup, draft):
    assets = {}
    urls = {}

    def image(match):
        source = match[1]
        ref = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-materials/assets/([^/]+)", source)
        if not ref or not release.ASSET_ROUTE.fullmatch("/assets/img/trading-reflections/" + ref[1] + "/" + ref[2]):
            raise ValueError("Only private journal image references can be embedded")
        if source not in assets:
            file = release.private_path(draft.parent / source)
            if file != draft.parent / source:
                raise ValueError("Image escapes the draft's asset directory")
            data = file.read_bytes()
            if not data:
                raise ValueError("Empty journal image")
            mime = {".jpg": "jpeg", ".svg": "svg+xml"}.get(file.suffix.lower(), file.suffix.lower()[1:])
            urls[source] = data_url(data, "image/" + mime)
            assets[source] = dict(local_path=str(file), sha256=hashlib.sha256(data).hexdigest(),
                                  public_path_after_approval=f"/assets/img/trading-reflections/{ref[1]}/{ref[2]}")
        return f'src="{urls[source]}"'

    markup = re.sub(r'\bsrc="([^"]*)"', image, markup)
    for source in assets:
        markup = markup.replace(f'href="{source}"', 'href="#image"')
    return markup, list(assets.values())


def article_page(lang, meta, markup, css, math, slug):
    zh = lang == "zh"
    title = html.escape(meta["title_zh" if zh else "title"])
    description = html.escape(meta["description_zh" if zh else "description"])
    status = "本地预览 · 尚未发布" if zh else "Local preview · Unpublished"
    if zh:
        markup = re.sub(r'(<div class="reflection-body"[^>]+data-lang="zh"[^>]*) hidden(?:="")?>', r"\1>", markup)
        markup = re.sub(r'(<div class="reflection-body"[^>]+data-lang="en"[^>]*)>', r"\1 hidden>", markup)
    body = f"""<p class="status">{status}</p>
<div class="language" role="group" aria-label="Language / 语言">
<button data-lang="en" aria-pressed="{str(not zh).lower()}">EN</button>
<button data-lang="zh" aria-pressed="{str(zh).lower()}">中</button></div>
<h1>{title}</h1><p id="description">{description}</p>{markup}"""
    return page(lang, title, body, css, math, slug)


def x_page(manifest, draft, digest, css):
    _, packet, paths, fingerprint = load_packet(manifest)
    if packet.get("approved") or packet.get("status") == "posted" or packet.get("live_posts_sent"):
        raise ValueError("Only pending X packets can be previewed")
    if (packet["route"] != f"/projects/trading-reflections/{draft.stem}/"
            or packet.get("source_draft_sha256", digest) != digest):
        raise ValueError("The X packet and draft do not match")
    url = release.SITE + packet["route"]
    copy = html.escape(packet["text"]).replace(url, f'<a href="{url}">{url}</a>')
    body = f'<article class="post"><h1>@{packet["account"]}</h1><p>待确认 · 尚未发送</p><div class="copy">{copy}</div>'
    for item, path in zip(packet["images"], paths):
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("X image changed during rendering")
        body += f'<img src="{data_url(data, "image/png")}" alt="{html.escape(item.get("alt") or "")}">'
    return page(packet["language"], "X · Preview", body + "</article>", css), fingerprint


def build(draft, out, x_manifest=None):
    draft = release.private_path(draft)
    out = release.private_path(out, exists=False)
    if out.exists():
        raise FileExistsError("Use a new private preview directory")
    checked, content = release.inspect_draft(draft)
    digest = checked["sha256"]
    css, markup, math = render(draft, digest)
    markup, assets = embed(markup, draft)
    manifest = dict(drafts=[dict(path=str(draft), sha256=digest)], assets=assets)
    files = {"reviewed-website-manifest.json": json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"}
    for lang in ("en", "zh"):
        files[f"preview-{lang}.html"] = article_page(lang, content["metadata"], markup, css, math, draft.stem)
    review = None
    if x_manifest:
        files["x-preview.html"], review = x_page(x_manifest, draft, digest, css)
    if release.sha(draft) != digest or any(release.sha(a["local_path"]) != a["sha256"] for a in assets):
        raise ValueError("Draft or image changed during rendering")
    out.mkdir(parents=True, exist_ok=False)
    for name, contents in files.items():
        with (out / name).open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(contents)
    return dict(directory=str(out), files=list(files), draft_sha256=digest, images=len(assets), x_review_sha256=review)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--x-manifest", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.draft, args.out, args.x_manifest)))
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Portable preview failed: {error}\n")
