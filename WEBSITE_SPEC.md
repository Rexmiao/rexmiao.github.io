# Runtian Miao website specification

[简体中文](WEBSITE_SPEC.zh-CN.md) | **English**

Updated: 2026-12-05.

## Website and deployment

- URL: <https://rexy.levyquant.ai/>. The custom domain is set in the repository's
  Pages settings and in the root `CNAME` file; Cloudflare DNS for `levyquant.ai`
  has a DNS-only CNAME `rexy` → `rexmiao.github.io`. GitHub redirects the old
  <https://rexmiao.github.io/> address, including project pages such as
  `/pcr-market-watch/`. Keep `CNAME`, `url` in `_config.yml`, and `keep_files`
  in sync, or a deployment can clear the custom domain.
- Repository: `Rexmiao/rexmiao.github.io`.
- Framework/theme: existing al-folio/Jekyll.
- Source branch: `master`; generated publication branch: `gh-pages`.
- Deployment workflow: `.github/workflows/deploy.yml`.
- Ruby setup follows the latest patch of the `3.2` series, so newer GitHub runner
  images can use an available build instead of the retired `3.2.2` binary.
- Install ImageMagick before the build and verify that all three responsive
  portrait WebP files are nonempty. The image plugin can report success even if
  its `convert` executable is missing, so a green build alone is insufficient.
- The compiled-site link-check workflow uses the same Ruby `3.2` series,
  ImageMagick prerequisite, and responsive-image assertions as deployment. It
  checks out the triggering deployment's exact source SHA before rebuilding.
- Prettier checks remain enabled. Use Node.js `22` and `npm ci --ignore-scripts`
  with the committed `package-lock.json`, which pins Prettier `3.1.1` and
  `@shopify/prettier-plugin-liquid` `1.4.0`. Do not upgrade the formatters in CI.
  Format changed YAML, Markdown, and Liquid source with these versions before
  publication.
- Source link checking selects Markdown and HTML files using the Jekyll
  configuration's `include`, `exclude`, and output collections, excluding
  dependencies and unpublished template content. This also excludes the
  `_projects/3_project.md` Unsplash redirect through Jekyll configuration rather
  than treating it as the only file to skip. Check HTTP and HTTPS external links
  in the selected files; do not globally allow HTTP 401 responses.
- The separate compiled-site check validates generated internal routes offline,
  using `_site/` as the explicit base directory. Source checks validate external
  URLs; compiled-site checks resolve local links against the built website.
- Primary navigation: About, News, Publications, Projects, CV.
- `deploy.yml` runs only when `assets/**`, HTML, JS, Liquid, Markdown, or YAML
  files change. A commit that touches only `_sass/` does not deploy; include a
  triggering file (for example, this specification) in the same push.
- Production Sass output is compressed and removes the spaces around `+` and
  `-` inside `calc()`, which browsers then reject. Use plain lengths or
  `clamp()`/`max()` without arithmetic in `_sass/` rules.
- Edit repository text only with explicit UTF-8 I/O. Windows PowerShell 5.1
  `Get-Content`/`Set-Content` default to the system code page (GBK here), which
  once turned the footer's `©` into `漏` and garbled an emoji in `_config.yml`
  (introduced in c096af6, fixed 2026-11-28). After any scripted edit, scan for
  text whose GBK misreading of UTF-8 appears in the file.
