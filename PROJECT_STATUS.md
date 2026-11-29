# Project status: personal website

Runtian (Rexy) Miao's academic and quantitative research site: Jekyll + al-folio in
`Rexmiao/rexmiao.github.io` (source `master`, output `gh-pages`), served at
<https://rexy.levyquant.ai/>. Full rules live in [WEBSITE_SPEC.md](WEBSITE_SPEC.md),
[WEBSITE_SPEC.zh-CN.md](WEBSITE_SPEC.zh-CN.md), and the workspace `../SPEC.md`.

Last updated: 2026-11-29 (New York), including the approved X image-publication tooling sync. This file is
tracked but excluded from the Jekyll build in `_config.yml`, so it is never published
on the site. Update it when a task finishes. The Lévy Quant main site
(`levyquant.ai`, `levyquant-site/`) belongs to another session and is not covered here.

## Done on 2026-11-28 (all deployed and verified live)

Each commit below passed Deploy site, Prettier, both link checks, and
pages-build-deployment, and its pages were fetched live afterwards. The portrait and
its 480/800/1400 WebP files returned 200 after every deploy.

- **Domain.** The site moved to `rexy.levyquant.ai` (`d757944`). Old
  `rexmiao.github.io` URLs, including project pages such as `/pcr-market-watch/`,
  return 301 to the new host. HTTPS is enforced.
- **Demo links on `levyquant.ai` subdomains** (`631bc91`, `9e34bcb`, `44fe753`):
  - volatility.levyquant.ai
  - alphalab.levyquant.ai
  - option-chain-watcher.levyquant.ai (PCR live dashboard)
  - trading.levyquant.ai (order desk and terminal demo)
- **New project pages.**
  - Lévy Quant Daily Briefing (`d497d8d`, `af28fc5`, `b83c5f3`, `68debf1`, `96b2768`):
    a Pilot project, with an animated SVG pipeline diagram and wording that it is
    LLM-edited from selected public sources and sent automatically.
  - Lévy Quant Trading System (`38e7712`, `157485c`, `44fe753`): category Trading,
    with the verbatim paper-only status line, a linked order-desk screenshot, and
    real offline demo output. It also appears as a fourth homepage card in a 2 × 2
    grid.
- **UI.**
  - Every project with a live product uses the same launch panel below its status
    line (`69169e4`). An interim header-button version (`5d13522`) was reverted.
  - Every page links back to `levyquant.ai`: a header pill, a footer line, and the
    lab breadcrumbs (`f261b64`).
  - The brand is written "Lévy Quant" as two words in display text.
- **News.** Four short inline entries dated 2026-11-28 (`157485c`). The interim
  separate progress page (`6f24981`) was removed and now returns 404.
- **Trading Reflections.** Two bilingual entries: the GEX and Max Pain framework, and
  the November 27 QQQ/SPY 0DTE review (`f5c7339`). Long formulas no longer overflow
  on phones (`7dea4a4`).
- **Release tooling.**
  - A reusable approved-release worker (`883bd02`, `ef4d02a`).
  - X announcements (`c8e232d`). The OAuth connection succeeded and identity checks
    passed. The first two approved X posts were sent on 2026-11-29; see the record below.
- **Footer.**
  - `©` had been garbled into `漏`. It was restored, along with a garbled emoji
    comment in `_config.yml` (`7762b99`).
  - The name now appears once (`9f70110`).
- **Alpha Lab Training Guide.** It now lives inside the Research Lab at
  `alphalab.levyquant.ai/?view=guide`. The project page links it from the Launch
  Research Lab panel and the "Training Guide" section, and the old separate guide site
  is no longer linked (`11771e4`).
- **Hugging Face Lévy lab Space.** Republished by manual dispatch (latest run
  `46143437809`, source `f261b64`). The live Space has the new breadcrumb and footer.

## Done on 2026-11-29 (deployed and verified live)

- **News.** Phone alerts in the Trading System (`b4c1785`, date fix `057f831`). The
  site renders News dates in UTC, so give evening New York entries an earlier time.
- **Language.** Every page opens in English. The switch is an EN | 中 slider with EN on
  the left (`006e1fe`). A Chinese choice lasts only for the current tab, in
  `sessionStorage`; old `localStorage` keys are removed on load (`329763b`).
- **Homepage focus line.** It now reads: Quantitative Trading, Volatility Modeling,
  Artificial Intelligence, Large Language Models, Neuroscience, and MRI Studies
  (`006e1fe`).
