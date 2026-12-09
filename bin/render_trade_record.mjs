#!/usr/bin/env node
// Render reviewed local ledgers only. No website, broker, authentication or X calls.
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PRIVATE = path.resolve(REPO, "../.work/trading-reflections");
const usage =
  "node bin/render_trade_record.mjs --input <private-ledger.json> --output-dir <new-private-directory> [--playwright-module <installed-module>] [--browser <installed-browser>]";
const ensure = (ok, message) => {
  if (!ok) throw new Error(message);
};
const sha = (bytes) => createHash("sha256").update(bytes).digest("hex");
const within = (root, value) => {
  const relative = path.relative(root, value);
  return relative === "" || (!path.isAbsolute(relative) && relative !== ".." && !relative.startsWith(`..${path.sep}`));
};
async function exists(file) {
  try {
    return (await fs.stat(file)).isFile();
  } catch {
    return false;
  }
}
function argsFor(argv) {
  const args = {};
  const names = new Set(["--input", "--output-dir", "--playwright-module", "--browser"]);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--help" || argv[i] === "-h") return { help: true };
    ensure(names.has(argv[i]) && argv[i + 1] && !argv[i + 1].startsWith("--") && !args[argv[i]], "Unknown, repeated or incomplete argument");
    args[argv[i]] = argv[++i];
  }
  ensure(args["--input"] && args["--output-dir"], usage);
  return args;
}
const pick = (value, fields) => Object.fromEntries(fields.filter((key) => value?.[key] !== undefined).map((key) => [key, value[key]]));
function project(input) {
  ensure(input && Array.isArray(input.groups), "Ledger must contain trade groups");
  ensure(
    input.totals?.fees_included !== true && input.totals?.account_return !== true,
    "Use gross trade costs and P/L, not account returns or fee-inclusive totals"
  );
  const result = pick(input, ["trade_date", "symbol", "expiry", "contract_multiplier"]);
  result.groups = input.groups.map((group) => {
    const next = pick(group, ["id", "contract", "expiry", "entry_premium_usd", "sale_proceeds_usd", "gross_pnl_usd"]);
    for (const side of ["buys", "sells"]) {
      ensure(Array.isArray(group[side]), "Each group needs buy and sell records");
      next[side] = group[side].map((fill) => pick(fill, ["order_time_et", "contracts", "filled_at"]));
    }
    return next;
  });
  result.totals = pick(input.totals, [
    "contracts_bought",
    "contracts_sold",
    "entry_premium_usd",
    "sale_proceeds_usd",
    "realized_gross_pnl_usd",
    "peak_open_acquisition_cost_usd",
    "gross_pnl_over_peak_cost_percent",
    "gross_pnl_over_cumulative_entry_percent",
  ]);
  const times = result.groups.flatMap((g) => [...g.buys, ...g.sells].map((r) => r.order_time_et)).sort();
  result.scope = input.scope ? pick(input.scope, ["start", "end"]) : { start: times[0], end: times.at(-1) };
  result.excluded_order_count = input.excluded_order_count ?? input.excluded_non_qqq_orders?.length ?? 0;
  result.preview = input.preview === true;
  return result;
}
async function installedPlaywright(explicit) {
  const selected = explicit || process.env.TRADING_PLAYWRIGHT_MODULE;
  if (selected) {
    ensure(path.isAbsolute(selected) && (await exists(selected)), "Select an existing Playwright module");
    return selected;
  }
  const candidates = [path.join(os.homedir(), ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs")];
  try {
    candidates.unshift(createRequire(import.meta.url).resolve("playwright"));
  } catch {}
  for (const file of candidates) if (await exists(file)) return file;
  throw new Error("Existing Playwright not found; set TRADING_PLAYWRIGHT_MODULE. No dependency was installed");
}
async function installedBrowser(explicit, chromium) {
  const selected = explicit || process.env.TRADING_BROWSER_EXECUTABLE;
  if (selected) {
    ensure(path.isAbsolute(selected) && (await exists(selected)), "Select an existing browser executable");
    return selected;
  }
  const candidates =
    process.platform === "win32"
      ? [process.env["ProgramFiles(x86)"], process.env.ProgramFiles]
          .filter(Boolean)
          .flatMap((p) => [path.join(p, "Microsoft/Edge/Application/msedge.exe"), path.join(p, "Google/Chrome/Application/chrome.exe")])
      : ["/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"];
  try {
    candidates.push(chromium.executablePath());
  } catch {}
  for (const file of candidates) if (await exists(file)) return file;
  throw new Error("Existing browser not found; set TRADING_BROWSER_EXECUTABLE. No browser was installed");
}
function demoHTML(data) {
  const encoded = JSON.stringify(data, null, 2).replace(/</g, "\\u003c");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Trade record · private preview</title><style>body{margin:0;background:#051119}main{max-width:1140px;margin:auto;padding:34px 24px 64px}@media(max-width:600px){main{padding:12px 8px 32px}}</style><script defer src="trade-record.js"></script></head><body><main><trade-record><script type="application/json">${encoded}</script></trade-record></main></body></html>`;
}
async function main() {
  const args = argsFor(process.argv.slice(2));
  if (args.help) {
    console.log(usage);
    return;
  }
  const input = await fs.realpath(path.resolve(args["--input"]));
  const root = await fs.realpath(PRIVATE);
  let output = path.resolve(args["--output-dir"]);
  ensure(within(root, input) && !within(REPO, input), "Input ledger must remain in the private journal directory");
  ensure(within(root, output) && !within(REPO, output), "Output must remain in the private journal directory");
  // Resolve the nearest existing ancestor before creating anything through a link.
  let ancestor = output;
  while (true) {
    try {
      const resolved = await fs.realpath(ancestor);
      const destination = path.resolve(resolved, path.relative(ancestor, output));
      ensure(within(root, destination) && !within(REPO, destination), "Output ancestor resolves outside the private journal directory");
      break;
    } catch (error) {
      if (error.code !== "ENOENT") throw error;
      const parent = path.dirname(ancestor);
      ensure(parent !== ancestor, "Output has no existing private ancestor");
      ancestor = parent;
    }
  }
  await fs.mkdir(output, { recursive: true });
  output = await fs.realpath(output);
  ensure(within(root, output) && !within(REPO, output), "Output resolves outside the private journal directory");
  const targets = ["preview.html", "trade-data.json", "trade-record.js", "record-en.png", "record-zh.png", "component-render.json"];
  for (const name of targets)
    ensure(!(await exists(path.join(output, name))), "Choose a new output directory; existing previews and approved images are never overwritten");
  const data = project(JSON.parse(await fs.readFile(input, "utf8")));
  const component = await fs.readFile(path.join(REPO, "assets/js/trade-record.js"));
  const modulePath = await installedPlaywright(args["--playwright-module"]);
  const playwright = await import(pathToFileURL(modulePath).href);
  const chromium = playwright.chromium || playwright.default?.chromium;
  const browserPath = await installedBrowser(args["--browser"], chromium);
  await fs.writeFile(path.join(output, "trade-record.js"), component);
  await fs.writeFile(path.join(output, "trade-data.json"), JSON.stringify(data, null, 2) + "\n");
  await fs.writeFile(path.join(output, "preview.html"), demoHTML(data));
  const browser = await chromium.launch({ executablePath: browserPath, headless: true, args: ["--disable-gpu", "--no-first-run"] });
  const images = [];
  try {
    for (const language of ["en", "zh"]) {
      const context = await browser.newContext({
        viewport: { width: 1280, height: 920 },
        offline: true,
        reducedMotion: "reduce",
        serviceWorkers: "block",
      });
      try {
        const page = await context.newPage();
        const errors = [];
        page.on("pageerror", (e) => errors.push(String(e)));
        const url = pathToFileURL(path.join(output, "preview.html"));
        url.searchParams.set("lang", language);
        await page.goto(url.href);
        await page.evaluate(() => customElements.whenDefined("trade-record"));
        await page.evaluate(() => document.fonts.ready);
        const qa = await page.evaluate(() => {
          const r = document.querySelector("trade-record");
          const s = r.shadowRoot;
          return {
            error: Boolean(s.querySelector(".error")),
            language: r.lang,
            groups: s.querySelectorAll("[data-group]").length,
            fills: s.querySelectorAll("[data-group-view] [data-fill]").length,
            overflow: document.documentElement.scrollWidth > innerWidth + 1,
          };
        });
        const orderCount = data.groups.reduce((n, g) => n + g.buys.length + g.sells.length, 0);
        ensure(
          !qa.error && !qa.overflow && !errors.length && qa.groups === data.groups.length && qa.fills === orderCount,
          "Trade record validation or local rendering failed"
        );
        ensure(qa.language === (language === "zh" ? "zh-CN" : "en"), "Component language mismatch");
        const filename = `record-${language}.png`;
        await page
          .locator("trade-record")
          .locator(".shell")
          .screenshot({ path: path.join(output, filename) });
        const bytes = await fs.readFile(path.join(output, filename));
        ensure(bytes.length <= 5 * 1024 * 1024, "Full-record image exceeds the X PNG limit");
        images.push({ language, filename, bytes: bytes.length, sha256: sha(bytes), ...qa });
      } finally {
        await context.close();
      }
    }
  } finally {
    await browser.close();
  }
  const report = {
    schema_version: 1,
    status: "private_preview_ready",
    images,
    component_sha256: sha(component),
    data_sha256: sha(await fs.readFile(path.join(output, "trade-data.json"))),
    network_access: false,
    website_checks: 0,
    x_calls: 0,
    published: false,
  };
  await fs.writeFile(path.join(output, "component-render.json"), JSON.stringify(report, null, 2) + "\n");
  console.log(
    JSON.stringify({
      status: report.status,
      preview: path.join(output, "preview.html"),
      images: images.map(({ filename, sha256, bytes }) => ({ filename, sha256, bytes })),
      website_checks: 0,
      x_calls: 0,
    })
  );
}
main().catch((error) => {
  console.error(JSON.stringify({ status: "failed", message: error.message }));
  process.exitCode = 1;
});
