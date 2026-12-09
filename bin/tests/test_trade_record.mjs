#!/usr/bin/env node
// Synthetic offline checks only. No account records, live services or publication.
import assert from "node:assert/strict";
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import vm from "node:vm";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const componentFile = path.join(repo, "assets/js/trade-record.js");
const reportDir = path.resolve(repo, "../.work/trading-reflections/trade-record-component-tests");
const source = await fs.readFile(componentFile, "utf8");
const registered = new Map();
vm.runInNewContext(source, {
  HTMLElement: class {},
  customElements: { get: (key) => registered.get(key), define: (key, value) => registered.set(key, value) },
});
const validate = registered.get("trade-record").validate;
const clone = (value) => structuredClone(value);
let checks = 0;
function check(name, run) {
  try {
    run();
    checks++;
  } catch (error) {
    error.message = name + ": " + error.message;
    throw error;
  }
}
function fixture(negative = false) {
  // Intentionally fictional symbol, dates, prices and quantities.
  const firstProceeds = negative ? 275 : 325;
  return {
    trade_date: "2031-01-02",
    expiry: "2031-01-02",
    symbol: "DEMO",
    contract_multiplier: 100,
    groups: [
      {
        id: 1,
        contract: "DEMO Call",
        buys: [{ order_time_et: "09:31:00", contracts: 2, filled_at: "1.25" }],
        sells: [
          { order_time_et: "09:33:00", contracts: 1, filled_at: "1.50" },
          { order_time_et: "09:34:00", contracts: 1, filled_at: negative ? "1.25" : "1.75" },
        ],
        entry_premium_usd: 250,
        sale_proceeds_usd: firstProceeds,
        gross_pnl_usd: firstProceeds - 250,
      },
      {
        id: 2,
        contract: "DEMO Put",
        buys: [{ order_time_et: "09:32:00", contracts: 3, filled_at: "0.405" }],
        sells: [{ order_time_et: "09:35:00", contracts: 3, filled_at: "0.205" }],
        entry_premium_usd: 121.5,
        sale_proceeds_usd: 61.5,
        gross_pnl_usd: -60,
      },
    ],
    totals: {
      groups: 2,
      orders: 5,
      contracts_bought: 5,
      contracts_sold: 5,
      entry_premium_usd: 371.5,
      sale_proceeds_usd: firstProceeds + 61.5,
      realized_gross_pnl_usd: firstProceeds - 250 - 60,
      peak_open_acquisition_cost_usd: 371.5,
    },
  };
}
const good = fixture();
check("valid closed synthetic model and exact fill precision", () => {
  const data = validate(good);
  assert.equal(data.totals.realized_gross_pnl_usd, 15);
  assert.equal(data.groups[1].buys[0].filled_at, "0.405");
  assert.equal(data.scope.start, "09:31:00");
  assert.equal(data.scope.end, "09:35:00");
  assert.equal(data.preview, false);
  assert.equal(data.excluded_order_count, 0);
  assert.equal(data.totals.peak_open_acquisition_cost_usd, 371.5);
  assert.ok(Math.abs(data.totals.gross_pnl_over_peak_cost_percent - (15 / 371.5) * 100) < 1e-10);
});
check("negative total accepted without mutating input", () => {
  const input = fixture(true);
  const before = JSON.stringify(input);
  assert.equal(validate(input).totals.realized_gross_pnl_usd, -35);
  assert.equal(JSON.stringify(input), before);
});
check("optional public fields and unknown private fields", () => {
  const input = fixture();
  input.preview = true;
  input.excluded_order_count = 3;
  input.scope = { start: "09:30:00", end: "09:36:00" };
  input.private_source = "synthetic field must not survive projection";
  input.groups[0].internal = "synthetic audit";
  const data = validate(input);
  assert.equal(data.preview, true);
  assert.equal(data.excluded_order_count, 3);
  assert.equal(data.scope.start, "09:30:00");
  assert.equal(data.private_source, undefined);
  assert.equal(data.groups[0].internal, undefined);
});
check("mixed expirations supported without top-level expiry", () => {
  const input = fixture();
  delete input.expiry;
  input.groups[0].expiry = "2031-01-02";
  input.groups[1].expiry = "2031-01-03";
  assert.equal(validate(input).groups[1].expiry, "2031-01-03");
});
check("money rounding tolerance normalizes to fills", () => {
  const input = fixture();
  input.totals.realized_gross_pnl_usd += 0.004;
  input.groups[0].entry_premium_usd += 0.004;
  assert.equal(validate(input).totals.realized_gross_pnl_usd, 15);
});
check("peak basis frees acquisition cost after partial exits", () => {
  const input = fixture();
  input.groups[1].buys[0].order_time_et = "09:33:30";
  input.totals.peak_open_acquisition_cost_usd = 250;
  assert.equal(validate(input).totals.peak_open_acquisition_cost_usd, 250);
  assert.equal(validate(input).totals.entry_premium_usd, 371.5);
});
const badCases = [
  ["missing data", () => null],
  ["no groups", (d) => (d.groups = [])],
  ["no symbol", (d) => delete d.symbol],
  ["invalid date", (d) => (d.trade_date = "2031-02-30")],
  ["invalid expiry", (d) => (d.expiry = "2031-13-02")],
  ["expired contract", (d) => (d.expiry = "2031-01-01")],
  ["group expiry conflicts", (d) => (d.groups[0].expiry = "2031-01-03")],
  ["bad timestamp", (d) => (d.groups[0].buys[0].order_time_et = "25:01:00")],
  ["missing seconds", (d) => (d.groups[0].buys[0].order_time_et = "09:31")],
  ["zero quantity", (d) => (d.groups[0].buys[0].contracts = 0)],
  ["negative quantity", (d) => (d.groups[0].buys[0].contracts = -1)],
  ["fractional quantity", (d) => (d.groups[0].buys[0].contracts = 1.5)],
  ["string quantity", (d) => (d.groups[0].buys[0].contracts = "2")],
  ["nonfinite price", (d) => (d.groups[0].buys[0].filled_at = Infinity)],
  ["NaN price", (d) => (d.groups[0].buys[0].filled_at = NaN)],
  ["null price", (d) => (d.groups[0].buys[0].filled_at = null)],
  ["blank price", (d) => (d.groups[0].buys[0].filled_at = "")],
  ["negative price", (d) => (d.groups[0].buys[0].filled_at = -1)],
  ["zero buy premium", (d) => (d.groups[0].buys[0].filled_at = 0)],
  ["negative multiplier", (d) => (d.contract_multiplier = -100)],
  ["duplicate group id", (d) => (d.groups[1].id = 1)],
  ["blank contract", (d) => (d.groups[0].contract = " ")],
  ["missing buys", (d) => delete d.groups[0].buys],
  ["missing sells", (d) => (d.groups[0].sells = [])],
  ["unclosed group", (d) => (d.groups[0].sells[0].contracts = 2)],
  ["sell before buy", (d) => (d.groups[0].sells[0].order_time_et = "09:30:00")],
  ["incorrect group entry", (d) => (d.groups[0].entry_premium_usd += 0.006)],
  ["incorrect group proceeds", (d) => (d.groups[0].sale_proceeds_usd += 0.006)],
  ["incorrect group P/L", (d) => (d.groups[0].gross_pnl_usd += 0.006)],
  ["missing totals", (d) => delete d.totals],
  ["incorrect total quantity", (d) => (d.totals.contracts_bought = 6)],
  ["incorrect total entry", (d) => (d.totals.entry_premium_usd += 0.006)],
  ["incorrect total proceeds", (d) => (d.totals.sale_proceeds_usd += 0.006)],
  ["incorrect total P/L", (d) => (d.totals.realized_gross_pnl_usd += 0.006)],
  ["incorrect peak cost", (d) => (d.totals.peak_open_acquisition_cost_usd += 0.006)],
  ["incorrect group count", (d) => (d.totals.groups = 3)],
  ["incorrect order count", (d) => (d.totals.orders = 6)],
  ["incorrect supplied ratio", (d) => (d.totals.gross_pnl_over_peak_cost_percent = 10)],
  ["fees included", (d) => (d.totals.fees_included = true)],
  ["account return claim", (d) => (d.totals.account_return = true)],
  ["excluded count fractional", (d) => (d.excluded_order_count = 0.5)],
  ["scope excludes orders", (d) => (d.scope = { start: "09:32:00", end: "09:35:00" })],
];
for (const [name, mutate] of badCases) {
  check("reject " + name, () => {
    let input = clone(good);
    const replacement = mutate(input);
    if (name === "missing data") input = replacement;
    assert.throws(() => validate(input));
  });
}

