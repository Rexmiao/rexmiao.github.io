#!/usr/bin/env node
// Private, offline review of exact X copy and ordered images. This tool never posts.
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const SITE = "https://rexy.levyquant.ai";
const PNG_LIMIT = 5 * 1024 * 1024;
const SIGNATURE = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const usage = "node bin/trading_x_preview.mjs --manifest <private.json> [--render-cards]";
const ensure = (condition, message) => {
  if (!condition) throw new Error(message);
};
const sha256 = (bytes) => createHash("sha256").update(bytes).digest("hex");
const escapeHTML = (value) =>
  String(value).replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]);
const fileHref = (value) => value.split("/").map(encodeURIComponent).join("/");

function argumentsFor(argv) {
  const result = { renderCards: false };
  for (let index = 0; index < argv.length; index++) {
    const flag = argv[index];
    if (flag === "--help" || flag === "-h") return { help: true };
    if (flag === "--render-cards") {
      ensure(!result.renderCards, "Repeated --render-cards");
      result.renderCards = true;
    } else if (flag === "--manifest") {
      ensure(!result.manifest && argv[index + 1] && !argv[index + 1].startsWith("--"), "Specify --manifest once");
      result.manifest = argv[++index];
    } else {
      throw new Error(`Unknown argument: ${flag}`);
    }
  }
  ensure(result.manifest, "--manifest is required");
  return result;
}

function within(directory, filename) {
  const relative = path.relative(directory, filename);
  return !path.isAbsolute(relative) && relative !== ".." && !relative.startsWith(`..${path.sep}`);
}

async function exists(filename) {
  try {
    return (await fs.stat(filename)).isFile();
  } catch (error) {
    if (error.code === "ENOENT") return false;
    throw error;
  }
}