- The footer template already prints "© Copyright YEAR Runtian Miao.", so
  `footer_text` does not repeat the name. It starts with "Part of Lévy Quant."
  (linked to <https://levyquant.ai/>), then "Powered by …".
- Every project with a live product uses the same `.project-launch` panel directly
  below its status line: a mint primary button, the host name in mono, and small
  secondary links. Header titles stay plain text. Current panels: Alpha Lab "Launch
  Research Lab" (alphalab), PCR "Open the Live Dashboard" (option-chain-watcher),
  Trading System "Open the Order Desk and Terminal Demo" (trading), Volatility
  Modeling "Open the Interactive Lab" (volatility), and Daily Briefing "Read the Lévy
  Quant Daily Briefing" (daily), all on `levyquant.ai`. Projects without a live
  product (Trading Reflections, Quick Annotator, HistoQC) have no panel.
- Every page links back to the Lévy Quant main site, <https://levyquant.ai/>. The
  header shows an outlined "Lévy Quant ↗" pill (`.nav-hub` in `_includes/header.liquid`)
  after the five primary entries; it is an external link, not a sixth page, and on
  phones it sits under a divider in the collapsed menu. The standalone Lévy lab
  pages start their breadcrumb with "Lévy Quant" (`.crumb-hub`) and link it in the
  footer; republish the Hugging Face Space after changing them.

Retain the existing URL, hosting, and theme. Build and verify the website before
claiming that changes are published. Verify both the deployment result and the
live page after a source update.

The lab has a separate Static HTML target on Hugging Face, `Rexymiao/levy-volatility-lab`.
`.github/workflows/publish-huggingface.yml` stages an explicit set of the lab's
public files and uploads to that Space. Configure a repository-scoped Trusted
Publisher for `Rexmiao/rexmiao.github.io`, branch `master`, and workflow
`publish-huggingface.yml`. GitHub Actions receives a short-lived credential at
run time. The Static Space uses precomputed results.
Both lab pages link the Lévy Quant icon (`labs/levy-volatility/assets/favicon.svg`,
a byte copy of the hub's `levyquant-site/docs/assets/favicon.svg`) with
`type="image/svg+xml"`, so the Hugging Face copy does not show the Hugging Face
smiley. The staging script copies it unchanged. The personal site itself keeps its
own `assets/img/favicon.ico` (user, 2026-11-29).

The preferred way to publish the Space is now the `hf` command line, without
the GitHub button (user, 2026-11-29). Commit and push the lab change first,
then, from a clean checkout of that commit, run
`python -I -X utf8 .github/scripts/stage_huggingface_lab.py --revision <full SHA> <empty folder>`
followed by `hf upload Rexymiao/levy-volatility-lab <folder> . --type space
--commit-message "Publish volatility lab from <short SHA>"`. Check `hf auth whoami`
first; the user signs in, and the token never goes into a file. Then verify
<https://volatility.levyquant.ai/>. The workflow remains as a fallback.

Public demo links use the custom `levyquant.ai` domains that are attached to the
Spaces on Hugging Face: <https://volatility.levyquant.ai/> for
`Rexymiao/levy-volatility-lab` and <https://alphalab.levyquant.ai/> for
`Rexymiao/alpha-trading-lab`. Confirm them with
`hf spaces list --author Rexymiao --expand runtime --format json`; each domain
must show `"stage": "READY"` before the site links to it. Hugging Face project
pages (`huggingface.co/spaces/...`) stay as they are. Display text writes the
name as "Lévy"; ASCII `levy` stays only in URLs, paths, ids and code.

## Content baseline

The user-supplied `Resume202611220310.docx` is the source for Runtian Miao's research
profile, education, professional experience, skills, scholarly output, peer review,
leadership, university service, and research support environment. The user also
supplied the replacement portrait stored at `assets/img/runtian-miao.jpg`.

- Name: Runtian Miao. Homepage heading: Rexy (Runtian) Miao. Navigation brand:
  Rexy Miao.
- Position: Ph.D. Candidate, Applied Mathematics and Computational Science,
  University of Pennsylvania.
- Homepage contact links: `rexmiao@sas.upenn.edu` and `miaoruntian1997@gmail.com`.
- Google Scholar ID: `A5aYtioAAAAJ`.
- ORCID: `0000-0002-2754-2630`.
- ResearchGate profile setting: `Runtian_Miao2`.
- GitHub: `Rexmiao`.
- Hugging Face: `Rexymiao`, <https://huggingface.co/Rexymiao>, linked in the
  homepage social icons.
- X: `@Rexy69492164`, <https://x.com/Rexy69492164>, confirmed by the user's
  supplied screenshot.

The homepage presents a quantitative research profile with a dark, grid-lined
hero. Beside the primary "Explore Quantitative Projects" button, the hero links
View CV, Publications, Projects, and News. The portrait has compact social icons
and two clickable email links displayed with uppercase `AT` and `DOT` separators.
Homepage sections, in order (user, 2026-11-29):

1. **Selected Quantitative Projects**: the project cards and "Browse All
   Quantitative Projects". The hero button links `#selected-quantitative-projects`.
2. **Academic Research**: two short paragraphs and a sentence on varsity track and
   half marathons, then a bold "Research Interests" list and the CV/publications
   link. It names and links the advisors: James C. Gee (PICSL member page) in the
   Penn Image Computing and Science Laboratory (PICSL about page); Weihong Guo,
   Professor and Chair of Applied Mathematics at Case Western Reserve University
   (undergraduate research); Wojbor A. Woyczynski (master's research; the department
   memorial page, since he died in 2023); and Anant Madabhushi, who led CCIPD when
   the user built Quick Annotator (his current Emory lab page, because the old CCIPD
   address now redirects to a renamed center). It also links AMCS, Penn, Quick
   Annotator, HistoQC, and the [WRDS introduction](https://research-it.wharton.upenn.edu/data/wrds/).
3. **Invited Peer Review**.
4. **Selected Honors**: reverse-chronological, with official links only where a
   live official page was verified (MiraclePlus "formerly YC China" with YC linked,
   Shenzhen Capital Group, AACYF, MICCAI with its full name, Penn SAS, NSF REU, and
   the CWRU sustainability student-research page for SURES). InnoPioneers U35 and
   TEDxSinanRoad have no link. MICCAI is a conference and has no impact factor; the
   award was at its Computational Pathology workshop.
5. **Leadership**: Penn Quakers Venture Club president (nearly 10,000 WeChat
   subscribers, a 6,000-member WeChat community); Student Representative to the
   Board of Trustees and University Council committees (shared governance; advised on
   the $6.6 billion Penn Connects 3.0 plan, the total investment stated in Penn's
   official PC3.0 Introduction); GAPSA Vice President for Finance (about $3.5 million
   budget, a team of about 20); Wharton China Finance Association cofounder. Startup
   cofounder roles are ventures, not leadership, and stay off the homepage.
6. **Selected Publications**, then **News** last.

Homepage paragraphs and lists span the full content width, the same as the
project cards (`_sass/_quant-home.scss` overrides the site-wide 76ch measure).

The CV (`_data/cv.yml`) follows the same facts. Research Profile ends with a
"Research interests" line (there is no separate Research Interests section).
Education lists dates without cities: Ph.D. Aug 2021–present; M.A. 2021–2024; M.S.
2016–2018; B.S. 2015–2018. Honors and Awards (`#honors`), Entrepreneurship and
Ventures (`#ventures`: Aethorion AI, Sep 2024–Jan 2026, partners unnamed but the
listed partner's RMB 5 billion market capitalization stated; Satori, Jun 2024–Dec
2025, one line), and Leadership and University Service (`#leadership`) carry the
full entries. WRDS work starts Jun 2026. General Information lists the academic and
personal emails. Time-table rows show no building icon before the institution. "Quantitative Research and
Projects" (`#quant-projects`) lists the Trading System, Alpha Lab, PCR Market Watch,
Lévy Volatility Lab, Research Desk, and Daily Briefing (Trading System 2025–present,
Alpha Lab 2023–present, PCR 2024–present, Volatility Lab 2018–2019, Research Desk and Daily Briefing 2025–present), then the master's research. The CV is the user's
self-presentation (user, 2026-11-29): each project gets one sentence on the value it
brings to traders and readers, linked to its live site, without disclaimers such as
"not original research" or "not investment advice"; those stay on the project
pages. Never imply live trading or returns (the Trading System line says it runs
on a moomoo paper account). The CV section list is a card with an "On this page"
label and a mint marker on the current section. The CV page header shows the
`layer` line "Runtian (Rexy) Miao", the heading "Curriculum Vitae" (`heading`
front matter; the navigation label stays "CV"), and the `cv_focus` chips Applied
Mathematics, Computational Science, Biomedical AI, and Quantitative Research.
Entrepreneurship and Ventures starts with "Founder, Lévy Quant" (2026–present,
linked to levyquant.ai). Technical Skills includes "AI and Developer Tools" (Claude
Code, OpenAI Codex, Cursor, Grok; VS Code, Git and GitHub Actions, Hugging Face
Spaces, Cloudflare). The
Publications page heading for posters is "Conference Presentations".

The navy and mint quantitative theme uses the shared Jekyll palette, grid,
header, navigation, and card styles across the personal site. The two standalone
Lévy pages use the matching palette and chart colors. Dark is the default and
the theme control cycles dark, light, and system. The Jekyll and Lévy pages on
this origin store explicit choices under `quant-theme`. Preserve explicit older
light and dark settings. The CV uses light paper colors in print.

Typography uses IBM Plex Sans for text and IBM Plex Mono for labels, dates,
and tags. They are loaded from Google Fonts in `_includes/head.liquid` and set
through `--global-sans-font` and `--global-mono-font`. Chinese text falls back
to the system Chinese face. The two Lévy pages load the same pair. The content
column is 1080 pixels wide (`max_width` in `_config.yml`), and the Projects
grid uses three columns at that width.

Headings, short subtitles, button labels, and card link titles use Title
Case (for example, Quantitative Research and Projects). Longer descriptive
sentences keep sentence case. Mint is reserved for clickable elements and
data: the homepage identity line, page layer labels, and the tagline bar use
the light text color, and card top edges stay neutral until hover.
The tagline bar (`research_focus` in `_pages/about.md`) reads: Quantitative
Trading, Volatility Modeling, Artificial Intelligence, Large Language Models,
Neuroscience, and MRI Studies (user, 2026-11-29). Below it, a quieter
"Beyond research" line (`beyond_research` front matter) lists, in Title Case:
Varsity Track Runner · Half Marathon Runner · NASM Certified Personal Trainer
(linked to nasm.org). Each CV "On this page" entry carries a small Font Awesome
icon chosen by its slugified anchor in `_sass/_quant-site.scss`; because the
list is built in the browser, `purgecss.config.js` safelists `toc-sidebar`
selectors so production keeps those rules. Images inside
post articles never exceed the article width (overriding the theme's `90vw`
rule), and a paragraph that holds only an image spans the full content column.

Shared UI components live in `_sass/_quant-site.scss`. Page headers can show
a mono layer label above the title. Project overviews show `Project overview ·
<category>`, resource pages show `Project resource` or their `layer` front
matter, and Trading Reflections entries show `Trading reflection · Article`.
Project cards show a `status` chip from front matter and an **Overview** row.
Resource links carry a kind tag from `resources[].kind`: `demo`, `data`,
`article`, `code`, or `site` (rendered as Demo, Data & method, Article, Code,
and Project page). The Trading Reflections card links its latest published
entry automatically through `latest_entries_from: trading_reflections`. The
Projects page explains the tags in a legend that is hidden on phones. The
homepage cards use the same tags through `status` and `resource_kind` in
`_pages/about.md`. Homepage email addresses break only between the mailbox
and the `AT …` domain part. On phones the portrait sits beside the contact
details so the project cards begin within the first screen.

`assets/js/quant-hero.js` draws a decorative canvas behind `.quant-hero` and
`.post-header`. The homepage hero reserves a strip below its content for a
seeded, simulated mean-reverting path with jumps, labeled **Simulated Lévy–OU
path**, over a Vietoris–Rips complex of drifting points whose distance
threshold breathes like a filtration. Page headers set `data-backdrop` in
`_layouts/page.liquid`. Listing pages (News, Publications, Projects, CV) show a
rotating wireframe torus with its meridian and longitude generators
highlighted. Project, resource, and reflection pages show the path. The script
measures where header text ends and draws only to its right. When a long
subtitle leaves no room, the path becomes a thin trace along the header's
bottom edge. Jumps and one-sample spikes on the path fire short spark bursts
with a vertical flash and an expanding ring, and spike tips carry a small
glint. Rips vertices twinkle, and a spark with a fading tail travels along each
torus generator. A warm secondary color, `--global-spark-color`, is used
only in these animations: most jump sparks, the jump flash, one generator
spark, and some twinkles. Ambient glints also twinkle around the path. The
homepage label sits on a small solid backing so the path never obscures it.
Header drawings are omitted below 600 pixels. Header subtitles on
News, Projects, and Publications use Title Case.
The canvas is `aria-hidden`, follows the theme switch, pauses when off-screen
or in a hidden tab, renders a static frame for `prefers-reduced-motion`, and is
hidden in print. Cards and hero content use short entrance and hover motion,
also disabled for reduced motion. Every Jekyll page has a **Skip to content**
link. The active navigation item has an underline marker, and body links in
articles are underlined. Text contrast meets WCAG AA in both themes. The
standalone Lévy pages begin their breadcrumb with **Rexy Miao**, which links to
the homepage.

Do not infer missing degree dates, graduation, manuscript acceptance, personal
grant ownership, or investment performance. Preserve the 2026 npj Dementia
manuscript's under-review status and the ISFTD 2026 poster's accepted status.
Treat the Quick Annotator journal article and preprint as versions of one work.

## News and social updates

Enable the homepage News section through `_pages/about.md` and the announcements
setting in `_config.yml`. The News navigation entry opens `/news/`, which lists
the published news collection and links to the verified X account.

The first current update is `_news/website-update.md`, dated 2026-11-25 in the
user's America/New_York timezone. It reports the actual CV, publications, and
quantitative project portfolio update, with links to the relevant pages. Keep
template announcements excluded; do not invent publication dates or research
milestones. Add new verified milestones as dated entries in `_news/`. The
homepage shows up to five recent items and `/news/` lists all entries. News items
are short `inline: true` paragraphs with links, not separate pages. When one day
has several updates, split them into several entries with the same date and
different times (later time sorts first); 2026-11-28 has four: the Trading System
release (status line verbatim), the new domains, the Daily Briefing project, and
reflections and app updates. The user may ask for one combined entry instead:
2026-11-29 is a single sentence (`_news/updates-2026-11-29.md`) linking the two
new Trading Reflections, the Research Desk launch, and the new Lévy Quant hub
sections (user, 2026-11-29). 2026-11-30 likewise has one combined entry
(`_news/updates-2026-11-30.md`) after the Treasury note: two Trading
Reflections, the PCR Market Watch event calendar, the Trading System's first full
paper session (paper trading only), and new Research Desk briefs. Every claim must be backed by a commit or release
made that day. The archive covers the CV's seven conference and symposium records from 2018 to 2026,
including the CWRU SURES presentations, Swiss Society of Pathology abstract,
three Penn Pendergrass posters, and the 2024 and 2026 ISFTD posters. The 2024
entry records attendance in Amsterdam and the program's listing of the user as
presenting author of Poster P159. Label the accepted 2026 ISFTD poster by its
program status. Use `date_label` for entries
with only month-level precision. The date in their front matter sorts the
entry by month. The American Journal of Artificial Intelligence reviewer
appointment is listed on November 24, 2026, with a term through November 24,
2029, and a link to the publisher's public reviewer roster.

The 2026-11-30 Treasury and Credit Conditions update
(`_news/treasury-credit-research-2026-11-30.md`) is one short English inline
announcement, following the existing News style, linking to the [Research Desk note](https://research.levyquant.ai/?note=us-rates-credit-2026-11-30).
The full 2Y/10Y Treasury yield, term-spread and high-yield credit-spread analysis,
including its conditional implications for equities and a reusable analysis skill,
belongs in the Research Desk. The homepage carries only this summary link, without
point-in-time figures, private positions or trade instructions. Publish the News
entry only after the exact bilingual research has been reviewed and the destination
has been verified live.

Past honors also appear as News (user, 2026-11-29), one inline entry each, with
`date_label` set to the year only, because only years are known; `date` only sorts
them. Within a year their order is approximate. TEDxSinanRoad (Dec 2024) is shown as
2024 to match the other honors. The NSF REU and SURES entry shows May 2018, the
month the user gave. Files: `_news/honor-*.md`. A single summary entry,
labeled 2021–2023, records the Board of Trustees representative role
(`_news/board-of-trustees-2021-2023.md`); the user chose one summary instead of
per-meeting entries. The World Elite Leaders Alliance entry reads "Appointed a
member".

The 2026-11-27 quantitative project update covers the verified daily market-news
email test, the local options-positioning prototype and research plan, and Alpha
Lab's beta comparison, local five-minute backtest, and data-workflow page.

## Invited peer review

The About and CV pages use the same official journal or publisher links in
their peer review sections. About highlights available Journal Impact Factors
(JIF) and review counts and links to `/cv/#peer-review`. The homepage lists the
American Journal of Artificial Intelligence peer reviewer role. The CV shows
its dates as November 24, 2026 to November 24, 2029. News describes the
appointment term. This entry carries no review count.
The 36 completed reviews include revision rounds. Manuscript counts belong in
the CV.
Keep the one _NeuroImage_ collaborative review and _The Journal of Pathology:
Clinical Research_ reviewer-pool membership separate from that total.
Keep manuscript details private. The 2025 JIFs come from the 2026 edition of
Journal Citation Reports. Its [public table](https://www.niic.nsc.ru/phocadownload/publications/2025/JCR_JournalImpactFactor_2026.pdf)
labels columns by release year.

## Project portfolio

Projects are listed at `/projects/`, with category jump links, responsive cards,
and individual pages with return navigation. Display each card's original
title casing. Use the primary theme text color for project descriptions in
light and dark modes.

Project cards link to their overview and expose shortcuts to selected resources
from the card's `resources` front matter. The breadcrumb shows Projects, the
category, the project, and the current resource or article when applicable.
Category crumbs link to the existing section anchors. Jekyll resource pages set
`project_parent` to their overview URL. Trading Reflections entries inherit it
from their collection. The standalone Lévy lab and methodology show the same
hierarchy in their own bilingual navigation.

AI Education is a separate category for independent personal projects. Its first
entry, Little Chinese Adventurers, is a family Mandarin-learning game at
`/projects/little-chinese-adventurers/`, with public source at
`Rexmiao/little-chinese-adventurers`, a Windows EXE under GitHub Releases,
and links to `SPEC.md`, `DESKTOP.md`, and `BUILD.md`. It combines 24 authored
story-based missions, hands-on interactions, three selectable offline narration
voices, and tracing practice for seven simple Chinese characters. AI supports
development and pre-generated narration; the game does not claim adaptive AI,
pronunciation assessment, or handwriting recognition.

The project page's primary action is `Play in Browser`, pointing to the public
browser trial at `https://rexymiao-little-chinese-adventurers.static.hf.space`. Hosting is the personal public static Space `Rexymiao/little-chinese-adventurers` on Hugging Face; source and Windows releases remain on GitHub. Its Projects card lists `Play Online` first
as a demo resource and retains Windows Download, Source Code, Product Specification,
and Build the EXE. The browser trial has the same authored missions, three voice
packs, hands-on activities, and handwriting playground without an EXE install.
Game and audio loading require an internet connection; this does not add a PWA
offline cache. Progress is local to each browser and device. Browser and desktop
saves do not sync automatically; parent JSON export/import transfers backups.
The existing Windows release and build instructions remain available.

The Projects navigation includes `AI Education` and labels that section
"Independent personal projects for family learning and education." The project
page sets `independent_project: true`. For that page only,
`_includes/footer.liquid` omits the "Part of Lévy Quant" affiliation text while
retaining the personal copyright and hosting credits. The existing header's
ordinary link to the hub remains navigation. Other pages, categories, primary
navigation, domain, and deployment behavior retain their existing settings.

| Project                                        | Detail page                             | Category              |
| ---------------------------------------------- | --------------------------------------- | --------------------- |
| PCR Market Watch                               | `/projects/pcr-market-watch/`           | Quantitative Research |
| Alpha Lab                                      | `/projects/alpha-lab/`                  | Quantitative Research |
| Volatility Modeling with Lévy and OU Processes | `/projects/volatility-modeling/`        | Quantitative Research |
| Trading Reflections                            | `/projects/trading-reflections/`        | Trading               |
| Quick Annotator                                | `/projects/quick-annotator/`            | Research Software     |
| HistoQC                                        | `/projects/histoqc/`                    | Research Software     |
| Little Chinese Adventurers                     | `/projects/little-chinese-adventurers/` | AI Education          |

Trading Reflections is the user's personal trading journal. The archive lists
published, dated entries newest first and links back to `/projects/#trading`.
Each entry has a full article page and a return link. Draft outside the checkout
in `../.work/trading-reflections/YYYY-MM-DD-short-title.md`, using
`TRADING_REFLECTION_TEMPLATE.md`. Only after user approval, prepare the specific
version in `_trading_reflections/` with `published: true`. Private notes and
unapproved drafts must stay outside the public repository; `published: false`
only prevents site output, not GitHub source disclosure.
The template is excluded from the site build. Drafts and future-dated entries
stay out of the generated archive and article pages. The user's first approved personal entry is
_一笔标普 500 Put 对冲的仓位复盘_, dated November 26, 2026, at
`/projects/trading-reflections/2026-11-26-sp500-put-hedge/`.

Trading Reflections are English-first. A bilingual entry sets English `title`
and `description` plus `title_zh` and `description_zh`, and wraps each body in
`<div class="reflection-body" data-lang="en|zh" markdown="1">` with the Chinese
block `hidden`. The layout then shows an **EN / 中** language slider beside the
date. It swaps the body, title, summary, and tab title, and keeps the choice
for the current tab under `reflection-lang` in `sessionStorage`. The first entry now has the English title
_Position Review of an S&P 500 Put Hedge_ over the user's original Chinese
text. The user approved the English translation as written on 2026-11-27.
Future bilingual entries need the same review of the English before
publication.

Language rule (user, 2026-11-29): every page defaults to English, and Chinese
is the second option. Where a page has both languages, the switch is a slider
with **EN** on the left, selected by default, and **中** on the right: a pill
with a thumb that slides between the two ends. This applies to Trading
Reflections (`.lang-switch`, which keeps its two `button[data-set-lang]`
elements for the release tooling) and to the Lévy lab and data-methodology
pages (`.language` with `data-lang` and two `.language-option` spans). A saved
Every new visit opens in English, never in the browser's language. A Chinese
choice lasts only for the current tab: it is kept in `sessionStorage`
(`reflection-lang`, `levy-lab-language`), so a refresh or in-site link stays in
Chinese, but closing the tab returns to English. Pages remove any old
`localStorage` language key on load. A `?lang=zh` link may open Chinese but is
never written to permanent storage. Under reduced motion the thumb moves
without animation.

The dedicated Trading Reflections chat follows `bin/TRADING_REFLECTIONS.md`.
`ruby bin/trading_reflections.rb new|check|prepare` reuses the bilingual template
with Ruby's standard library and no API calls. It creates UTF-8/LF drafts,
checks metadata, date/filename consistency, placeholders and language containers,
and returns a compact report with the article URL and SHA-256. `prepare` requires
the reviewed hash after explicit user approval, refuses overwrites, and creates
a local publication file; it never commits, pushes, or deploys. Hash equality
identifies the draft version and does not authorize publication. Routine drafts
need only targeted reads and lightweight checks. Actual publication retains the
required formatter, build, link, deployment, live archive/article, and portrait
checks. The November 28 workflow setup is local only; no article was published.

`ruby bin/review_trading_reflections.rb draft.md [draft.md ...]` renders offline
bilingual review HTML using the existing Kramdown dependency. Drafts retain
final publication image URLs under `/assets/img/trading-reflections/YYYY-MM-DD/`,
which the preview maps to private `YYYY-MM-DD-materials/assets/` files beside the
drafts. Copy only reviewed assets after approval; exclude raw workbooks, chat
screenshots, rejected variants, and private audit files from publication.

Use LaTeX for journal equations: Kramdown inline `$$...$$` and separate-line
display delimiters. Offline review renders them with a checksum-pinned MathJax
3.2.0 SVG runtime in private `.work/trading-reflections/.review-runtime/`, cached
once from the same version the website uses. Do not publish that private runtime;
published articles use the existing MathJax configuration. Label observation
times and contract expirations separately.

Each displayed journal equation is followed by a bilingual intuitive explanation
in `aside.reflection-intuition`. Input, effect, and limitation labels use blue,
mint, and amber accents with accompanying text. Hypothetical examples never
become trade facts. The shared component stylesheet and offline preview both
style these blocks; light/print colors remain legible. Publish the approved
style dependency with the approved articles.

### Approved journal release on November 28, 2026

The user approved both bilingual November 27 notes and their 17 selected images:

- `/projects/trading-reflections/2026-11-27-gex-max-pain-framework/`: cross-index,
  cross-expiration and repeated-observation framework; signed GEX and Max Pain
  formulas, intuitive examples, GOOG scope comparisons, and verified research links.
- `/projects/trading-reflections/2026-11-27-qqq-spy-0dte-execution/`: the November 26
  evening plan and November 27 same-day-expiry QQQ/SPY execution review, including
  filled prices, order-submission times, partial exits, and gross premium returns.

Assets are binary PNGs under `assets/img/trading-reflections/2026-11-27/`.
English chart images are explicitly localized illustrations; original Chinese
screenshots remain the numeric evidence. Include only the reviewed images,
retain contract quantities as approved, and exclude chats, raw Excel, rejected
variants and private audit/runtime files. Each language has four intuitive
formula explanations in the framework note and one in the execution note.
The archive and project card derive their entries from the existing collection.
Publication follows the existing `master` to `gh-pages` workflow and must be
verified live for math, images, language controls, navigation, and portraits.

The existing homepage WRDS root link repeatedly timed out during the release
link check. It now uses Wharton Research-IT's verified WRDS introduction page at
`https://research-it.wharton.upenn.edu/data/wrds/`; the check rules remain unchanged.

Mobile live verification found that a wide MathJax formula could expand the
page. Reflection display formulas now scroll inside their own bounded
`mjx-container`. A narrowly scoped, preserved PurgeCSS comment retains that
rule because MathJax creates its elements after static content scanning.

Trading Reflections use a shared left-aligned reading column up to `60rem`: body paragraphs and lists fill the column, while images and figure captions stay within the same width. This overrides the general `76ch` paragraph cap and viewport-sized image rule only inside reflection bodies. Existing table and formula scrolling remains scoped to its own container. The dedicated `_sass/_trading-reflections.scss` is imported after `quant-site`.

### Approved reflection on November 29, 2026

The user approved the bilingual entry _How I Read the Tech Pullback: A Bottoming
Thesis Needs an Entry Signal_ at
`/projects/trading-reflections/2026-11-29-market-bottom-confirmation/`, with four
original PNG assets (two charts, each in English and Chinese) under
`assets/img/trading-reflections/2026-11-29/`. It attributes the starting framework
to Mark Newton's November 24 TheStreet interview, then separates the author's
interpretation, historical-statistics limits, entry confirmation and instrument
choice. Sector returns are the November 24 USD MTD total-return snapshot;
SPX daily closes end November 27. Nvidia's pending Q3 Form 10-Q is explicitly
dated to the November 29, 09:12 ET SEC-record check, with the earnings release
distinguished from the formal filing. Figures show no forecast path and are
branded only `levyquant.ai`. Research snapshots and review material stay private.
Website publication is approved; X requires a separate full-image-packet review.

The user also approved _Kelly Sizing: A Ceiling, Not a Target_ at
`/projects/trading-reflections/2026-11-29-kelly-position-sizing/`, a formula-led
note with no images and no trade or return claims. Its main text gives each result
with every symbol defined and an intuition aside; full derivations, worked examples
and long tables sit in collapsible
`<details class="reflection-derivation" markdown="1">` blocks with a `<summary>`
label, mirrored in both languages. It closes with practical takeaways and a
seven-step sizing procedure, each step with its formula and a hypothetical example.
Website publication is approved; X requires a separate full-image-packet review.

### Reusable approved-publication worker

News uses root-relative links for the personal site's current and former hosts; X retains full canonical article URLs. `bin/news_preflight.py` validates selected News in release planning and again before public writes, allowing only planned or Git-HEAD-published Reflection targets. All News is checked offline in Deploy site, and generated local targets must exist and be nonempty before deployment. Focused offline link and release regressions are mandatory there, including script-only changes. Keep external-source and exact-commit compiled-site link checks intact; never rely on a not-yet-deployed new article's live URL as the pre-publication test. Only the related source files are committed, with other work and existing X receipts preserved.

`bin/TRADING_RELEASE_QUICKSTART.md` is the routine publishing entry point.
`python bin/trading_release.py plan|publish|resume|verify` generalizes the release:
discover selected images, freeze approved content hashes, prepare UTF-8/LF
articles and binary assets, commit only selected files, guard `master`, and wait
for the exact source and generated commits' five required workflows. The native
connector verifies installation access before the existing narrow CLI transport
is used. There is no new login, broad token, force-push or global Git setting.

Private state and compact reports allow resuming interrupted releases without
duplicate commits/pushes. All workflow, HTTP/hash and browser checks must pass
before publication is reported. The browser worker supports arbitrary batches,
zero-math notes, bilingual persistence, lazy images, themes and mobile overflow.
Reuse installed tools and successful steps; only inspect detailed failures when
necessary. A stored hash is content identity, not independent permission.

### X announcements (English default; connected locally)

The user confirmed `@Rexy69492164`, one English summary and a canonical
`https://rexy.levyquant.ai/` article link per future article, unless another
language is requested. Every new post includes images. Show the exact formatted
copy, all images in sending order and the link before approval; changed content
requires review again. Joint website/X approval covers only that full version.
New image branding uses only `levyquant.ai`, without personal names; preserve
historical approved packets unchanged.

The tracked reusable path is `bin/trading_x_preview.mjs` →
`bin/trading_x_images.py inspect|publish|reconcile`. Preview and inspect work
offline with private manifests and ordered PNG hashes. The explicit approved
hash and a completed verified website-release state are required to publish.
For new articles, use website `plan --no-x`, publish/verify once, then send the
approved image packet. Existing articles reuse saved website evidence. Normal
sends reuse the existing Windows Credential Manager authorization and automatic
refresh; no callback, repeated consent or repeated website QA is required.
Uploads and inflight state are saved privately before POST. A global packet-hash
index and publication lock prevent duplicates; confirmed receipts return their
original links offline. Unknown results require reconciliation. Read-back checks
author, exact expanded text/link, photo count and order. The legacy text-only
hook is read-only and returns `needs_image_packet` for new posts. `verify` never
posts and old plans receive no automatic backfill. Social failures remain
separate from website success. The client checks actual upload bytes against the
approved image hash before sending.

Two approved English posts and the [Chinese QQQ/SPY three-image post](https://x.com/Rexy69492164/status/2126961670643683430)
and [Chinese GEX/Max Pain two-image post](https://x.com/Rexy69492164/status/2126969362510729304)
were sent on November 29, 2026. Both image posts were read back with their
reviewed photo order. Private drafts, images, manifests and receipts stay outside
the checkout; GitHub tracks only reusable code, tests and instructions.

Exceptional reconnection uses `bin/trading_x_auth.py prepare|listen|exchange`;
it never sends a post. The public Native App uses OAuth 2.0 PKCE and scopes
`tweet.read tweet.write users.read offline.access media.write`, without a client
secret. Tokens, actual granted scopes and recoverable pending PKCE state stay
only in Windows Credential Manager. The helper defaults to
`http://127.0.0.1:48731/callback`, with backups 48737/48749/48757; the user
confirmed saving these in X Developer Console, not an independent API read-back.
Verify the exclusive listener before opening authorization and preserve other
programs. Local and saved URIs must match exactly. `reset-pending` clears only
pending state; URI changes use matching `--redirect-uri` on prepare and
listen/exchange. Pending state lasts up to 24 hours across process exit; fresh
codes must still be exchanged immediately. Never save/log codes, full redirects
or secrets. The previous 8766 URI remains compatible for recovery.

Commands, packet schema and recovery are in `bin/TRADING_RELEASE_QUICKSTART.md`.
Local preferences and legacy copy drafting remain compatible, but neither a hash
nor a text plan grants approval. The worker never buys credits or enables
automatic recharge. Consult [X OAuth documentation](https://docs.x.com/fundamentals/authentication/oauth-2-0/authorization-code)
and [API pricing](https://docs.x.com/x-api/getting-started/pricing) for current
service details.

Lévy Quant Trading System (`/projects/levyquant-trading/`, category Trading,
importance 0, status "New · Paper trading") describes the open-source
`Rexmiao/levyquant-trading` repository (MIT, public since 2026-11-28): a local U.S.
stock trading back end on a moomoo paper account with alert-only,
confirm-before-send, and automatic modes, user-set limits, synthetic stops, and
broker reconciliation. Keep its status line verbatim: "Paper trading only. Live
trading is not implemented. Early stage: most behavior is verified by offline tests,
not yet on the real service." The primary link is the order desk demo at
<https://trading.levyquant.ai/> (static Space `Rexymiao/levyquant-trading`, owned by
the trading session), with GitHub and both READMEs as secondary links. Describe
the demo as running the system's own order rules in the browser with made-up
prices, not a trading record, with no broker, account, or market data; show its
screenshot (`assets/img/projects/levyquant-trading-order-desk.webp`) linked to it.
Never claim returns, live, production-ready, or hosted trading, and add no CI
badge. The homepage card's resource is the demo. The
homepage shows it as a fourth card beside Alpha Lab; with four cards the grid
switches to 2 × 2 (`_sass/_quant-home.scss`). The project page is kept short. Its
launch panel links the English README and setup (`#set-up`) and the Chinese README.
Because the system has no graphical interface, a `.terminal-shot` block shows the
real, trimmed output of `python -m trading_system.demo` (fake broker, generated
data), labeled as such. Reproduce it from a fresh clone outside Dropbox if the demo
changes. On this site the brand is written **Lévy Quant**, as two words, in display
text; URLs, domains, and repository names keep ASCII `levyquant`.

Lévy Quant Daily Briefing (`/projects/levyquant-daily/`, status Pilot, Quantitative
Research, importance 4) links to <https://daily.levyquant.ai/> and the public
`Rexmiao/levyquant-digest` repository. It must say plainly that the briefing is
not original research: content is collected automatically from public sources,
and edited and translated with a large language model (LLM). Daily editions are produced and emailed
automatically; what the user reviews is the choice of sources and the editing
method, so do not claim each edition is reviewed before sending, and keep source
and method details brief. State its purpose as helping readers follow recent quantitative research and
market-moving macro news for better-informed trading decisions, and keep the
"not investment advice" note. Do not add subscriber counts or performance claims.
Keep it off the homepage cards until the first public edition is published.
Below the status line, a `.project-launch` panel (styled in `_sass/_quant-site.scss`)
gives a large **Read the Lévy Quant Daily Briefing** button to the briefing site, the
domain in mono, and a **Browse past editions** link. Reuse that panel for any project
page whose main destination is its own external site.
Under **How Each Edition Is Made**, `{% include briefing-flow.liquid %}` draws an animated
SVG/SMIL pipeline (selected sources → LLM hub → EN/中文 sheets → email fan-out) with mint data
particles and warm delivery sparks. Every `animateMotion` uses a `begin` ≤ 0 so no
particle waits at the SVG origin, the SVG clips to its box, and the inline script
pauses it off-screen, in hidden tabs, and under reduced motion (still frame at 1.1 s).
The SVG `title` is a short label; the figcaption is its description.

Research Desk · Investment Research (`/projects/research-desk/`, status Live,
Quantitative Research, importance 5; added 2026-11-29 at the user's request) links to
<https://research.levyquant.ai/> (its launch panel button **Open the Research Desk**,
with secondary links to `#equity` and the public `Rexmiao/equity-research`
repository) and to the public `Rexmiao/research-desk` source. It describes the two
sections (qualitative notes drafted by AI research agents and checked before
publication; earnings and sector reports from company filings) and the coverage list.
Keep it reading only: no ratings, price targets, trade instructions, or claims that it
feeds the Trading System, and keep the "not investment advice" note. The Lévy Quant hub
has a matching Investment Research section (`levyquant.ai/#invest`).

PCR Market Watch's primary link is the live dashboard at
<https://option-chain-watcher.levyquant.ai/> (Space `Rexymiao/pcr-market-watch`, domain
READY since 2026-11-28; keep the hostname exactly `option-chain-watcher`). The
homepage card, Projects card (kind `demo`, first resource), and the project page's
launch panel point there, with GitHub source and the latest release as secondary
links. PCR Market Watch also links to its public overview, personal source repository,
latest release, English-default README/user guide, and separate Chinese README.
Alpha Lab is a quantitative trading system in development. The homepage links
to its project page and describes signal capture, manual trading decisions,
human-approved simulated execution, and fully automated simulated execution.
The project page links to the public project repository, the Hugging Face
research demo, and the Training Guide. Present the guide as part of Launch
Research Lab at <https://alphalab.levyquant.ai/?view=guide> (Alpha Lab 0.12.9): a
secondary link in the launch panel and in the "Training Guide" section. The former
separate guide site is no longer linked. Describe backtest results as
simulated and verify any claims about live executions or investment returns.

The Alpha Lab card on `/projects/` exposes separate **Launch Research Lab**
(<https://alphalab.levyquant.ai/>) and **Hugging Face Project**
(<https://huggingface.co/spaces/Rexymiao/alpha-trading-lab>) shortcuts, alongside
its data-workflow resource. The overview at `/projects/alpha-lab/` repeats both
links and explains their roles. These are two entrypoints to the same research
application: the standalone URL opens the interface directly, while the project
page also provides the Space's files and deployment information.

The homepage and Alpha Lab project page link to Data Sources & Research Workflow
at `/projects/alpha-lab/data-workflow/`. It documents source status, coverage,
adjustments, cleaning, point-in-time availability, and held-out comparisons.
The published S&P 500 put article is available in Trading Reflections.

The research note at `/projects/fractal-ema-backtest/`
(`_projects/runtian-fractal-ema-backtest.md`, status "Research note") reports a
one-year, five-minute offline backtest of a three-bar fractal entry with
EMA20/50/100 pullbacks on AAPL, MU, NVDA, QQQ, SPY, and TSLA at reward multiples 1.5,
2, 3, and 5. It opens in English with the Trading Reflections language switch
and the same per-tab storage. `assets/js/fractal-ema-backtest.js` draws the
cumulative-R panels and the table from `assets/json/fractal-ema-backtest.json`,
which holds derived statistics only and no market bars. A position-size control
switches the panels and table from R to a compounded account per symbol. The
reader types a fixed position per trade, or a risk per trade with a position
limit, and the script computes return, maximum drawdown, volatility, Sharpe,
Sortino, and Calmar from daily account values (252 days, zero risk-free rate),
plus the fixed position between 0% and 400% with the highest final value. These
are still backtest figures, and the best position is fitted to the same data. The moomoo strategy,
chart indicator, reference engine, and run script are downloads under
`assets/code/fractal-ema-backtest/`. Describe the results as a backtest, state
that the moomoo strategy has not been run in the client, and do not present them
as account performance.

The volatility modeling project links its advisor, Prof. Wojbor A. Woyczynski,
to his [Polish Wikipedia biography](https://pl.wikipedia.org/wiki/Wojbor_A._Woyczy%C5%84ski).
It also links to the standalone [Lévy Volatility Lab](labs/levy-volatility/)
with its model, documented data, and bilingual replication instructions. The
lab is a new empirical experiment using daily Federal Reserve H.10 USD/JPY rates,
separate from the master's research described on the portfolio page. Its rolling
five-return proxy, fixed training split, benchmarks, and simulation assumptions
are documented in the lab. The lab lives under `labs/levy-volatility/` and deploys
with the existing GitHub Pages workflow.
The project page links directly to the [Hugging Face demo](https://volatility.levyquant.ai/)
under the Lévy Volatility Lab heading. The Projects card names the lab. The
homepage groups the lab with PCR Market Watch and Alpha Lab in its Selected
Quantitative Projects section, describing the trading research workflows and
linking to the project details and Hugging Face demo.

The lab's [U.S. equity comparison](labs/levy-volatility/#equity-evaluation) adds
bilingual ticker, variance target, and forecast-horizon controls on the same
page. It covers SPY, NVDA, JPM, AMD, QQQ, AVGO, MU, SNDK, and NBIS with 1-, 5-,
and 22-session horizons. Each view reports the available sample dates and QLIKE
differences versus the training mean, alongside RMSE in annualized volatility
percentage points. The daily target uses squared adjusted close-to-close
returns. The minute-derived target combines regular-session realized variance
computed from one-minute data with squared overnight returns. The NBIS daily
sample is evaluated separately. Both SNDK views and the NBIS minute-derived view
show sample insufficiency. Publish aggregate results and keep the raw U.S. equity
data in the local research project.

The bilingual [equity findings](labs/levy-volatility/#equity-findings) summarize
the per-ticker leaders by data frequency and horizon. The summary uses the full
benchmark scores and explains which Gamma–OU cases also beat both HAR and EWMA.
Interpret the findings as point forecast comparisons within the historical
evaluation samples.

The standalone [data sources and cleaning page](labs/levy-volatility/data-methodology/)
documents acquisition and coverage, price adjustments, missing observations,
regular-session and overnight construction, and the realized variance quality
gates. It maps the published artifacts to their FX and U.S. equity input
snapshots. Link to it from the lab and the volatility project page.

The [equity cleaning audit](labs/levy-volatility/data-methodology/#cleaning-audit)
provides bilingual ticker and frequency controls for all nine equities. Report
input counts and accepted observations with their units. Show the dates and
recorded reasons for missing daily bars or return endpoints, failed minute
quality rules, and archived bars before the selected ticker regime. Record
initialization and model evaluation as separate stages. Keep raw market data in
the local research project.

The audit's selectable date timeline uses the exported XNYS calendar, saved
source gaps, and minute session coverage. Show usability and a dated reason
for the selected ticker and frequency. Distinguish missing source observations
from quality exclusions, sample initialization, dates outside scope, and
market closures. Minute coverage details use archived counts with no prices.

The cleaning timeline includes a 12-month overview for the selected year.
It counts missing and excluded dates using the same status as the calendar.
Selecting a covered month opens its date view. Outside-coverage months are
marked distinctly from audited months with zero issues.

The bilingual lab explains the selected equity model scores, how to interpret
the lowest-QLIKE counts, and the equity forward-average variance target. The FX
fan explanation gives the underlying reference fixes, terminal proxy, point
forecast, simulated quantiles, and fixed-parameter interpretation. The data
methodology explains why each source is cleaned and how SHA-256 identifies the
saved file snapshot. Navigation labels distinguish the lab home from its
equity comparison and findings anchors.

Only portfolio entries marked `portfolio: runtian` appear on the Projects page.
Template projects, sample publications, and sample CV data must not appear as
Runtian Miao's work.

## Permissions and maintenance

Prefer the native GitHub connector and the existing personal GitHub App
installation. Keep repository selection restricted to the specific personal
repositories needed. Account `permissions.push` does not prove integration write
access. If an actual write fails with HTTP 403, verify the installation's selected
repositories before changing the authorization method.

Do not broaden access to all repositories, use broad OAuth login as the default,
or request access to the `ftdc-picsl` organization. Never store credentials or
verification codes in the repository.

Update this specification and its Chinese counterpart when content, navigation,
or deployment behavior changes. Keep matching source links and limitations.

## CI acceptance

- For the final source commit, the locked-version Prettier check and the
  Jekyll-selected HTTP/HTTPS source-link check complete successfully.
- Its deployment build completes successfully and produces the three portrait WebP files.
- The triggered compiled-site link check checks out the deployment's exact source
  SHA, rebuilds it successfully with Ruby `3.2` and ImageMagick, and checks local
  generated links offline against the `_site/` base directory.
- The live homepage, News page, and PCR project page load. The five navigation
  entries, homepage news update, verified X link, and README links to both
  languages work.
- Earlier failed-run email notifications remain historical; use the latest commit's Actions results to assess the current state.

The 2026-11-25 content baseline passed a production Jekyll build. Deployment
results remain available in the repository's Actions history:
<https://github.com/Rexmiao/rexmiao.github.io/actions/workflows/deploy.yml>.
Consult the matching deployment and live site when checking publication status.

### Explicit long X packets

Private reviewed X packets may explicitly set `post_format: long` for an X Premium account. Standard posts retain the conservative weighted 280-character cap; explicit long packets use 25,000. Chinese numbering is part of the exact approved copy. Preview approval covers that text and the ordered image bytes, without automatic truncation or conversion into threads. Verification requires complete note_tweet/note_post text and URL entities; missing full text leaves the send unverified and recovery must not duplicate a known post ID. The [November 29 numbered Chinese Newton post](https://x.com/Rexy69492164/status/2127093434800324971) and two photos were sent and fully verified using existing authorization and saved website evidence. After full-preview approval, call the image-packet publisher directly; do not regenerate unchanged previews, repeat website QA or restart OAuth. Confirmed receipts return their existing link without another X request. Private packets, images and receipts remain outside the checkout.

### November 30 equity-supply reflection

The reviewed bilingual entry at `/projects/trading-reflections/2026-11-30-2027-equity-supply-and-market-path/` presents the author's conditional 2027 framework for equity issuance, lock-up eligibility, AI investment and position sizing. It distinguishes financing forecasts, potential saleable holdings and actual transactions, attributes second-hand research explicitly, and dates official disclosures to the November 30 review. Six approved PNGs are three explanatory figures in English and Chinese: the redesigned supply composition, category/demand checks, and conditional event calendar. All carry LÉVY QUANT / levyquant.ai branding. The original reference screenshot and research snapshots remain private. No new executed trade is claimed. Website publication and a separately confirmed complete X image packet use their existing release paths.

The November 30 equity-supply entry groups its five positioning and revision rules inside the existing themed reflection callout in both languages, as requested during live review. The approved X text, images and order remain unchanged.

The source link checker retains its complete published-file coverage and fail-on-error policy. It limits simultaneous requests to four and explicitly supplies the existing contents-read-only GitHub workflow token, avoiding the pinned action token-input mismatch and reducing burst-related external failures. It does not accept failed HTTP statuses or skip old links.

### November 30 Howard Marks reflection

The approved bilingual entry `/projects/trading-reflections/2026-11-30-howard-marks-ai-risk-and-uncertainty/` presents the author's interpretation of Howard Marks' dated CNBC interview and Oaktree memos, separating price, technology, business economics and investment decisions. It distinguishes the global AI-related issuance figure from an index weight, retains conditional financing and instrument analysis, and does not claim new trades. Four approved PNGs provide the three-question framework and proposed risk checklist in English and Chinese, with LÉVY QUANT / levyquant.ai branding. Raw source notes and draft receipts remain private. Publish this article and its images first, verify the website, then show the complete Chinese two-image X preview; X requires a separate subsequent confirmation.

### Approved November 30 execution and complete 0DTE mathematics Reflection

The author approved the merged bilingual article on December 1, 2026, at `/projects/trading-reflections/2026-11-30-options-execution-and-0dte-math/`. Preserve the complete November 30 selected-trade ledger and overview image, both capital denominators, all original strategy sections0–7.4 and mathematical objects, the original BS tables in AppendixA and the explicitly assumed recomputation. Each language has24 displayed equations with immediate intuitive explanations and three figures (trade overview, capital bases, first-passage statistics). Neither trade ratio is an account return; open-position P/L is excluded. Underlying-only research is not an option-strategy backtest. The confirmed version is published as one article, without modifying earlier drafts/posts. Website publication uses `--no-x`; show a new complete Chinese text/image/link preview after live verification and wait for separate X approval.

### December 1 News: November 30 options Reflection

News updates on the homepage and `/news/` use English only. Keep `_news/options-execution-and-0dte-math-2026-12-01.md` as one dated inline announcement linking directly to the published merged Reflection, with its original English copy, date and article link. Do not add Chinese counterparts, `title_zh`, language UI or layout changes to News. The summary covers the trade ledger, two capital bases, and complete mathematics and initial research without claiming a validated option-strategy edge. Preserve earlier News and article content.

### December 2 News: December 1 expiry-grouped options Reflection

Add one English-only inline News entry, `_news/options-review-by-expiry-2026-12-02.md`, linking directly to `/projects/trading-reflections/2026-12-01-options-review-by-expiry/`. Summarize the full expiry-grouped ledger, gains and losses, and selected peak net-premium cost. Describe QQQ opening-window 0DTE puts only as the author's conditional research focus; do not claim a validated strategy or infer missing entry motives. Preserve the existing homepage and `/news/` layout, earlier entries and published article content. Publish this announcement only with or after the approved Reflection; X is outside this release. The author explicitly confirmed that $2–$3 refers to the option premium per share (about $200–$300 per standard contract), with the strike recorded separately. The bilingual article retains four display formulas/intuition blocks and two figures per language; all confirmed trade data and losses remain unchanged.

### Source-link checker: bounded HTTP retry repair

Keep lychee-action v1.9.0 with fixed lychee0.14.0 to preserve the existing checker policy. The legacy binary accepts403 by default, an existing limitation; no new accepted statuses or URL exclusions are added. Since its request retry path misses HTTP503, a mandatory Python gate checks the initial exit code and retries the complete source list at most three times, at concurrency2 with increasing waits. A missing initial result or persistent nonzero result fails the job; fail:false on the installation/check action delegates only to this final gate. Published-source coverage,404 failure, timeout40 and existing token wiring are preserved. The compiled local-link workflow is unchanged. The approved article/four images/English News remain unchanged from content commit b3689c2e.

### December 2 options reflection: risk and room for the next trade

The approved bilingual entry `/projects/trading-reflections/2026-12-02-two-667-call-trades-and-execution-quality/` places the full selected QQQ trade overview first, then compares the two 667 Call rounds through capital use, holding-period risk, psychological burden and opportunity cost. Six approved PNGs provide the overview, explicit minute-volatility/Sharpe scenarios and two capital bases in English and Chinese; each language retains nine display formulas with intuition explanations and all fifteen matched exit rows. Gross P/L is $41,140; $43,350 peak open-position entry cost and $115,960 cumulative entry premium give 94.90% and 35.48%, neither an account return. The near-80% entry-relative loss around 11:00 is the author's recollection; both price paths and the roughly 0.9/0.08 minute Sharpe values are modeled illustrations, not measured historical Sharpe. The English-only inline News `_news/options-risk-and-opportunity-cost-2026-12-02.md` links directly to this entry. Website publication and verification precede a separately reviewed Chinese X image packet; X remains unsent until the user approves that complete packet.

### December 3 QQQ 0DTE reflection

The bilingual Reflection at `/projects/trading-reflections/2026-12-03-qqq-0dte-focus-and-execution/` records 11 QQQ 0DTE trade groups with entry costs, exit proceeds, and both gross return ratios. Its complete English and Chinese bodies and corresponding SVG charts use the standard EN/中 slider, with English as the new-visit default and Chinese stored only for the current tab session. Preserve the originally published Chinese body and chart. Its English-only inline News entry identifies the bilingual article, links with a root-relative path, and appears in the homepage News section as well as `/news/`. This correction does not authorize another X post.

### December 4 publication: personal reflection on post-quantum migration

Publish the approved v2 bilingual personal Reflection at `/projects/trading-reflections/2026-12-03-pqc-migration-and-investment-evidence/`, retaining its December 3 information-review date. Company activities and order/revenue evidence precede technical and policy background; the prose is the author's synthesis of recent developments, with official factual references and conditional budget judgments. Four PNGs provide matching English and Chinese migration-work and investment-evidence diagrams using LÉVY QUANT/levyquant.ai. Keep the established English-default EN/中 slider and session-only Chinese preference. The English-only inline News `_news/pqc-migration-and-investment-evidence-2026-12-04.md` uses the actual publication date and a root-relative article link, shared with the homepage. This approval covers the website and News; X requires its own reviewed image packet and confirmation.

## December 4 QQQ trading reflection

The reviewed bilingual reflection at `/projects/trading-reflections/2026-12-04-qqq-profit-taking-and-adding/` follows 15 trade groups and 38 orders, with order times, contract quantities, recorded prices, and gross realized P&L. Each language has its own annotated Fibonacci, QQQ support, GOOGL support, MACD and ledger graphics. The ledger presents matched costs and proceeds separately from total cash flows. The English inline News item `_news/qqq-profit-taking-and-adding-2026-12-04.md` links to the reflection with its root-relative canonical path and appears on the homepage and News page.

## December 9 publication: December 7 QQQ 0DTE review

The approved bilingual Reflection `/projects/trading-reflections/2026-12-07-qqq-fomo-and-position-size/` preserves all ten closed QQQ trade groups (1,200 contracts each side), their Eastern order-summary times and four formulas with intuition blocks per language. Trade date and expiration are both December 7, 2026. Six LÉVY QUANT PNGs show the gross loss of $7,750, complete ledger and two capital bases: $28,200 peak open acquisition cost and $205,920 cumulative entry premium, giving −27.48% and −3.76%, neither an account return. The second 641 Put loss is $9,400; FOMO and the market-buy assessment are the author's reflection, without an inferred slippage amount. The English-only inline News `_news/qqq-fomo-and-position-size-2026-12-09.md` uses a root-relative article link and appears on both News and the homepage. Keep the standard English-default EN/中 slider and session-only Chinese preference. The separately approved Chinese long-post packet contains three ordered images, the community line and canonical article URL; publish it once after website verification with the existing authorization.

## December 9 publishing workflow maintenance

The reusable release worker automatically checks the English announcements selected in an approved plan on the homepage and News page at desktop and phone widths, in addition to article, formula, image and language checks. News expectations come only from frozen, hash-checked support files and require a single root-relative article link per expected announcement, English-only text and no page overflow. Releases with no selected News retain their previous behavior. Private state saves use bounded atomic-replacement retries for transient Windows sharing/access errors; permanent errors preserve valid receipts and remain failures. The tracked quickstart documents selected-file native GitHub transport, exact-commit `resume`, existing X authorization and confirmed-receipt reuse. No article content, public image, News entry or X post changes as part of this tooling maintenance.

## December 9 publication: December 8 QQQ holding time and exits

The approved bilingual Reflection `/projects/trading-reflections/2026-12-08-qqq-holding-time-and-exits/` retains the December8 trade/expiry date, all8closed groups and19orders,900contracts bought/sold, actual fill precision and five formula/intuition blocks per language. The illustrated09:34:42–12:03:56ET record has a gross loss of$31,330; peak open acquisition cost$45,050 and cumulative entry premium$130,270 give−69.54%/−24.05%, neither an account return. The 650Call's80.63% loss is realized relative to its entry premium, not a measured maximum drawdown. Preserve the confirmed full Chinese record PNG byte-for-byte with its matching English PNG; do not add revision badges. The English-only inline News `_news/qqq-holding-time-and-exits-2026-12-09.md` uses the publication date and root-relative article route and appears on the homepage and News. Keep English-default EN/中 switching and session-only Chinese. Website verification precedes the Chinese X image-packet preview; that packet needs separate approval before sending.

## Reusable trade-record component and private image renderer

`assets/js/trade-record.js` provides a data-driven closed-option trade-record component with grouped and chronological views, bilingual session-only language switching, validated ledger amounts and responsive layout. `bin/render_trade_record.mjs` projects a private ledger into a self-contained preview and matching English/Chinese PNGs using the installed browser offline, preserves fill precision and refuses to overwrite older artifacts. Account identifiers, source paths and private audit events are not embedded. The component guide and release quickstart document exact-version review, selected-file website publication and the existing X authorization/verified-state/confirmed-receipt reuse. Maintenance does not change any article, image, News or post and does not repeat live website QA or send X.

## December 9 five-trade Reflection

Publish the approved bilingual `/projects/trading-reflections/2026-12-09-five-trades-loss-structure/` with matching Chinese/English full-record PNGs, five selected groups and eleven fills, and three formulas with immediate intuition per language. Preserve exact prices and times; the AVGO entry time is unknown and the SPXW exit is approximately15:15ET. Gross loss is provisionally$2,531.60 before fees using the combination net quote; cumulative entry cost$54,283.60 is neither account capital nor peak capital. Do not infer account P/L, drawdown, entry motives or unrecorded stops. This release adds no News item. After website verification, publish only the separately approved Chinese long-post/one-image packet with LÉVY QUANT community text and this canonical URL, reusing the existing grant and deduplication receipt.

## December 10: policy and AI-financing Reflections

The approved bilingual articles `/projects/trading-reflections/2026-12-10-fed-policy-cashflow-and-nvidia/` and `/projects/trading-reflections/2026-12-10-ai-demand-financing-and-delivery/` are separate Reflections, ordered policy first and financing second. Each retains five sections per language and two matching figures per language, branded LÉVY QUANT/levyquant.ai. Policy projections are not promises; NVIDIA’s planned regional-cloud ownership framework does not determine all contract accounting. Financing disclosures distinguish maximum guarantees, conditional capacity commitments, residual-value guarantees, project budgets and asset exits from realized losses. Nscale’s phased ramp-down has begun; its temporary suspension and funding/restart timeline remain expectations. The final financing draft is private article-2-v2. Two English-only inline News items use root-relative article URLs and appear on the homepage and News. Preserve other published articles and source changes. After one verified website release, send only the approved Chinese long-post/two-image packets in policy-then-financing order using existing credentials and saved hashes; never resend prior confirmed posts.

## December 11: five selected SPY/QQQ trade groups

The approved bilingual Reflection `/projects/trading-reflections/2026-12-11-selected-spy-qqq-five-trades/` retains five sections per language, the full selected matched-lot ledger, two equations with intuition callouts, and the exact reviewed Chinese summary image. The complete English table and text accompany that original image. Scope is five retained groups, 130 contracts bought/sold, $26,200 cumulative acquisition premium, $29,240 sale proceeds and $3,040 gross profit before costs; this is not the complete trading day or account performance. The third SPY700P group includes only20matchedcontracts. SPY expires December11 and QQQ December14; all trade dates are December11ET. Peak selected open acquisition cost is $9,160, with33.19%/11.60% capital-basis ratios, neither an account return, Sharpe ratio nor drawdown. A single English-only inline News item uses the article's root-relative route and also appears on the homepage. Publish the reviewed article and image once, verify the deployment, then show the separately prepared Chinese long-post/one-image/community/canonical-link packet. X requires separate complete-packet approval; do not send or reauthorize during this website release.

## December 14: QQQ/SPY exits and capital use

The approved bilingual Reflection `/projects/trading-reflections/2026-12-14-qqq-spy-exits-and-capital-use/` retains the full English and Chinese bodies and ledgers, equations with intuition callouts, and the exact approved original Chinese graphic. Its five shown completed groups comprise 250 contracts bought and sold, $42,950 cumulative purchase premiums, $51,430 sale proceeds and $8,480 gross profit before fees. The first QQQ 644 Put round loses $1,060; the second earns $1,250, leaving +$190 combined. Peak shown open acquisition cost is $13,600. The 62.35% peak-cost and 19.74% cumulative-premium ratios are not account returns; the record is not the full account or trading day. A single English-only inline News item links to the root-relative article route and appears on News and the homepage. Publish and verify this selected website release with the legacy X hook disabled, then send only the separately approved, unchanged Chinese X image packet using its saved review hash and verified website state. Do not regenerate the packet or resend older posts.

## December 15 SPXW entry timing and hedging

The bilingual December 15 Reflection at `/projects/trading-reflections/2026-12-15-spxw-entry-timing-and-the-hedge/` keeps the approved Chinese record graphic and both ledgers. The 13 groups include 11 closed by sale and two with estimated expiration values. The review distinguishes the author's recalled intraday drawdown from fills and the hypothetical result of holding the 6925 put to expiration. One English inline News item links to the article on both the News page and the homepage.

## Options ledger and release checks

For future options reviews, follow [the Trading Reflections quickstart](bin/TRADING_RELEASE_QUICKSTART.md). Keep source ledgers and portable previews private. Check partial exits, distinguish sales from estimated expirations and match both published tables to the reviewed ledger. Bind images to the reviewed version. Verify the selected GitHub paths and file hashes before resuming deployment checks, including the exact browser title in each language. X delivery requires the approved image packet and saved website verification. The `receipt` command reads confirmed links offline. Tooling updates never trigger a new post.

## December 15 reflections on Oracle and the market

[The Oracle review](/projects/trading-reflections/2026-12-15-oracle-backlog-and-the-cash-gap/) reconciles orders and revenue with a clearly labeled residual and examines prepayments and capital spending. [The market review](/projects/trading-reflections/2026-12-15-fed-expectations-ai-pricing-and-the-november-low/) compares the S&P 500 closing low, credit spreads, OpenAI pricing and Anthropic valuations. Each article has two charts in each language. One English inline News item links to both from News and the homepage.

## December 15 reflection on the Nasdaq-100 and NVIDIA

[The death cross and position sizing review](/projects/trading-reflections/2026-12-15-nasdaq-death-cross-and-nvidia/) examines 25 completed signals, the drawdown cutoff and NVIDIA’s control disclosures. This separate reflection has two charts per language and one English inline update for News and the homepage.

## December 17 reflection on SPY and SPX exits

[The SPY and SPX trade review](/projects/trading-reflections/2026-12-17-spy-spx-exits-and-expiration/) includes the original approved chart and matched English and Chinese tables. Both versions disclose the quantity scale, distinguish seven closed groups from one estimated SPXW settlement and show peak and cumulative premium costs. An English News entry also appears on the homepage.