- **Lab icon.** Both lab pages link the Lévy Quant icon (`favicon.svg`, a byte copy of
  the hub's), so the Hugging Face copy will stop showing the Hugging Face smiley. The
  personal site keeps its own favicon (`d52dd8f`, then the SVG swap).
- **Hugging Face Space.** Published directly with the `hf` command line from `7157f60`
  (Space commit `f88889f`). volatility.levyquant.ai now has the Lévy Quant icon, the
  EN | 中 slider and the tab-only Chinese choice, checked in a browser.
- **Homepage reorganized** (`9c0549d`): Selected Quantitative Projects, Academic
  Research (advisors and PICSL linked), Invited Peer Review, Selected Honors,
  Leadership ($6.6 billion Penn Connects 3.0 from Penn's PC3.0 Introduction),
  Selected Publications, then News. Text spans the card width; the hero links CV,
  Publications, Projects and News.
- **CV** (`9c0549d`, `6b49520`): Honors and Awards, Entrepreneurship and Ventures,
  expanded Leadership, degree dates without cities, personal email, and
  "Quantitative Research and Projects" with one value-focused line per project (no
  disclaimers in the CV, by the user's choice). The section list is a card.
- **Past honors in News** (`6b49520`): eight year-only entries (`_news/honor-*.md`).
- **CV project years** (user, 2026-11-29): Trading System 2025–present, Alpha Lab 2023–present, PCR Market Watch
  2024–present, Lévy Volatility Lab 2018–2019 (research began in the master's);
  Research Desk and Daily Briefing 2025–present. The user is a member of the World Elite Leaders Alliance (confirmed 2026-11-29).

## Trading Reflections X image workflow (2026-11-29)

- Four approved posts are live: two English summaries, the [Chinese QQQ/SPY three-image post](https://x.com/Rexy69492164/status/2126961670643683430), and the [Chinese GEX/Max Pain two-image post](https://x.com/Rexy69492164/status/2126969362510729304). Both image posts were read back with the reviewed attachment order.
- Reusable commands and recovery are in `bin/TRADING_RELEASE_QUICKSTART.md`: private full preview, explicit approval, reuse verified website evidence and existing media authorization, upload/post/read-back once, return the link. New graphics use only `levyquant.ai` branding.
- `trading_x_preview.mjs`, `trading_x_images.py` and `trading_x_auth.py` replace the date-specific private wrappers. The legacy text-only hook cannot send new posts. Confirmed receipts return offline; uncertain sends require reconciliation. No new post or repeated website QA is part of this source sync.
- Tokens and pending OAuth stay in Windows Credential Manager. Private packets, image assets and receipts stay outside the checkout. Only related reusable source, tests and documentation are synchronized; other working changes remain.

## Not done or not verified

- **Production build locally.** It is not reproducible: the local uglifier rejects
  `catch {}`. Local checks use `JEKYLL_ENV=development`. Production minification and
  PurgeCSS run only in CI, so check production-only behaviour on the live site.

## Next steps

1. After any edit under `labs/levy-volatility/`, publish the Space with the `hf`
   command line (stage script, then `hf upload`; see WEBSITE_SPEC). Content pushes
   do not publish it. The `publish-huggingface.yml` workflow is a fallback.
2. Keep both WEBSITE_SPEC files in sync with each content or UI change.

## Key files

- **Projects:** `_projects/runtian-*.md`; the homepage cards are the
  `quantitative_projects` list in `_pages/about.md`.
- **News:** `_news/*.md`, written as short `inline: true` entries.
- **Shared UI and styles:**
  - `_sass/_quant-site.scss` (launch panel, nav pill, terminal block, pipeline
    diagram)
  - `_sass/_quant-home.scss`
  - `_includes/header.liquid`
  - `_includes/briefing-flow.liquid`
  - `_layouts/page.liquid`
- **Domain and footer:** `CNAME`, plus `url` and `footer_text` in `_config.yml`.
- **Labs:** `labs/levy-volatility/`. They are also staged to the Space by
  `.github/scripts/stage_huggingface_lab.py`.

## How to publish

1. Build locally outside Dropbox, at low priority:
   `JEKYLL_NO_BUNDLER_REQUIRE=true`, `JEKYLL_ENV=development`,
   `jekyll build --lsi --disable-disk-cache --destination %TEMP%\rexy-site-preview`.
   Serve that folder with `python -m http.server` to check desktop, 375 px, and both
   themes.
2. Run the lockfile Prettier: `node_modules\.bin\prettier.cmd --check <files>`.
3. Stage only your own changes. Other sessions (Codex, release tooling) edit this
   checkout and the specs concurrently; when a shared file has someone else's hunks,
   stage `HEAD` plus your edits rather than the whole file.
4. Use GitHub Desktop's git with `-c core.autocrlf=false` and the GitHub CLI
   credential helper. The fine-grained token is scoped to this repository: Contents
   read/write, Actions read.
5. Wait for all workflows and Pages, then fetch the live pages before reporting.
6. Two things the token cannot do (HTTP 403): dispatching workflows and changing
   Pages settings. Do both on the signed-in GitHub web page.

## Pitfalls

- **GBK writes.** Windows PowerShell 5.1 `Get-Content`/`Set-Content` use the GBK
  code page. That is how `©` became `漏`. Write repository text only with explicit
  UTF-8 and LF, and scan for GBK-misread text after scripted edits.
- **Native-argument quoting.** PowerShell 5.1 mangles quotes and newlines in native
  arguments. Put multi-line Python and JSON in files, and pass commit messages with
  `-F <file>`.
- **Compressed Sass and `calc()`.** It drops the spaces around `+`/`-` inside
  `calc()`, so avoid arithmetic in `calc()`.
- **Deploy path filter.** `deploy.yml` skips commits that touch only `_sass/`.
- **CPU.** Keep it under 95%. Never build or serve into Dropbox, and stop servers and
  close browser tabs after checks.
- **Not live trading.** Never claim returns, live trading, or hosted trading for the
  Trading System. Keep its status line verbatim.

## Private X publication evidence

- English post receipts: `../.work/trading-reflections/pipeline-validation/2026-11-29-approved-x-posts.state.json`. Both are `posted`; it also preserves the completed website evidence for these articles. The first post survived a local receipt-write error; only the second was resumed.
- Chinese packets and confirmed receipts are in `../.work/trading-reflections/2026-11-29-qqq-put-x-preview/` and `../.work/trading-reflections/2026-11-29-gex-max-pain-x-preview/`. Preserve their approved bytes/order and never resend them. QQQ +$31,020; SPY -$11,250; combined +$19,770 before fees; card times are ET order-submission times.
- The earlier date-specific private senders and `durable_x_media_auth.py --send-approved` flow are historical. Use the tracked tools and current quickstart above. Existing media authorization is refreshable; callbacks 48731/48737/48749/48757 were user-confirmed saved. Reconnect only if required.
- This synchronization adds reusable guarded preview/publication/recovery, offline tests and current instructions; it creates no new X post. Historical image previews and receipts stay private.