async function member(directory, value, label) {
  ensure(typeof value === "string" && value.length > 0 && !/[\\\u0000-\u001f?#]/.test(value), `${label} must be a relative POSIX filename`);
  ensure(!path.posix.isAbsolute(value) && !path.win32.isAbsolute(value), `${label} must be relative`);
  ensure(
    value.split("/").every((part) => part && part !== "." && part !== ".."),
    `${label} cannot traverse directories`
  );
  const filename = path.resolve(directory, value);
  ensure(within(directory, filename), `${label} must stay in the packet directory`);
  const realParent = await fs.realpath(path.dirname(filename));
  ensure(within(directory, realParent), `${label} parent cannot escape through a link`);
  if (await exists(filename)) {
    const real = await fs.realpath(filename);
    ensure(within(directory, real), `${label} cannot escape through a link`);
    return real;
  }
  return path.join(realParent, path.basename(filename));
}

function validateManifest(value) {
  ensure(
    value && value.schema_version === 2 && Number.isInteger(value.revision) && value.revision > 0,
    "Expected schema_version 2 and a positive revision"
  );
  ensure(value.approved == null || typeof value.approved === "boolean", "approved must be a boolean when provided");
  ensure(
    !value.approved && !["posted", "sending", "unknown"].includes(value.status) && !(value.live_posts_sent > 0),
    "Use a new packet directory; approved or posted packets are immutable"
  );
  ensure(typeof value.account === "string" && /^[A-Za-z0-9_]{1,15}$/.test(value.account), "Specify the exact target account without @");
  ensure(
    typeof value.route === "string" && /^\/projects\/trading-reflections\/[a-z0-9-]+\/$/.test(value.route),
    "Specify the canonical article route"
  );
  const text = value.text;
  ensure(
    typeof text === "string" && text.trim() && text === text.normalize("NFC"),
    "Exact text must be nonempty NFC text; this tool never rewrites copy"
  );
  ensure(
    [...text].every((char) => (char === "\n" || char.codePointAt(0) >= 32) && !(char.codePointAt(0) >= 0xd800 && char.codePointAt(0) <= 0xdfff)),
    "Text contains invalid control characters"
  );
  const url = SITE + value.route;
  const urls = text.match(/https?:\/\/\S+/g) || [];
  ensure(urls.length === 1 && urls[0] === url && text.endsWith(url), "End exact text with its single canonical article URL");
  const weightedLength = [...text.replace(url, "a".repeat(23))].reduce((sum, char) => sum + (char.codePointAt(0) < 128 ? 1 : 2), 0);
  const postFormat = value.post_format === undefined ? "standard" : value.post_format;
  ensure(["standard", "long"].includes(postFormat), "post_format must be standard or explicitly long");
  const limit = postFormat === "long" ? 25000 : 280;
  ensure(weightedLength <= limit, `Text exceeds the conservative ${limit}-character ${postFormat} budget`);
  ensure(Array.isArray(value.images) && value.images.length >= 1 && value.images.length <= 4, "Include one to four reviewed PNG images");
  ensure(value.community_line == null || typeof value.community_line === "string", "community_line must be text when provided");
  ensure(
    !value.community_line || text.includes(value.community_line),
    "community_line must already appear in exact text; this tool never appends copy"
  );
  return { url, weightedLength };
}

async function resolvePlaywright() {
  const selected = process.env.TRADING_PLAYWRIGHT_MODULE;
  if (selected) {
    ensure(path.isAbsolute(selected) && (await exists(selected)), "TRADING_PLAYWRIGHT_MODULE must point to an existing absolute module file");
    return selected;
  }
  const executableDirectory = path.dirname(process.execPath);
  const candidates = [
    path.join(executableDirectory, "node_modules/playwright/index.mjs"),
    path.resolve(executableDirectory, "../node_modules/playwright/index.mjs"),
    path.resolve(executableDirectory, "../../node_modules/playwright/index.mjs"),
    path.join(os.homedir(), ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs"),
  ];
  try {
    candidates.unshift(createRequire(import.meta.url).resolve("playwright"));
  } catch {}
  for (const candidate of candidates) if (await exists(candidate)) return candidate;
  throw new Error("Existing Playwright was not found; set TRADING_PLAYWRIGHT_MODULE. No dependency was installed");
}

async function resolveBrowser(chromium) {
  const selected = process.env.TRADING_BROWSER_EXECUTABLE;
  if (selected) {
    ensure(path.isAbsolute(selected) && (await exists(selected)), "TRADING_BROWSER_EXECUTABLE must point to an existing absolute executable");
    return selected;
  }
  const candidates =
    process.platform === "win32"
      ? [process.env["ProgramFiles(x86)"], process.env.ProgramFiles]
          .filter(Boolean)
          .flatMap((directory) => [
            path.join(directory, "Microsoft/Edge/Application/msedge.exe"),
            path.join(directory, "Google/Chrome/Application/chrome.exe"),
          ])
      : ["/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"];
  try {
    candidates.push(chromium.executablePath());
  } catch {}
  for (const candidate of candidates) if (await exists(candidate)) return candidate;
  throw new Error("An existing browser was not found; set TRADING_BROWSER_EXECUTABLE. No browser was installed");
}

function reviewHTML(manifest, url, weightedLength) {
  const copy = escapeHTML(manifest.text).replace(
    escapeHTML(url),
    `<a href="${escapeHTML(url)}" target="_blank" rel="noreferrer">${escapeHTML(url)}</a>`
  );
  const images = manifest.images
    .map(
      (image) =>
        `<section><p class="caption">图 ${image.order} · ${escapeHTML(image.filename)}</p><a href="${fileHref(
          image.filename
        )}" target="_blank"><img src="${fileHref(image.filename)}" alt="${escapeHTML(image.alt || `Image ${image.order}`)}"></a></section>`
    )
    .join("");
  const community = manifest.community_line ? `<p>正文社区介绍：${escapeHTML(manifest.community_line)}</p>` : "";
  const branding = manifest.brand ? `<p>配图品牌：${escapeHTML(manifest.brand)}</p>` : "";
  const postFormat = manifest.post_format === "long" ? "长帖（需 X Premium）" : "标准帖";
  const limit = manifest.post_format === "long" ? 25000 : 280;
  return `<!doctype html><html lang="${
    manifest.language === "zh" ? "zh-CN" : "en"
  }"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>X 图文预览 · 待确认</title><style>
*{box-sizing:border-box}body{margin:0;background:#edf2f6;color:#162d41;font:18px/1.7 "Microsoft YaHei","Segoe UI",sans-serif;padding:32px 22px}main{max-width:950px;margin:auto}.status{color:#526f83;margin-bottom:18px}.status p{margin:3px 0}.post{background:white;border:1px solid #d6e1e8;border-radius:22px;padding:34px}.account{font-size:23px;font-weight:700;margin-bottom:24px}.account span{display:block;font-size:17px;color:#60798b;font-weight:400}.copy{white-space:pre-wrap;overflow-wrap:anywhere;font-size:27px;line-height:1.75;margin-bottom:28px}.copy a{font-size:21px;color:#07879a;text-decoration:none}.gallery{display:grid;gap:24px}.gallery img{width:100%;display:block;border-radius:14px}.caption{font-size:17px;margin:0 0 9px;color:#5b7689}.note{font-size:17px;line-height:1.75;color:#5b7689;margin-top:20px;overflow-wrap:anywhere}
</style><body><main><div class="status"><p>待确认 · 尚未发送 · 完整图文预览</p><p>版本 ${manifest.revision} · ${
    manifest.images.length
  } 张配图 · ${postFormat} · 保守加权 ${weightedLength} / ${limit}</p>${branding}${community}</div><article class="post"><header class="account">@${escapeHTML(
    manifest.account
  )}<span>准确正文与附件顺序如下</span></header><div class="copy">${copy}</div><div class="gallery">${images}</div></article><p class="note">原文链接：<a href="${escapeHTML(
    url
  )}" target="_blank" rel="noreferrer">${escapeHTML(
    url
  )}</a><br>此页面为发布前审核示意。X 的缩略图裁切可能不同；点击图片可查看完整尺寸。</p></main></body></html>`;
}

async function loadedImages(page) {
  for (const image of await page.locator("img").all()) {
    await image.evaluate((value) => {
      if (!value.complete || !value.naturalWidth) throw new Error("A local image failed to load");
    });
  }
}

async function renderCard(page, source, filename) {
  await page.goto(pathToFileURL(source).href);
  await page.evaluate(() => document.fonts.ready);
  const fit = await page.evaluate(() => {
    const sheet = document.querySelector(".sheet");
    if (!sheet) return false;
    const content = document.querySelector(".balance") || document.querySelector(".lesson");
    const footer = document.querySelector(".foot");
    const gapFits = !content || !footer || content.getBoundingClientRect().bottom + 20 < footer.getBoundingClientRect().top;
    const panelsFit = [...document.querySelectorAll(".panel")].every(
      (panel) => panel.scrollWidth <= panel.clientWidth + 1 && panel.scrollHeight <= panel.clientHeight + 1
    );
    return gapFits && panelsFit && sheet.scrollWidth <= sheet.clientWidth + 1 && sheet.scrollHeight <= sheet.clientHeight + 1;
  });
  ensure(fit, "A card lacks .sheet, clips content, or overlaps its footer");
  await loadedImages(page);
  await page.locator(".sheet").screenshot({ path: filename });
}

async function main() {
  const args = argumentsFor(process.argv.slice(2));
  if (args.help) {
    console.log(usage);
    return;
  }
  const repository = await fs.realpath(path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."));
  const privateRoot = await fs.realpath(path.join(path.dirname(repository), ".work/trading-reflections"));
  const manifestPath = await fs.realpath(path.resolve(args.manifest));
  ensure(
    within(privateRoot, manifestPath) && !within(repository, manifestPath),
    "The review manifest must stay in the private Trading Reflections workspace"
  );
  const packetDirectory = path.dirname(manifestPath);
  const before = await fs.readFile(manifestPath);
  const manifest = JSON.parse(before.toString("utf8"));
  const { url, weightedLength } = validateManifest(manifest);
  const htmlPath = await member(packetDirectory, "x-preview.html", "preview HTML");
  const screenshotPath = await member(packetDirectory, "x-preview.png", "preview screenshot");
  const identityFor = (filename) => (process.platform === "win32" ? filename.toLowerCase() : filename);
  const reserved = new Set([manifestPath, htmlPath, screenshotPath].map(identityFor));
  const inputs = [];
  const seen = new Set();
  for (const [index, image] of manifest.images.entries()) {
    ensure(image && image.order === index + 1 && /\.png$/i.test(image.filename || ""), "Image slots must be sequential and reference PNG files");
    const filename = await member(packetDirectory, image.filename, "image filename");
    const identity = identityFor(filename);
    ensure(!seen.has(identity) && !reserved.has(identity), "Images must be distinct and cannot overwrite preview output");
    seen.add(identity);
    let source;
    if (image.source_html != null) {
      ensure(/\.html?$/i.test(image.source_html), "source_html must reference a local HTML file");
      source = await member(packetDirectory, image.source_html, "source_html");
      ensure(!reserved.has(identityFor(source)), "source_html cannot be generated preview output");
    }
    const ready = await exists(filename);
    ensure(
      ready || (args.renderCards && source && (await exists(source))),
      "Provide the existing PNG, or --render-cards with an existing source_html"
    );
    if (ready) {
      const size = (await fs.stat(filename)).size;
      ensure(size > 8 && size <= PNG_LIMIT, "Each PNG must be nonempty and at most 5 MB");
      ensure((await fs.readFile(filename)).subarray(0, 8).equals(SIGNATURE), "Image has an invalid PNG signature");
    }
    inputs.push({ image, filename, source, ready });
  }
  const playwright = await import(pathToFileURL(await resolvePlaywright()).href);
  const chromium = playwright.chromium || playwright.default?.chromium;
  ensure(chromium?.launch, "The selected module does not provide Playwright chromium");
  const browser = await chromium.launch({
    executablePath: await resolveBrowser(chromium),
    headless: true,
    args: ["--disable-gpu", "--no-first-run"],
  });
  try {
    const context = await browser.newContext({
      viewport: { width: 1600, height: 1240 },
      deviceScaleFactor: 1,
      javaScriptEnabled: false,
      serviceWorkers: "block",
    });
    await context.route("**/*", async (route) => {
      const requestURL = new URL(route.request().url());
      if (["data:", "blob:"].includes(requestURL.protocol)) return route.continue();
      if (requestURL.protocol === "file:") {
        try {
          const target = await fs.realpath(fileURLToPath(requestURL));
          if (within(packetDirectory, target)) return route.continue();
        } catch {}
      }
      return route.abort();
    });
    const card = await context.newPage();
    for (const input of inputs) {
      if (!input.ready) await renderCard(card, input.source, input.filename);
      const bytes = await fs.readFile(input.filename);
      ensure(
        bytes.length > 8 && bytes.length <= PNG_LIMIT && bytes.subarray(0, 8).equals(SIGNATURE),
        "Rendered image must be a valid PNG of at most 5 MB"
      );
      input.image.sha256 = sha256(bytes);
      input.image.bytes = bytes.length;
    }
    await fs.writeFile(htmlPath, reviewHTML(manifest, url, weightedLength), "utf8");
    const preview = await context.newPage();
    await preview.setViewportSize({ width: 1040, height: 1400 });
    await preview.goto(pathToFileURL(htmlPath).href);
    await preview.evaluate(() => document.fonts.ready);
    await loadedImages(preview);
    await preview.screenshot({ path: screenshotPath, fullPage: true });
    manifest.review_sha256 = sha256(JSON.stringify({ account: manifest.account, text: manifest.text, images: manifest.images }));
    manifest.approved = false;
    ensure((await fs.readFile(manifestPath)).equals(before), "The packet changed during rendering; review the latest version before retrying");
    await fs.writeFile(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
    console.log(
      JSON.stringify({
        status: "preview_ready",
        manifest: manifestPath,
        preview_html: htmlPath,
        preview_image: screenshotPath,
        images: manifest.images.length,
        weighted_length: weightedLength,
        review_sha256: manifest.review_sha256,
        published: false,
      })
    );
  } finally {
    await browser.close();
  }
}

try {
  await main();
} catch (error) {
  console.error(JSON.stringify({ error: error.message, published: false }));
  process.exitCode = 1;
}
