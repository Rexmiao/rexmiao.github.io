/* Standalone closed-premium trade record. No network, broker or publishing actions. */
(() => {
  "use strict";
  const copy = {
    en: {
      title: "Trade record",
      private: "PRIVATE PREVIEW",
      date: "Trade date",
      expiration: "Expiration",
      options: "Options",
      scope: "Recorded window",
      buyCount: "Bought",
      sellCount: "Sold",
      contracts: "contracts",
      closed: "All illustrated groups closed",
      entry: "Cumulative entry premium",
      proceeds: "Sale proceeds",
      pnl: "Realized gross P/L",
      beforeFees: "Before commissions and fees",
      peak: "Peak open-position entry cost",
      cumulative: "Cumulative entry premium basis",
      ratioNote: "Both ratios refer to the illustrated trades. Neither is an account return. Cumulative premiums include recycled capital.",
      groups: "Matched trades",
      orders: "All orders",
      count: "trade groups",
      orderCount: "filled orders",
      contract: "Contract",
      buy: "Buy",
      sell: "Sell",
      time: "Order time · ET",
      qty: "Contracts",
      price: "Fill price",
      amount: "Cash amount",
      cost: "Entry cost",
      returned: "Sale proceeds",
      total: "TOTAL",
      recordNote:
        "Times follow the supplied order summary in Eastern Time; prices use actual filled values. The illustrated window is not a complete account statement.",
      excluded: "Other orders outside this record",
      brand: "TRADING REFLECTIONS",
      error: "Unable to display this trade record.",
    },
    zh: {
      title: "交易记录",
      private: "私有预览",
      date: "交易日",
      expiration: "到期日",
      options: "期权",
      scope: "图示时段",
      buyCount: "买入",
      sellCount: "卖出",
      contracts: "张",
      closed: "图示交易全部平仓",
      entry: "累计买入权利金",
      proceeds: "累计卖出回款",
      pnl: "已实现毛盈亏",
      beforeFees: "未扣佣金及费用",
      peak: "峰值未平仓买入成本口径",
      cumulative: "累计买入权利金口径",
      ratioNote: "两项均为图示交易口径，不是账户收益率。累计买入权利金包含资金重复周转。",
      groups: "按交易分组",
      orders: "全部订单",
      count: "组交易",
      orderCount: "条成交订单",
      contract: "合约",
      buy: "买入",
      sell: "卖出",
      time: "下单时间 · ET",
      qty: "张数",
      price: "成交价",
      amount: "金额",
      cost: "买入成本",
      returned: "卖出回款",
      total: "合计",
      recordNote: "时间沿用所提供记录的美东下单时间，价格取实际成交值。这里只展示图示时段，不代表完整账户记录。",
      excluded: "不计入本记录的其他订单",
      brand: "TRADING REFLECTIONS",
      error: "暂时无法显示这份交易记录。",
    },
  };
  const css = `
    :host{display:block;container-type:inline-size;color:#eaf3f7;font:15px/1.65 "Segoe UI","Microsoft YaHei",sans-serif;font-variant-numeric:tabular-nums;--mint:#85e6c9;--muted:#9cb8c7;--gold:#f3cb79;--loss:#ff9389;--line:#294653;--panel:#0c2531}
    *{box-sizing:border-box}button{font:inherit;cursor:pointer}button:focus-visible,a:focus-visible{outline:2px solid var(--gold);outline-offset:4px}[hidden]{display:none!important}
    .shell{padding:32px;background:linear-gradient(140deg,#0b202b,#07151f 65%);border:1px solid var(--line);border-radius:24px;overflow:hidden}
    .eyebrow{display:flex;align-items:center;justify-content:space-between;gap:12px;color:var(--muted);font-size:12px;letter-spacing:.12em}.brand{color:var(--mint);font-weight:700}
    .top{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;margin:24px 0 18px}h1{margin:0;font-size:clamp(30px,4vw,45px);line-height:1.2;letter-spacing:-.025em}h1 small{display:inline-block;margin-left:12px;vertical-align:middle;font-size:16px;letter-spacing:.02em;color:var(--muted);white-space:nowrap}
    .date{color:var(--muted);margin:12px 0 0}.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.chip{font-size:12px;border:1px solid var(--line);padding:4px 10px;border-radius:20px;color:#bcd0da}.chip.accent{border-color:#47736b;color:var(--mint)}
    .language{display:grid;grid-template-columns:1fr 1fr;position:relative;background:#112f3c;border:1px solid #365361;border-radius:22px;padding:3px;min-width:105px;flex-shrink:0}
    .language:before{content:"";position:absolute;top:3px;bottom:3px;left:3px;width:calc(50% - 3px);border-radius:18px;background:var(--mint);transform:translateX(var(--lang-offset,0%));transition:transform .15s ease}
    .language button{position:relative;z-index:1;border:0;background:none;padding:4px 10px;border-radius:18px;color:#aec5d1;font-size:13px;font-weight:700}.language button[aria-pressed=true]{color:#08222d}
    .balance{display:flex;gap:22px;align-items:center;padding:14px 0 21px;border-bottom:1px solid var(--line);margin-bottom:24px;flex-wrap:wrap}.balance b{font-size:20px;color:#f4f8fa}.balance .closed{color:var(--mint);font-size:13px;margin-left:auto}
    .summary{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:14px}.metric{padding:22px;background:var(--panel);border:1px solid var(--line);border-radius:15px;min-width:0}.metric .label{color:var(--muted);font-size:13px}.metric strong{display:block;font-size:clamp(26px,3.3vw,42px);line-height:1.35;letter-spacing:-.03em;margin-top:9px;white-space:nowrap}.metric.result.loss{background:#2a2229;border-color:#74474a}.metric.result.gain{background:#14352e;border-color:#477568}.metric.result.loss .label{color:#e3b7b5}.metric.result.gain .label{color:#b2dece}.metric .sub{color:var(--muted);font-size:12px;margin-top:7px}
    .loss{color:var(--loss)}.gain{color:var(--mint)}
    .capital{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}.basis{border:1px solid var(--line);border-radius:14px;padding:18px 22px;background:#0a202b}.basis .label{font-size:13px;color:#b7cbd5}.basis .numbers{display:flex;gap:10px;justify-content:space-between;align-items:baseline;margin-top:9px;flex-wrap:wrap}.basis strong{font-size:26px}.basis .percent{font-size:29px;font-weight:700}.expiry{display:block;color:var(--muted);font-size:11px;font-weight:400;letter-spacing:0}.basis .formula{font-size:12px;color:var(--muted);margin-top:7px}.capital-note{font-size:12px;color:var(--muted);margin:12px 0 25px;line-height:1.8}
    .toolbar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:12px 0}.views{display:inline-flex;background:#0c2531;border:1px solid var(--line);border-radius:10px;padding:3px;gap:3px}.views button{padding:6px 13px;border:0;border-radius:7px;background:none;color:var(--muted);font-size:13px}.views button[aria-pressed=true]{color:#eff9f6;background:#24524f}.counts{font-size:12px;color:var(--muted)}
    .trade{border:1px solid var(--line);background:#0b222e;border-radius:14px;margin-top:12px;overflow:hidden}.trade-head{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:15px 18px;background:#102d39;border-bottom:1px solid var(--line)}.contract{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:700}.index{font-size:11px;font-weight:500;color:var(--muted);min-width:20px}.trade-pnl{font-size:21px;font-weight:700;white-space:nowrap}
    .legs{display:grid;grid-template-columns:1fr 1fr}.leg{padding:15px 18px}.leg+ .leg{border-left:1px solid var(--line)}.leg-title{font-size:11px;color:var(--gold);margin-bottom:7px;letter-spacing:.06em}.fill{display:grid;grid-template-columns:88px 1fr;gap:12px;align-items:baseline;margin-top:5px;font-size:14px}.fill time{color:#c1d5df}.fill .fill-price{text-align:right;white-space:nowrap}
    .trade-bottom{display:grid;grid-template-columns:1fr 1fr;gap:16px;border-top:1px solid var(--line);padding:11px 18px;background:#0a1e28;color:var(--muted);font-size:12px}.trade-bottom span:last-child{text-align:right}.trade-bottom b{color:#d9e7ed;font-weight:500;margin-left:6px}
    .total{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:18px;border:1px solid #557077;border-radius:13px;margin-top:16px}.total strong{font-size:25px}.total .total-label{font-weight:600}.total small{display:block;color:var(--muted);font-size:11px;margin-top:3px}
    .order-item{display:grid;grid-template-columns:90px 1.5fr 65px 75px 85px 100px;gap:10px;align-items:center;border-bottom:1px solid var(--line);padding:13px 12px;font-size:13px}.order-item.heading{font-size:11px;color:var(--muted);padding-top:8px}.order-item .numeric{text-align:right}.order-side{font-size:11px;border-radius:5px;padding:2px 5px;text-align:center;background:#213b51;color:#aed3f6}.order-side.sell{background:#3c3424;color:#efcf8a}.order-contract{font-weight:600}.order-item:last-child{border-bottom:0}.order-list{border:1px solid var(--line);border-radius:13px;background:#0b222e;overflow:hidden}.mobile-label{display:none}
    .footnote{color:var(--muted);font-size:12px;line-height:1.9;margin:20px 0}.footer{display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:1px solid var(--line);padding-top:18px;font-size:12px;color:var(--muted)}.footer .wordmark{color:var(--mint);font-size:16px;letter-spacing:.04em;font-weight:700}.footer a{color:var(--muted);text-decoration:none}.error{border:1px solid var(--loss);padding:20px;border-radius:12px}
    @container(max-width:760px){.shell{padding:20px 16px;border-radius:17px}.summary{grid-template-columns:1fr 1fr;gap:10px}.metric{padding:16px}.metric.result{grid-column:1/-1}.metric.result strong{font-size:44px}.summary .metric:not(.result) strong{font-size:28px}.capital{grid-template-columns:1fr}.top{flex-direction:column;gap:14px}.language{order:-1;align-self:flex-end}h1 small{display:block;margin-top:8px;margin-left:0}.balance{gap:14px}.balance .closed{width:100%;margin-left:0}.counts{width:100%}.trade-head{padding:13px 14px}.contract{font-size:17px}.trade-pnl{font-size:19px}.legs{grid-template-columns:1fr}.leg{padding:12px 14px}.leg+.leg{border-left:0;border-top:1px solid var(--line)}.trade-bottom{padding:10px 14px;gap:10px;font-size:11px}.trade-bottom b{display:block;margin-left:0;font-size:13px}.fill{font-size:14px}.order-item{grid-template-columns:1fr auto;gap:5px 12px;padding:13px}.order-item.heading{display:none}.order-item .order-contract{grid-row:2;grid-column:1}.order-item .order-side{grid-row:1;grid-column:2}.order-item .quantity{grid-row:2;grid-column:2}.order-item .price{grid-row:3;grid-column:1;text-align:left}.order-item .amount{grid-row:3;grid-column:2}.mobile-label{display:inline;color:var(--muted);font-size:10px;margin-right:5px}.footer{align-items:flex-start}}
    @media(prefers-reduced-motion:reduce){.language:before{transition:none}}
  `;

  const escape = (value) => String(value).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const cash = (value, signed = false) => {
    const n = Number(value);
    return (n < 0 ? "−" : signed && n > 0 ? "+" : "") + "$" + Math.abs(n).toLocaleString("en-US", { maximumFractionDigits: 2 });
  };
  const percent = (value) => (Number(value) < 0 ? "−" : "") + Math.abs(Number(value)).toFixed(2) + "%";
  const sign = (value) => (Number(value) < 0 ? "loss" : Number(value) > 0 ? "gain" : "");
  const assert = (value, message) => {
    if (!value) throw new TypeError(message);
  };
  const number = (value, label, min = -1e12) => {
    assert(typeof value === "number" || typeof value === "string", label + " must be numeric");
    if (typeof value === "string") assert(/^-?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(value), label + " must be a decimal");
    const n = Number(value);
    assert(Number.isFinite(n) && n >= min && Math.abs(n) <= 1e12, label + " is out of range");
    return n;
  };
  const integer = (value, label, min = 1) => {
    assert(Number.isSafeInteger(value) && value >= min, label + " must be an integer");
    return value;
  };
  const date = (value, label) => {
    assert(typeof value === "string" && /^\d{4}-\d{2}-\d{2}$/.test(value), label + " must be YYYY-MM-DD");
    assert(new Date(value + "T00:00:00Z").toISOString().slice(0, 10) === value, label + " is invalid");
    return value;
  };
  const time = (value, label) => {
    assert(typeof value === "string" && /^(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d$/.test(value), label + " must be HH:MM:SS");
    return value;
  };
  const label = (value, name) => {
    assert(typeof value === "string" && value.trim() && value.length <= 200, name + " is missing");
    return value;
  };
  const near = (actual, expected, name) => assert(Math.abs(actual - expected) <= 0.005 + 1e-9, name + " does not match its orders");
  function validate(input) {
    assert(input && typeof input === "object" && !Array.isArray(input), "A trade-record object is required");
    const tradeDate = date(input.trade_date, "trade_date"),
      symbol = label(input.symbol, "symbol"),
      multiplier = integer(input.contract_multiplier, "contract_multiplier");
    assert(input.groups?.length && Array.isArray(input.groups) && input.groups.length <= 1000, "Closed trade groups are required");
    const events = [],
      ids = new Set();
    let bought = 0,
      sold = 0,
      entry = 0,
      proceeds = 0;
    const groups = input.groups.map((g, index) => {
      assert(g && typeof g === "object", "Invalid group");
      const id = integer(g.id ?? index + 1, "group.id");
      assert(!ids.has(id), "Duplicate group id");
      ids.add(id);
      const contract = label(g.contract, "contract"),
        expiry = date(g.expiry ?? input.expiry, "group.expiry");
      assert(expiry >= tradeDate, "Expiration precedes the trading date");
      assert(Array.isArray(g.buys) && g.buys.length && Array.isArray(g.sells) && g.sells.length, "Every group needs buys and sells");
      let buyQty = 0,
        sellQty = 0,
        cost = 0,
        returned = 0;
      const rows = (items, side) =>
        items.map((r) => {
          const at = time(r.order_time_et, "order_time_et"),
            qty = integer(r.contracts, "contracts"),
            price = number(r.filled_at, "filled_at", 0);
          assert(side !== "buy" || price > 0, "Buy premiums must be positive");
          if (side === "buy") {
            buyQty += qty;
            cost += price * qty * multiplier;
          } else {
            sellQty += qty;
            returned += price * qty * multiplier;
          }
          events.push({ time: at, side, id, qty, price, sequence: events.length });
          return { order_time_et: at, contracts: qty, filled_at: String(r.filled_at) };
        });
      const buys = rows(g.buys, "buy"),
        sells = rows(g.sells, "sell");
      assert(buyQty === sellQty, "Unclosed groups are unsupported");
      near(number(g.entry_premium_usd, "entry_premium_usd", 0), cost, "Entry cost");
      near(number(g.sale_proceeds_usd, "sale_proceeds_usd", 0), returned, "Sale proceeds");
      near(number(g.gross_pnl_usd, "gross_pnl_usd"), returned - cost, "Group gross P/L");
      bought += buyQty;
      sold += sellQty;
      entry += cost;
      proceeds += returned;
      return { id, contract, expiry, buys, sells, entry_premium_usd: cost, sale_proceeds_usd: returned, gross_pnl_usd: returned - cost };
    });
    const lots = new Map();
    let basis = 0,
      peak = 0;
    events.sort((a, b) => a.time.localeCompare(b.time) || a.sequence - b.sequence);
    for (const e of events) {
      if (!lots.has(e.id)) lots.set(e.id, []);
      const queue = lots.get(e.id);
      if (e.side === "buy") {
        queue.push({ qty: e.qty, price: e.price });
        basis += e.qty * e.price * multiplier;
      } else {
        let remain = e.qty;
        while (remain) {
          assert(queue.length, "A sale precedes its matching buy");
          const used = Math.min(remain, queue[0].qty);
          basis -= used * queue[0].price * multiplier;
          queue[0].qty -= used;
          remain -= used;
          if (!queue[0].qty) queue.shift();
        }
      }
      peak = Math.max(peak, basis);
    }
    const total = input.totals;
    assert(total && typeof total === "object", "Totals are required");
    assert(total.fees_included !== true, "Gross records must exclude fees");
    assert(total.account_return !== true, "Cost ratios are not account returns");
    assert(
      integer(total.contracts_bought, "contracts_bought") === bought && integer(total.contracts_sold, "contracts_sold") === sold,
      "Total contract counts do not match"
    );
    for (const key of ["groups"]) if (total[key] !== undefined) assert(integer(total[key], key) === groups.length, "Group count mismatch");
    for (const key of ["orders", "order_count", "qqq_orders"])
      if (total[key] !== undefined) assert(integer(total[key], key) === events.length, "Order count mismatch");
    near(number(total.entry_premium_usd, "total entry", 0), entry, "Total entry");
    near(number(total.sale_proceeds_usd, "total proceeds", 0), proceeds, "Total proceeds");
    near(number(total.realized_gross_pnl_usd, "total P/L"), proceeds - entry, "Total P/L");
    near(number(total.peak_open_acquisition_cost_usd, "peak entry cost", 0), peak, "Peak open cost");
    const peakRatio = ((proceeds - entry) / peak) * 100,
      cumulativeRatio = ((proceeds - entry) / entry) * 100;
    if (total.gross_pnl_over_peak_cost_percent !== undefined)
      near(number(total.gross_pnl_over_peak_cost_percent, "peak ratio"), peakRatio, "Peak cost ratio");
    if (total.gross_pnl_over_cumulative_entry_percent !== undefined)
      near(number(total.gross_pnl_over_cumulative_entry_percent, "cumulative ratio"), cumulativeRatio, "Cumulative cost ratio");
    const scope = input.scope
      ? { start: time(input.scope.start, "scope.start"), end: time(input.scope.end, "scope.end") }
      : { start: events[0].time, end: events.at(-1).time };
    assert(scope.start <= events[0].time && scope.end >= events.at(-1).time && scope.start <= scope.end, "Scope must include every order");
    const expiry = input.expiry === undefined ? null : date(input.expiry, "expiry");
    if (expiry)
      assert(
        groups.every((g) => g.expiry === expiry),
        "Top-level expiry disagrees with a group"
      );
    return {
      trade_date: tradeDate,
      symbol,
      expiry,
      contract_multiplier: multiplier,
      groups,
      scope,
      preview: input.preview === true,
      excluded_order_count: integer(input.excluded_order_count ?? 0, "excluded_order_count", 0),
      totals: {
        contracts_bought: bought,
        contracts_sold: sold,
        entry_premium_usd: entry,
        sale_proceeds_usd: proceeds,
        realized_gross_pnl_usd: proceeds - entry,
        peak_open_acquisition_cost_usd: peak,
        gross_pnl_over_peak_cost_percent: peakRatio,
        gross_pnl_over_cumulative_entry_percent: cumulativeRatio,
      },
    };
  }
  class TradeRecord extends HTMLElement {
    static validate(input) {
      return validate(input);
    }
    connectedCallback() {
      if (this.shadowRoot) return;
      const shadow = this.attachShadow({ mode: "open" });
      try {
        this.record = validate(JSON.parse(this.querySelector('script[type="application/json"]').textContent));
        let stored;
        try {
          stored = sessionStorage.getItem("levy-trade-record-lang");
        } catch {}
        try {
          localStorage.removeItem("levy-trade-record-lang");
        } catch {}
        const requested = new URL(location.href).searchParams.get("lang");
        const reloading = performance.getEntriesByType("navigation")[0]?.type === "reload";
        this.language =
          reloading && ["en", "zh"].includes(stored) ? stored : ["en", "zh"].includes(requested) ? requested : stored === "zh" ? "zh" : "en";
        this.view = "groups";
        if (requested)
          try {
            sessionStorage.setItem("levy-trade-record-lang", this.language);
          } catch {}
        shadow.addEventListener("click", (event) => {
          const lang = event.target.closest("[data-lang]"),
            view = event.target.closest("[data-view]");
          if (lang) {
            this.language = lang.dataset.lang;
            try {
              sessionStorage.setItem("levy-trade-record-lang", this.language);
            } catch {}
            this.render();
          }
          if (view) {
            this.view = view.dataset.view;
            this.render();
          }
        });
        this.render();
      } catch {
        shadow.innerHTML = `<style>${css}</style><div class="error" role="alert">${copy.en.error} / ${copy.zh.error}</div>`;
      }
    }
    render() {
      const d = this.record,
        t = copy[this.language],
        total = d.totals,
        orderCount = d.groups.reduce((n, g) => n + g.buys.length + g.sells.length, 0),
        resultSign = sign(total.realized_gross_pnl_usd);
      this.shadowRoot.host.setAttribute("lang", this.language === "zh" ? "zh-CN" : "en");
      const leg = (rows, title) =>
        `<div class="leg"><div class="leg-title">${title} · ET</div>${rows
          .map(
            (r) =>
              `<div class="fill" data-fill><time>${escape(r.order_time_et)}</time><span class="fill-price">${r.contracts} ${t.contracts} × $${escape(
                r.filled_at
              )}</span></div>`
          )
          .join("")}</div>`;
      const groups = d.groups
        .map(
          (g, i) =>
            `<section class="trade" data-group><header class="trade-head"><div class="contract"><span class="index">${String(i + 1).padStart(
              2,
              "0"
            )}</span><div>${escape(g.contract)}<small class="expiry">${t.expiration} ${escape(
              g.expiry.replaceAll("-", "/")
            )}</small></div></div><div class="trade-pnl ${sign(g.gross_pnl_usd)}">${cash(
              g.gross_pnl_usd,
              true
            )}</div></header><div class="legs">${leg(g.buys, t.buy)}${leg(g.sells, t.sell)}</div><div class="trade-bottom"><span>${t.cost}<b>${cash(
              g.entry_premium_usd
            )}</b></span><span>${t.returned}<b>${cash(g.sale_proceeds_usd)}</b></span></div></section>`
        )
        .join("");
      const orders = d.groups
        .flatMap((g) =>
          ["buys", "sells"].flatMap((side) =>
            g[side].map((r) => ({ ...r, contract: g.contract, expiry: g.expiry, side: side === "buys" ? "buy" : "sell" }))
          )
        )
        .sort((a, b) => a.order_time_et.localeCompare(b.order_time_et));
      const orderRows = orders
        .map(
          (r) =>
            `<div class="order-item" data-order><time>${escape(r.order_time_et)}</time><span class="order-contract">${escape(
              r.contract
            )}<small class="expiry">${escape(r.expiry.replaceAll("-", "/"))}</small></span><span class="order-side ${r.side}">${
              r.side === "buy" ? t.buy : t.sell
            }</span><span class="numeric quantity">${r.contracts} ${
              this.language === "zh" ? "张" : ""
            }</span><span class="numeric price"><span class="mobile-label">${t.price}</span>$${escape(
              r.filled_at
            )}</span><span class="numeric amount"><span class="mobile-label">${t.amount}</span>${cash(
              Number(r.filled_at) * r.contracts * d.contract_multiplier
            )}</span></div>`
        )
        .join("");
      const expiry = d.expiry ? `${t.expiration} ${escape(d.expiry.replaceAll("-", "/"))}` : "";
      this.shadowRoot.innerHTML = `<style>${css}</style><div class="shell"><div class="eyebrow"><span class="brand">${t.brand}</span>${
        d.preview || this.hasAttribute("preview") ? `<span>${t.private}</span>` : ""
      }</div><div class="top"><div><h1>${escape(d.symbol)} · ${t.title}<small>${
        d.groups.every((g) => g.expiry === d.trade_date) ? "0DTE" : t.options
      }</small></h1><p class="date">${t.date} <strong>${escape(d.trade_date.replaceAll("-", "/"))}</strong>${
        expiry ? " · " + expiry : ""
      }</p><div class="chips"><span class="chip">${t.scope} ${escape(d.scope.start)}–${escape(
        d.scope.end
      )} ET</span></div></div><div class="language" role="group" aria-label="Language / 语言" style="--lang-offset:${
        this.language === "zh" ? "100%" : "0%"
      }"><button type="button" data-lang="en" aria-pressed="${
        this.language === "en"
      }">EN</button><button type="button" data-lang="zh" aria-pressed="${this.language === "zh"}">中</button></div></div><div class="balance"><span>${
        t.buyCount
      } <b>${total.contracts_bought}</b> ${t.contracts}</span><span>${t.sellCount} <b>${total.contracts_sold}</b> ${
        t.contracts
      }</span><span class="closed">● ${t.closed}</span></div><div class="summary"><div class="metric"><div class="label">${
        t.entry
      }</div><strong>${cash(total.entry_premium_usd)}</strong></div><div class="metric"><div class="label">${t.proceeds}</div><strong>${cash(
        total.sale_proceeds_usd
      )}</strong></div><div class="metric result ${resultSign}"><div class="label">${t.pnl}</div><strong class="${resultSign}">${cash(
        total.realized_gross_pnl_usd,
        true
      )}</strong><div class="sub">${t.beforeFees}</div></div></div><div class="capital"><div class="basis"><div class="label">${
        t.peak
      }</div><div class="numbers"><strong>${cash(total.peak_open_acquisition_cost_usd)}</strong><span class="percent ${resultSign}">${percent(
        total.gross_pnl_over_peak_cost_percent
      )}</span></div><div class="formula">${cash(total.realized_gross_pnl_usd)} ÷ ${cash(
        total.peak_open_acquisition_cost_usd
      )}</div></div><div class="basis"><div class="label">${t.cumulative}</div><div class="numbers"><strong>${cash(
        total.entry_premium_usd
      )}</strong><span class="percent ${resultSign}">${percent(
        total.gross_pnl_over_cumulative_entry_percent
      )}</span></div><div class="formula">${cash(total.realized_gross_pnl_usd)} ÷ ${cash(
        total.entry_premium_usd
      )}</div></div></div><p class="capital-note">${
        t.ratioNote
      }</p><div class="toolbar"><div class="views" role="group" aria-label="Record view / 记录视图"><button type="button" data-view="groups" aria-pressed="${
        this.view === "groups"
      }">${t.groups}</button><button type="button" data-view="orders" aria-pressed="${this.view === "orders"}">${
        t.orders
      }</button></div><span class="counts">${d.groups.length} ${t.count} · ${orderCount} ${t.orderCount}</span></div><div data-group-view ${
        this.view !== "groups" ? "hidden" : ""
      }>${groups}</div><div class="order-list" data-order-view ${this.view !== "orders" ? "hidden" : ""}><div class="order-item heading"><span>${
        t.time
      }</span><span>${t.contract}</span><span></span><span class="numeric">${t.qty}</span><span class="numeric">${
        t.price
      }</span><span class="numeric">${t.amount}</span></div>${orderRows}</div><div class="total"><div class="total-label">${t.total}<small>${
        t.beforeFees
      }</small></div><strong class="${resultSign}">${cash(total.realized_gross_pnl_usd, true)}</strong></div><p class="footnote">${t.recordNote}${
        d.excluded_order_count ? `<br>${t.excluded}: ${d.excluded_order_count}.` : ""
      }</p><footer class="footer"><div><div class="wordmark">LÉVY QUANT</div><a href="https://levyquant.ai/">levyquant.ai</a></div><span>${escape(
        d.trade_date.replaceAll("-", "/")
      )} · ${escape(d.symbol)} · ET</span></footer></div>`;
    }
  }
  if (!customElements.get("trade-record")) customElements.define("trade-record", TradeRecord);
})();
