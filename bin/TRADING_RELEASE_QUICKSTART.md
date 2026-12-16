# Trading Reflections release quickstart

Keep drafts, X packets and detailed receipts in `../.work/trading-reflections/`, outside the checkout. Read the applicable workspace instructions first. A hash identifies reviewed content; it does not grant permission.

## Normal release

For a trade ledger with partial exits, carry-ins or estimated expirations, follow the [December 15 workflow](#december-15-workflow-for-options-with-partial-exits-and-estimated-expirations). It includes the personal site's GitHub connector handoff and offline receipt lookup.

1. Draft the bilingual article and selected website images with the existing helpers. Update both website specifications briefly. Create the private X packet described below: default one English summary, images and a canonical `https://rexy.levyquant.ai/` article link for `@Rexy69492164`, unless the user requests another language.
2. Show the article and complete X preview: exact formatted text, every selected image in sending order and the link. One explicit confirmation can cover both. Changed text, image bytes or image order need review of that version.
3. Publish and verify the website once with `trading_release.py`. Use `plan --no-x` so the legacy text-only hook does not attempt a social delivery. Check the existing personal GitHub installation **180370859** includes **Rexmiao/rexmiao.github.io**; reuse an access check established in the same chat. Account-level `permissions.push` alone is insufficient.
4. Run the approved image-packet command with the saved verified release state. It reuses authorization and refresh, uploads the selected images, posts once, reads back the author/text/image order and returns the X link. No callback listener, repeated consent or repeated website QA is needed for a normal send.

Run commands from the source checkout; the operator substitutes paths and hashes:

```powershell
python -X utf8 -B bin/trading_release.py plan --no-x --draft '<private draft.md>'
python -X utf8 -B bin/trading_release.py publish --plan '<private release-plan.json>' --approved-sha256 '<approved plan hash>' --expected-head '<verified full master SHA>'
# Continue the same authorized website release after an interruption.
python -X utf8 -B bin/trading_release.py resume --state '<private release-plan.state.json>'
```

Repeat `--draft` for multiple articles. Referenced website images are discovered automatically. Use `--manifest '<private reviewed manifest.json>'` for an explicit website asset manifest, and `--support-file '<repository-relative file>'` only for specifically authorized tool/style/specification changes. Frozen plans are immutable; revised content uses a new private plan. The worker preserves unrelated work and staged changes, checks the expected remote head, and never force-pushes, broadens access or starts another login.

Only `published_and_verified` establishes a new website publication. `previously_verified` reuses a completed receipt. X failures are reported separately and do not undo a verified website. `verify` is read-only and is only needed for a fresh website check.

## News links and checks before publication

News stays English only. Link to this site's articles with root-relative paths, for example `[Reflection](/projects/trading-reflections/2026-12-02-two-667-call-trades-and-execution-quality/)`. The existing literal-path `relative_url` Liquid filter is also supported. Keep full canonical `https://rexy.levyquant.ai/…` links in X copy; other sites keep their external URLs.

Include an authorized News file explicitly with `--support-file '_news/<name>.md'` in the article's `plan --no-x` command. Planning and preparation both check selected News before writing any article or image: a Reflection link must resolve to a selected article or a published article in Git HEAD. An unrelated draft in the worktree cannot satisfy it. Absolute links to this site's current or former host, page-relative paths and missing Reflection targets stop the release. Fix the source and create a fresh plan; never edit a frozen plan or reuse its old approval hash after changing content.

GitHub's Deploy site workflow runs offline regression tests and checks all News source links before building. After Jekyll builds, it checks that every local News target exists and is nonempty in `_site` **before** deploying. The existing source checker continues to check external URLs; the exact-commit compiled-site checker still checks local links. New article links therefore do not depend on a previous deployment already serving them. Do not bypass a failed check, exclude a new article URL or accept 404 as success.

For a local source-only check and the focused regression suite:

```powershell
python -X utf8 -B bin/news_preflight.py
python -X utf8 -B -m unittest discover -s bin/tests -p 'test_news_preflight.py'
python -X utf8 -B -m unittest discover -s bin/tests -p 'test_trading_release*.py'
# When a local Jekyll build already exists:
python -X utf8 -B bin/news_preflight.py --site-dir _site
```

Wait for the same source commit's required checks and Pages deployment, then verify the live News anchor and its article target. A source commit or successful Jekyll build alone is insufficient. Reuse `resume` after interruption and confirmed X receipts after a send; repairing website tooling never implies reposting an announcement.

## Review and publish an X image packet

Put `review-manifest.json` and its one to four PNG images in a private packet directory. Each image must be at most 5 MiB. Display branding uses **LÉVY QUANT**, uppercase with accented **É** (U+00C9); graphic footers also retain the ASCII domain `levyquant.ai`, without personal names. Article links remain on `rexy.levyquant.ai`. Apply this November 29 preference to the current Kelly preview and future work only; preserve older previews/posts unchanged. A short community line such as “LÉVY QUANT 量化社区｜交流研究与复盘。” is included only as part of the reviewed copy.

Minimal manifest before preview preparation:

```json
{
  "schema_version": 2,
  "revision": 1,
  "account": "Rexy69492164",
  "language": "en",
  "route": "/projects/trading-reflections/YYYY-MM-DD-topic/",
  "text": "Reviewed summary.\n\nhttps://rexy.levyquant.ai/projects/trading-reflections/YYYY-MM-DD-topic/",
  "images": [{ "order": 1, "filename": "01-summary.png" }]
}
```

Replace the example route with the actual lowercase article route. Optional `source_html` on an image points to a local card HTML file with a `.sheet` element. `--render-cards` renders missing PNGs with the installed browser; existing PNGs are never overwritten. Image and HTML paths must remain inside the private packet directory. The preview helper refuses approved/posted packets, records byte counts and SHA-256 hashes, and creates `x-preview.html` and `x-preview.png`. A revised preview goes in a new unapproved packet directory. Neither helper calls X during preview.

Standard posts retain the conservative weighted 280-character limit. For a longer reviewed post on an account with X Premium, set `"post_format": "long"` explicitly; the helper uses a conservative weighted 25,000 limit and labels the preview as a long post. Chinese summaries can use 一、二、三、四、五 numbering as part of the exact reviewed text. The helper never silently truncates copy or splits it into a thread. Long-post read-back requires the complete `note_tweet`/`note_post` text and URL entities; a missing or truncated full-text response leaves verification pending. Retry only read-back for a known post ID, rather than POST again. The [November 29 numbered Chinese post](https://x.com/Rexy69492164/status/2127093434800324971) was sent with two photos and confirmed against the complete text, author, canonical link and image order, using the stored authorization and prior website evidence. See the [official create-post documentation](https://docs.x.com/x-api/posts/create-post).

```powershell
node bin/trading_x_preview.mjs --manifest '<private review-manifest.json>'
# Add --render-cards only to render missing PNGs from local source_html.
python -X utf8 -B bin/trading_x_images.py inspect --manifest '<private review-manifest.json>'

# Only after the user has approved this complete preview:
python -X utf8 -B bin/trading_x_images.py publish --manifest '<private review-manifest.json>' --approved-sha256 '<review_sha256>' --verified-release '<private verified release-plan.state.json>'
```

For an existing article, reuse its completed verified website-release state directly; do not publish the article or run website checks again. `inspect` returns the exact text, ordered image metadata and approval hash offline. `publish` validates the approved bytes again, requires existing `media.write` authorization, and uses the refreshed credential. It never substitutes a text-only post or starts authorization. Normal operation needs no separate `status` or `check` calls.

After the user confirms the complete preview, run the single `publish` command above with that saved hash and verified release state. Do not regenerate the preview, run another `inspect`, call separate identity diagnostics, or repeat website HTTP/browser checks for an unchanged packet. The command performs its own necessary byte validation and X read-back. Reconnect only if the stored grant actually fails. Keep completed website evidence and confirmed send receipts so later invocations reuse them; approval of a new packet never authorizes reposting an older one.

The private `send-state.json` stores uploads and the final post ID. A global packet-hash index and publication lock prevent duplicate sends across alternative state paths. Completed confirmed receipts, including the earlier QQQ/GEX receipts, return the original link without an API call. Partial uploads are reused while valid. If POST is uncertain (`sending` or `unknown`), stop and reconcile the candidate post rather than retry POST:

```powershell
python -X utf8 -B bin/trading_x_images.py reconcile --manifest '<private review-manifest.json>' --approved-sha256 '<review_sha256>' --verified-release '<private verified release-plan.state.json>' --post-id '<candidate post ID>'
```

If POST returned an ID but read-back failed (`posted` with verification pending), rerun the same `publish` command to retry read-back only; it will not POST again. `--state` may explicitly select a private receipt, but cannot bypass the packet index or an existing uncertain result. Reconciliation verifies author, exact expanded text, canonical link, photo count and order. Exit code `2` means the social step needs attention. Never report a confirmed send until read-back succeeds; if an ID is known, retain its link for recovery.

`trading_x.py draft` remains available for description-plus-link copy. Existing plan preferences and `--x-debrief` remain compatible with old plans, but a text plan alone does not approve or deliver images. The legacy `publish` hook is read-only: it returns old complete receipts, requires reconciliation for uncertain history, or returns `needs_image_packet` for a new post. It cannot send new text-only posts. No automatic backfill occurs.

## Reconnect only if authorization fails

The public Native App uses OAuth 2.0 PKCE with `tweet.read tweet.write users.read offline.access media.write`, without a client secret. Refreshable tokens, actual granted scopes and pending PKCE state stay only in Windows Credential Manager. Never put tokens, secrets, PKCE verifiers, authorization codes or full callback URLs in files, logs or chat. The public authorization link may be displayed for consent. The connection helper only connects; publishing is a separate explicit approved-packet command.

```powershell
python -X utf8 -B bin/trading_x_auth.py prepare
# Start and verify the exclusive listener before opening its X authorization link.
python -X utf8 -B bin/trading_x_auth.py listen
# Fallback only when necessary; prepare hidden input before approving X.
python -X utf8 -B bin/trading_x_auth.py exchange
```

The helper defaults to `http://127.0.0.1:48731/callback`. The user confirmed saving that URI and backups on **48737, 48749 and 48757** in X Developer Console (not xAI): Apps → current App → Settings → User authentication settings → App info → Callback URI / Redirect URL. This confirmation is not an API read-back. Verify the exclusive local listener separately; preserve other programs occupying ports. Local and saved App URIs must match exactly. For a URI change, run `reset-pending` (pending entry only), then use the same `--redirect-uri` on `prepare` and `listen`/`exchange`.

An unexpired same-URI pending request is reusable for up to 24 hours after a process exit or server timeout. This does not extend an individual X authorization code's short lifetime: the callback exchanges it immediately; hidden-input fallback must be submitted immediately after authorization. The old 8766 connection remains compatible for recovery. Routine image sends need none of these steps.

For diagnostics only, `python bin/trading_x_client.py status --account Rexy69492164` reads safe local metadata and `check` verifies GET identity. `disconnect` deletes the local credential; revoke the App separately in X's official settings. The worker never purchases API credits or enables automatic recharge. See [official OAuth documentation](https://docs.x.com/fundamentals/authentication/oauth-2-0/authorization-code) and [API pricing](https://docs.x.com/x-api/getting-started/pricing) when current details are needed.

## Website checks and recovery

The website worker checks selected file hashes, UTF-8/LF and staged blobs, then waits for the exact source commit's Deploy site, formatter and both link workflows and the matching generated Pages deployment. Live checks cover articles, archive, Projects, portrait/resources, approved image bytes, bilingual persistence, formulas, lazy loading, light/dark themes and mobile overflow. Mobile navigation checks wait for Bootstrap transitions. Long formulas may scroll within their container.

Successful steps and reports are reused on `resume`. Inspect detailed logs only for failures or a specific question. Do not accept failed checks, rebase/overwrite concurrent changes, or restart everything without a reason. A stale `.publish.lock` includes its PID; inspect it before removing a confirmed stale lock and never stop other programs.

Reuse installed Python, Ruby, Node, the lockfile formatter, Playwright and Edge/Chrome. Nothing installs dependencies during a routine release. If needed, set `TRADING_PLAYWRIGHT_MODULE` and `TRADING_BROWSER_EXECUTABLE` to installed tools. Check CPU before heavy work and reduce concurrency near the user's 85% preference.

Run relevant offline regression tests after changing tooling:

```powershell
python -X utf8 -B -m unittest discover -s bin/tests -p 'test_trading_release*.py'
python -X utf8 -B -m unittest discover -s bin/tests -p 'test_trading_x*.py'
node --check bin/trading_x_preview.mjs
```

The reusable website implementation is `trading_release.py`, `trading_release_remote.py` and `trading_release_browser.mjs`; image delivery is `trading_x_preview.mjs`, `trading_x_images.py` and `trading_x_client.py`, with `trading_x_auth.py` for exceptional reconnection. Read `TRADING_REFLECTIONS.md` for editorial and formula conventions.

## Repeat the reviewed website-and-X release

After the user approves the complete article and X packet, reuse those exact files and their saved hashes. Publish the bilingual article and matching images with an explicitly selected English-only `_news` support file and `plan --no-x`. The same inline News item appears on the homepage; its article link must be root-relative. The article retains the trading date; News uses the publication date and may set an explicit English `date_label`.

The existing release worker now derives News expectations only from the selected, hash-checked `_news` files. Its normal browser check verifies those article links once on both the homepage and `/news/`, at desktop and phone widths. Each expected announcement must appear once, use its root-relative link, contain English-only text and fit the viewport. These results are saved as `news_states` in the same private browser report. A release with no selected News keeps the existing article-only checks. Separate per-article News browser scripts are no longer needed.

Use the native GitHub connector for the selected personal repository when required by the workspace. Keep the release worker's approved-plan validation, preparation, selected-file hashes and state format; the connector changes only the Git transport. Start from the verified current `master`, create text as UTF-8/LF and images as binary blobs, and move the branch with an expected-head lease. Record the actual source SHA in the same private release state, then use `resume` for the exact source checks, matching Pages deployment and live verification. Do not copy a previous release's hashes, hard-coded paths or source SHA into a new plan. If a trusted local Git fetch encounters an existing Windows pack-index write conflict, a repository-scoped `-c fetch.unpackLimit=1000000 -c maintenance.auto=false -c gc.auto=0 fetch --no-tags origin master` can use loose objects; verify the remote head and preserve all unrelated work before syncing. Never change global Git settings or access controls to work around it.

State saving retries an atomic replacement only for a few transient Windows access/sharing errors. The previous valid state and complete temporary file remain available if retries are exhausted. Inspect the saved phase before resuming; never infer that a later-named temporary file represents a successful deployment or send, and never truncate the original state to bypass an error. Preserve already successful steps rather than rebuilding the release.

After the website state is `verified`, run only the approved X image-packet `publish` command with the saved review hash and that state. It reuses Windows Credential Manager and refreshes the existing grant. Do not regenerate or inspect an unchanged packet, repeat website checks for the social step, or start OAuth unless the stored grant fails. A confirmed send is complete: return its saved URL without POSTing again. Known IDs with pending read-back retry read-back; uncertain POSTs require reconciliation. Synchronizing scripts or documentation never authorizes sending a post.

Keep drafts, screenshots, account records, authorization grants, callback data and detailed release/send receipts private. Commit only the relevant reusable code, focused tests and workflow/specification changes; preserve other working-tree and staged changes. These maintenance steps do not republish a Reflection or resend any existing X packet.

## Reuse the complete trade-record component

Use `assets/js/trade-record.js` and `bin/render_trade_record.mjs` to turn a reviewed private closed-trade ledger into the EN/中 component preview and matching full-record PNGs. The [component guide](TRADE_RECORD_COMPONENT.md) specifies the data fields, local rendering command and offline checks. The renderer strips account/source/audit fields, preserves fill-price precision, refuses to overwrite prior previews and runs its browser offline. It does not perform website QA or any X operation.

After approval, continue the existing release and reviewed-packet commands above. The website's completed `verified` state is reused for the X step; do not run website checks again, reauthorize, regenerate an unchanged packet or repost a confirmed send. Tool synchronization is separate from publication. Keep all historical article images and private send receipts unchanged.

## December 15 workflow for options with partial exits and estimated expirations

Use this workflow for future matching records. Keep a separate private directory under `../.work/trading-reflections/` for each revision. Reuse the approved LÉVY QUANT image, including its original bytes. Keep raw orders, source screenshots, account metadata, ledgers, rendered HTML, approvals and receipts out of Git. The existing [closed-trade component](TRADE_RECORD_COMPONENT.md) has a separate schema for fully sold positions.

### Reconcile both tables offline

`trading_ledger.py` takes one long-option entry per group and any number of matched sale batches. Here is a synthetic example.

```json
{
  "contractMultiplier": 100,
  "quantityBasis": "display",
  "quantityScale": 1,
  "groups": [
    {
      "contract": "DEMO 25 Put",
      "date": "2032-01-05",
      "expiry": "2032-01-06",
      "buy": "15:42:15",
      "q": 2,
      "p": "1.40",
      "exits": [
        { "time": "10:18:10", "q": 1, "price": "1.75", "profit": 35 },
        { "time": null, "q": 1, "price": "0.00", "profit": -140 }
      ]
    }
  ]
}
```

- Keep fill prices as decimal strings and order times in ET. Give the actual entry date for carry-ins. Use full dates across year boundaries. All exits belong to the review day. Reserve a null time for an explicitly valued expiration on that date. Never invent a sale time or silently value an unmatched position at zero.
- In `display` mode quantities are final. In `raw` mode the tool applies `quantityScale` once to entries and exits. Check the scale with the author and disclose adjustments. Each `profit` is the signed gross dollar result for that exit using the displayed quantity. Verify the settlement reference independently. The checker validates arithmetic, not market prices.
- Distinguish execution P&L from estimated expirations, carry-in P&L from the change since the previous close, and recalled drawdowns from measured prices. Label any held-to-expiry comparison as hypothetical. State the scope and exclusions of each capital denominator. A maximum single entry cost cannot measure simultaneous exposure.

From the checkout, set `$private` to the new revision directory, `$draft` to its bilingual Markdown, `$date` to the ISO review day, and `$packet` to the optional pending X manifest already prepared by the preview tool above.

```powershell
python -X utf8 -B bin/trading_ledger.py --ledger "$private/ledger.json" --date $date --markdown both
# Insert the two tables into the corresponding language sections.
python -X utf8 -B bin/trading_portable_preview.py --draft $draft --out "$private/review" --x-manifest $packet
python -X utf8 -B bin/trading_ledger.py --ledger "$private/ledger.json" --date $date --html "$private/review/preview-en.html"
```

Place images beside the draft under `YYYY-MM-DD-materials/assets/`. Use their final root-relative paths in the Markdown. Omit `--x-manifest` for an article-only preview. The new folder contains standalone `preview-en.html`, `preview-zh.html`, a reviewed website manifest and, when requested, `x-preview.html`. Confirm the full preview in both languages, the complete image and the exact X text, media order and canonical URL with the user. Preserve previously approved files. Reuse one explicit approval covering the complete unchanged packet.

### Transfer the approved files through the GitHub connector

For this personal site use the connector path below in place of the direct Git publish command. Prepare a single English inline News entry with a root-relative link for News and the homepage when requested. Set `$news` to its repository-relative filename. Only include the approved support files. The optional `--ledger` flag binds one private ledger to one dated article and checks both rendered tables during the regular HTTP fetch. Only the public article, image and selected support files enter Git.

```powershell
python -X utf8 -B bin/trading_release.py plan --no-x --manifest "$private/review/reviewed-website-manifest.json" --ledger "$private/ledger.json" --support-file $news --support-file WEBSITE_SPEC.md --support-file WEBSITE_SPEC.zh-CN.md --out "$private/release/plan.json"
python -X utf8 -B bin/trading_release_connector.py prepare --plan "$private/release/plan.json" --approved-sha256 $planHash --expected-head $head
```

1. Use the printed plan digest as `$planHash` and verify `$head` against the current full GitHub master SHA. Preparation checks the plan and files and records `awaiting_connector` locally. It never commits, pushes or sends X. If interrupted, read the saved `connector` entries before continuing.
2. Upload only those entries through the selected GitHub App. Compare each returned blob SHA, build on `base_tree`, verify the changed paths and create a single-parent commit. Update master with `expected_sha=$head` and force disabled. On a conflict or uncertain outcome inspect the actual branch before taking further action. Never replay an uncertain write.
3. After GitHub confirms the branch, use the actual commit as `$source`. Fetch it, record the matching tree, then resume the same state. The record step checks paths, blobs, file modes and the parent before synchronizing local Git metadata. It stops on conflicting staged work. The website worker verifies all five checks, original image bytes, both languages, exact tab titles, desktop and mobile layouts, and the selected News and homepage links.

```powershell
git fetch --no-tags origin master
python -X utf8 -B bin/trading_release_connector.py record --state "$private/release/plan.state.json" --source-sha $source
python -X utf8 -B bin/trading_release.py resume --state "$private/release/plan.state.json" --screenshots
```

For transient external failures, inspect the failing URLs and retry only failed jobs. If a correction requires new file bytes, preserve the previous plan and evidence, confirm the scope, create a new immutable plan and verify the final commit. Keep reviewed article and image hashes unchanged when only repairing a link elsewhere.

### Keep social delivery separate

After website verification and explicit approval of the exact X packet, use the image publish command above once with the saved review hash and verified state. Reuse existing credentials and the completed website checks. For a previously confirmed packet, or when only syncing tools, use the offline receipt command below if the existing URLs are needed. It reads local records without modifying them, signing in, sending a request or repeating website checks.

```powershell
python -X utf8 -B bin/trading_x_images.py receipt --manifest $packet
```

A missing or inconclusive receipt calls for inspecting the saved state and following the recovery steps above. Never use a tooling update as authorization to repost.