async function exists(file) {
  try {
    return (await fs.stat(file)).isFile();
  } catch {
    return false;
  }
}
async function browserTests() {
  let modulePath = process.env.TRADING_PLAYWRIGHT_MODULE;
  if (!modulePath) {
    try {
      modulePath = createRequire(import.meta.url).resolve("playwright");
    } catch {
      modulePath = path.join(os.homedir(), ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs");
    }
  }
  assert.ok(await exists(modulePath), "Use an existing Playwright module via TRADING_PLAYWRIGHT_MODULE; nothing is installed by this test");
  const { chromium } = await import(pathToFileURL(modulePath).href);
  let executablePath = process.env.TRADING_BROWSER_EXECUTABLE;
  if (!executablePath) {
    for (const candidate of [
      "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
      "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
      chromium.executablePath(),
    ]) {
      if (await exists(candidate)) {
        executablePath = candidate;
        break;
      }
    }
  }
  assert.ok(executablePath && (await exists(executablePath)), "Use an installed browser via TRADING_BROWSER_EXECUTABLE; nothing is downloaded");
  await fs.mkdir(reportDir, { recursive: true });
  async function writeFixture(name, input) {
    const file = path.join(reportDir, name + ".html");
    const data = JSON.stringify(input).replaceAll("<", "\\u003c").replaceAll(">", "\\u003e").replaceAll("&", "\\u0026");
    await fs.writeFile(
      file,
      `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Synthetic component test</title><style>body{margin:8px;background:#06151c}trade-record{max-width:1180px;margin:auto}</style><trade-record><script type="application/json">${data}</script></trade-record><script src="${
        pathToFileURL(componentFile).href
      }"></script></html>`,
      "utf8"
    );
    return pathToFileURL(file).href;
  }
  const positiveUrl = await writeFixture("synthetic-positive", fixture());
  const negativeUrl = await writeFixture("synthetic-negative", fixture(true));
  const escaped = fixture();
  escaped.groups[0].contract = 'DEMO <img src="x" onerror="window.__unsafe=1"> & "quote"';
  escaped.excluded_order_count = 3;
  const escapedUrl = await writeFixture("synthetic-escaped", escaped);
  const preview = fixture();
  preview.preview = true;
  const previewUrl = await writeFixture("synthetic-preview", preview);
  const nextDay = fixture();
  nextDay.expiry = "2031-01-03";
  const nextDayUrl = await writeFixture("synthetic-next-day", nextDay);
  const invalid = fixture();
  invalid.groups[0].sells = [];
  const invalidUrl = await writeFixture("synthetic-invalid", invalid);
  const browser = await chromium.launch({ executablePath, headless: true });
  const results = [];
  let networkRequests = 0;
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: "zh-CN", reducedMotion: "reduce" });
    await context.route(/^https?:\/\//, (route) => {
      networkRequests++;
      return route.abort();
    });
    const page = await context.newPage();
    const host = page.locator("trade-record");
    await page.goto(positiveUrl);
    await host.locator(".shell").waitFor();
    assert.equal(await host.getAttribute("lang"), "en", "Fresh context defaults English regardless of browser locale");
    assert.equal(await host.locator(".trade").count(), 2);
    assert.equal(await host.locator("[data-fill]").count(), 5);
    assert.equal(await host.locator("[data-order]").count(), 5);
    assert.ok((await host.locator(".metric.result").getAttribute("class")).includes("gain"));
    assert.ok((await host.locator(".trade-pnl").nth(1).getAttribute("class")).includes("loss"));
    assert.ok(!(await host.locator(".shell").innerText()).includes("PRIVATE PREVIEW"));
    assert.ok((await host.locator(".shell").innerText()).includes("$0.405"));
    assert.ok((await host.locator("h1").innerText()).includes("DEMO"));
    assert.ok((await host.locator("h1").innerText()).includes("0DTE"));
    results.push("fresh English, derived ticker/expiry, precision, signs and hidden preview badge");
    await page.evaluate(() => localStorage.setItem("levy-trade-record-lang", "zh"));
    await page.reload();
    assert.equal(await page.evaluate(() => localStorage.getItem("levy-trade-record-lang")), null);
    await host.locator('[data-lang="zh"]').click();
    await page.reload();
    assert.equal(await host.getAttribute("lang"), "zh-CN");
    assert.equal(await page.evaluate(() => sessionStorage.getItem("levy-trade-record-lang")), "zh");
    results.push("session-only language selection survives reload and legacy local key removed");
    await page.goto(positiveUrl + "?lang=zh");
    assert.equal(await host.getAttribute("lang"), "zh-CN");
    await host.locator('[data-lang="en"]').click();
    await page.reload();
    assert.equal(await host.getAttribute("lang"), "en", "Reload retains user choice even with initial lang query");
    results.push("explicit preview language and subsequent user selection");
    for (const width of [1280, 390]) {
      await page.setViewportSize({ width, height: 900 });
      for (const language of ["en", "zh"]) {
        await host.locator(`[data-lang="${language}"]`).click();
        for (const view of ["groups", "orders"]) {
          await host.locator(`[data-view="${view}"]`).click();
          assert.equal(await host.locator(`[data-${view === "groups" ? "group" : "order"}-view]`).isVisible(), true);
          assert.equal(await host.locator(`[data-${view === "groups" ? "order" : "group"}-view]`).isVisible(), false);
          assert.equal(
            await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
            true,
            `No page overflow at ${width}/${language}/${view}`
          );
          const clipped = await host.evaluate((element) => {
            const shell = element.shadowRoot.querySelector(".shell").getBoundingClientRect();
            return [...element.shadowRoot.querySelectorAll(".metric,.basis,.trade,.order-list,.language")].some((item) => {
              if (!item.checkVisibility()) return false;
              const box = item.getBoundingClientRect();
              return box.left < shell.left - 1 || box.right > shell.right + 1;
            });
          });
          assert.equal(clipped, false, `Visible cards fit at ${width}/${language}/${view}`);
          results.push(`${width}px/${language}/${view}: visible view and responsive bounds`);
        }
      }
    }
    await host.locator('[data-view="groups"]').click();
    await page.screenshot({ path: path.join(reportDir, "synthetic-mobile.png"), fullPage: true });
    await page.setViewportSize({ width: 1280, height: 900 });
    await host.locator('[data-lang="en"]').click();
    await page.screenshot({ path: path.join(reportDir, "synthetic-desktop.png"), fullPage: true });
    await page.goto(negativeUrl);
    assert.ok((await host.locator(".metric.result").getAttribute("class")).includes("loss"));
    assert.ok((await host.locator(".metric.result").innerText()).includes("−$35"));
    results.push("negative result changes summary styling and signed value");
    await page.goto(escapedUrl);
    assert.equal(await host.locator("img").count(), 0);
    assert.equal(await page.evaluate(() => window.__unsafe), undefined);
    assert.ok((await host.locator(".contract").first().innerText()).includes('<img src="x"'));
    assert.ok((await host.locator(".footnote").innerText()).includes("3"));
    assert.ok(!(await host.locator(".shell").innerText()).includes("SPY"));
    results.push("labels escaped and optional exclusions generic");
    await page.goto(previewUrl);
    assert.ok((await host.locator(".shell").innerText()).includes("PRIVATE PREVIEW"));
    await page.goto(nextDayUrl);
    assert.ok((await host.locator("h1").innerText()).includes("Options"));
    assert.ok(!(await host.locator("h1").innerText()).includes("0DTE"));
    results.push("explicit preview badge and next-day expiry title");
    await page.goto(invalidUrl);
    assert.equal(await host.locator('.error[role="alert"]').count(), 1);
    assert.equal(await host.locator(".closed").count(), 0);
    assert.equal(await host.locator(".trade").count(), 0);
    results.push("malformed/unclosed input shows an error without a closed-position claim");
    await context.close();
    const cleanContext = await browser.newContext();
    const cleanPage = await cleanContext.newPage();
    await cleanPage.goto(positiveUrl);
    assert.equal(await cleanPage.locator("trade-record").getAttribute("lang"), "en");
    await cleanContext.close();
    assert.equal(networkRequests, 0);
    results.push("new session returns English; zero external network requests");
    return { checks: results.length, results, network_requests: networkRequests, browser_closed: true };
  } finally {
    await browser.close();
  }
}

assert.ok(
  process.argv.slice(2).every((arg) => arg === "--browser"),
  "Only optional --browser is supported"
);
const browser = process.argv.includes("--browser") ? await browserTests() : { skipped: "Add --browser to use installed local Playwright/browser" };
const report = { synthetic_only: true, model_checks: checks, browser };
if (process.argv.includes("--browser")) await fs.writeFile(path.join(reportDir, "test-results.json"), JSON.stringify(report, null, 2) + "\n", "utf8");
console.log(JSON.stringify(report, null, 2));
