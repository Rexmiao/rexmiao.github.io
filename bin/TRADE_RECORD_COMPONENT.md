# Trade-record component and image export

`assets/js/trade-record.js` is the reusable, dependency-free `<trade-record>` component extracted from the reviewed December 8 record. `render_trade_record.mjs` creates an offline preview and English/Chinese full-record PNGs from a private ledger. Neither tool publishes, connects an account, calls X, or checks the live website.

## Input and display

Keep the input JSON under `../.work/trading-reflections/`. The component supports matched, fully closed long-premium option groups. Each group supplies `contract`, `expiry`, `buys`, `sells`, `entry_premium_usd`, `sale_proceeds_usd` and `gross_pnl_usd`. Each fill supplies `order_time_et` (`HH:MM:SS`), `contracts` and `filled_at`. Keep fill prices as strings to retain precision such as three- or four-decimal averages. Contract quantities and fill prices have separate meanings; do not silently rescale one when changing the other.

Top-level fields are `trade_date`, `symbol`, `expiry`, `contract_multiplier`, `groups` and `totals`. Totals use the established names: `contracts_bought`, `contracts_sold`, `entry_premium_usd`, `sale_proceeds_usd`, `realized_gross_pnl_usd`, `peak_open_acquisition_cost_usd`, `gross_pnl_over_peak_cost_percent` and `gross_pnl_over_cumulative_entry_percent`. Use an optional `scope` with `start`/`end` order times, an `excluded_order_count`, and `preview: true` only when a visible preview badge is desired.

The component validates closed quantities and the supplied costs, proceeds and P/L before display. A malformed or unmatched ledger shows an error rather than a misleading closed-position result. Calls and puts may both contribute to acquisition cost; this does not establish net directional risk, account returns or maximum drawdown. Preserve the illustrated time window rather than assuming a full trading day or account statement.

The two views show the same fills: matched trade groups and all orders sorted by order time. EN/中 is a slider, fresh visits default to English, and the chosen language is kept in `sessionStorage` only. A `?lang=zh` link can open Chinese explicitly. Dates, tickers, result colors, expiration labels and excluded-order counts come from data. The current quantity and cash values remain visible; adjustment history and revision badges stay out of the component. Keep provenance privately with the ledger.

## Render a new private preview

Run from the source checkout using the existing Node, Playwright and browser installation:

```powershell
node bin/render_trade_record.mjs --input '../.work/trading-reflections/<review-folder>/ledger.json' --output-dir '../.work/trading-reflections/<review-folder>/record-preview-v1'
```

The command writes `preview.html`, `trade-record.js`, `trade-data.json`, `record-en.png`, `record-zh.png` and `component-render.json`. It refuses to overwrite an existing preview or image, including an approved packet. Use a new version directory for edits. `TRADING_PLAYWRIGHT_MODULE` and `TRADING_BROWSER_EXECUTABLE`, or the corresponding explicit flags, select installed tools; nothing is installed or downloaded. The browser runs offline. The report records output hashes and confirms zero website checks and zero X calls.

The renderer projects only component fields into the page. Original screenshot paths, account identifiers, private audit events and other instruments' order details are not copied; only an excluded-order count may be retained. Generated ledgers, HTML and PNGs remain private until their exact version is approved. Do not add private demo ledgers or per-release receipts to this repository.

For direct embedding, load `trade-record.js` with `defer` and put the same component data in a child `<script type="application/json">` of `<trade-record>`. Escape `<` as `\u003c` when generating inline JSON; the renderer already does this. The component escapes displayed labels and isolates its styles in a shadow root.

## Continue the existing publication flow

1. Review the complete bilingual article and chosen full-record images. Publish only that approved version with `trading_release.py plan --no-x`, an explicitly selected English-only News item and its root-relative article link. Keep News and the homepage in sync.
2. Reuse `resume` for the same release state after interruptions. Website verification runs once for that source commit; successful steps are retained.
3. Show the exact X copy, selected images in order, community introduction and canonical article URL. After the user confirms that complete packet, run `trading_x_images.py publish` with its saved review hash and the existing verified website-release state. Reuse the stored authorization and refresh; do not inspect the unchanged packet, restart OAuth or repeat website QA.
4. A confirmed receipt is final. Return its saved URL; do not POST again. A known post awaiting verification retries read-back only, and an uncertain POST requires reconciliation before any retry. Synchronizing this component, scripts or documentation never sends a post.

Do not regenerate or modify historical approved images, posted packets or send receipts while maintaining these tools. Preserve unrelated changes and commit only the selected reusable source, tests and documentation.

## Offline checks

```powershell
node --check assets/js/trade-record.js
node --check bin/render_trade_record.mjs
node bin/tests/test_trade_record.mjs
# Optional local browser checks against synthetic fixtures, with no live website:
node bin/tests/test_trade_record.mjs --browser
```

The fixtures are deliberately synthetic; they are not the author's trade history. Relevant release and X regression suites remain listed in [TRADING_RELEASE_QUICKSTART.md](TRADING_RELEASE_QUICKSTART.md).
