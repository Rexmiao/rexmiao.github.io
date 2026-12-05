---
layout: page
title: "Three-Bar Fractal and EMA Pullback: A One-Year Backtest"
title_zh: 三根K线分型加 EMA 回调：一年回测
permalink: /projects/fractal-ema-backtest/
description: I tested a three-bar fractal entry with EMA20/50/100 pullbacks on a year of five-minute bars. After costs it lost money on five of six symbols. The exception, MU, more than tripled that year.
description_zh: 我用一年的 5 分钟K线测试了“三根K线分型加 EMA20/50/100 回调”的入场规则。扣除成本后，六只标的里有五只亏损；唯一的例外 MU 当年涨了两倍多。
category: Quantitative Research
importance: 6
portfolio: runtian
status: Research note
resources:
  - title: moomoo strategy code
    kind: code
    url: /assets/code/fractal-ema-backtest/moomoo_strategy.py
---

<style>
  .fe-root { --fe-1: #257de0; --fe-2: #f47230; --fe-3: #00b894; --fe-4: #f2a600; --fe-bad: #b3261e; --fe-good: #1a7f37; margin: 1.5rem 0; }
  html[data-theme="dark"] .fe-root { --fe-1: #338ced; --fe-2: #e76624; --fe-3: #00a888; --fe-4: #d28e05; --fe-bad: #eb6263; --fe-good: #0aac23; }
  .fe-meta { display: flex; justify-content: flex-end; margin-bottom: 0.5rem; }
  .fe-controls { display: flex; flex-wrap: wrap; gap: 0.75rem; margin: 0.75rem 0; }
  .fe-seg { display: inline-flex; flex-wrap: wrap; border: 1px solid var(--global-divider-color); border-radius: 1.1rem; overflow: hidden; }
  .fe-seg button { border: 0; background: var(--global-card-bg-color); color: var(--global-text-color-light); padding: 0.3rem 0.9rem; font-size: 0.85rem; font-weight: 600; cursor: pointer; }
  .fe-seg button[aria-pressed="true"] { background: var(--global-theme-color); color: var(--global-bg-color); }
  .fe-seg button span { color: inherit; }
  .fe-legend { display: flex; flex-wrap: wrap; gap: 1rem; font-size: 0.85rem; margin: 0.5rem 0; }
  .fe-legend i, .fe-tip i { display: inline-block; width: 16px; height: 3px; border-radius: 2px; vertical-align: middle; margin-right: 6px; }
  i.fe-s1 { background: var(--fe-1); } i.fe-s2 { background: var(--fe-2); } i.fe-s3 { background: var(--fe-3); } i.fe-s4 { background: var(--fe-4); }
  .fe-charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 0.9rem; }
  .fe-card { position: relative; background: var(--global-card-bg-color); border: 1px solid var(--global-divider-color); border-radius: 10px; padding: 0.7rem 0.7rem 0.3rem; }
  .fe-card h3 { margin: 0 0 0.2rem; font-size: 0.95rem; }
  .fe-card svg { display: block; width: 100%; height: auto; overflow: visible; }
  .fe-card svg text { fill: var(--global-text-color-light); font-size: 11px; }
  .fe-card svg text.fe-end { fill: var(--global-text-color); }
  .fe-grid { stroke: var(--global-divider-color); stroke-width: 1; opacity: 0.6; }
  .fe-zero, .fe-cross { stroke: var(--global-text-color-light); stroke-width: 1; }
  .fe-line { fill: none; stroke-width: 2; stroke-linejoin: round; }
  path.fe-s1 { stroke: var(--fe-1); } path.fe-s2 { stroke: var(--fe-2); } path.fe-s3 { stroke: var(--fe-3); } path.fe-s4 { stroke: var(--fe-4); }
  circle.fe-s1 { fill: var(--fe-1); } circle.fe-s2 { fill: var(--fe-2); } circle.fe-s3 { fill: var(--fe-3); } circle.fe-s4 { fill: var(--fe-4); }
  .fe-tip { position: absolute; display: none; pointer-events: none; z-index: 2; white-space: nowrap; font-size: 0.78rem; padding: 0.35rem 0.55rem; background: var(--global-card-bg-color); color: var(--global-text-color); border: 1px solid var(--global-divider-color); border-radius: 8px; }
  .fe-tip i { width: 8px; height: 8px; border-radius: 50%; }
  .fe-scroll { overflow-x: auto; margin-top: 1rem; }
  .fe-table { width: 100%; border-collapse: collapse; font-size: 0.85rem; font-variant-numeric: tabular-nums; }
  .fe-table th, .fe-table td { padding: 0.4rem 0.6rem; text-align: right; white-space: nowrap; border-bottom: 1px solid var(--global-divider-color); }
  .fe-table th:nth-child(-n + 2), .fe-table td:nth-child(-n + 2) { text-align: left; }
  .fe-table th { color: var(--global-text-color-light); font-weight: 600; }
  .fe-neg { color: var(--fe-bad); } .fe-pos { color: var(--fe-good); }
</style>

<div class="fe-meta">
  <div class="lang-switch" role="group" aria-label="Page language / 页面语言" data-title-en="{{ page.title | escape }}" data-title-zh="{{ page.title_zh | escape }}" data-description-en="{{ page.description | escape }}" data-description-zh="{{ page.description_zh | escape }}" data-lang="en" hidden>
    <button type="button" data-set-lang="en" aria-pressed="true" lang="en" aria-label="English">EN</button>
    <button type="button" data-set-lang="zh" aria-pressed="false" lang="zh-CN" aria-label="中文">中</button>
  </div>
</div>

<div data-lang-body="en" lang="en" markdown="1">

**After costs, the rule lost money on five of the six symbols I tested.** MU was the exception. Long only, it gained at all four reward multiples, in a year when MU itself rose 216%. On the other five symbols, win rates sat at or just below the break-even rate for each reward multiple.

I ran it on AAPL, MU, NVDA, QQQ, SPY, TSLA with five-minute regular-session bars from 2025-12-04 to 2026-12-04, 252 trading days per symbol. This is an offline backtest of a rule. It is not a record of trades in an account.

## Cumulative Result by Reward Multiple

Each line adds up the result of every closed trade in R, where 1R is the distance from the entry price to the fixed stop. All panels share one vertical scale. The buttons switch between long-only and long-and-short, and between results with and without costs. Costs are one basis point of commission and one basis point of slippage on each fill. The last group of buttons replaces R with the return of an account under a position-size rule, described under Position Size below.

</div>

<div data-lang-body="zh" lang="zh-CN" markdown="1" hidden>

**扣除成本后，这套规则在我测试的六只标的里有五只是亏损的。**例外是 MU：只做多时四个盈亏比全部盈利，而 MU 本身这一年涨了 216%。其余五只标的在各盈亏比下的胜率都卡在保本胜率上或略低。

测试标的是 AAPL, MU, NVDA, QQQ, SPY, TSLA，使用 2025-12-04 至 2026-12-04 的 5 分钟盘中K线，每只标的 252 个交易日。这是对一条规则的离线回测，不是账户里的真实交易记录。

## 不同盈亏比的累计结果

每条线把每笔已平仓交易的结果按 R 累加，1R 等于入场价到固定止损的距离。所有小图共用同一个纵轴刻度。按钮可以切换只做多与多空都做，以及含成本与不含成本。成本按每次成交 1 个基点佣金加 1 个基点滑点计算。最后一组按钮把 R 换成按某种仓位规则计算的账户收益，说明见下面的“仓位大小”。

</div>

<div class="fe-root" data-src="{{ '/assets/json/fractal-ema-backtest.json' | relative_url }}">
  <div class="fe-controls">
    <div class="fe-seg" data-key="side" role="group">
      <button type="button" data-value="long" aria-pressed="true"><span data-lang-body="en">Long only</span><span data-lang-body="zh" hidden>只做多</span></button>
      <button type="button" data-value="both" aria-pressed="false"><span data-lang-body="en">Long and short</span><span data-lang-body="zh" hidden>多空都做</span></button>
    </div>
    <div class="fe-seg" data-key="cost" role="group">
      <button type="button" data-value="cost" aria-pressed="true"><span data-lang-body="en">With costs</span><span data-lang-body="zh" hidden>含成本</span></button>
      <button type="button" data-value="free" aria-pressed="false"><span data-lang-body="en">No costs</span><span data-lang-body="zh" hidden>不含成本</span></button>
    </div>
    <div class="fe-seg" data-key="size" role="group">
      <button type="button" data-value="r" aria-pressed="true"><span data-lang-body="en">In R</span><span data-lang-body="zh" hidden>按 R 计</span></button>
      <button type="button" data-value="risk0.25" aria-pressed="false"><span data-lang-body="en">0.25% risk</span><span data-lang-body="zh" hidden>风险 0.25%</span></button>
      <button type="button" data-value="risk0.5" aria-pressed="false"><span data-lang-body="en">0.5% risk</span><span data-lang-body="zh" hidden>风险 0.5%</span></button>
      <button type="button" data-value="risk1" aria-pressed="false"><span data-lang-body="en">1% risk</span><span data-lang-body="zh" hidden>风险 1%</span></button>
      <button type="button" data-value="fixed" aria-pressed="false"><span data-lang-body="en">Full amount</span><span data-lang-body="zh" hidden>固定金额</span></button>
    </div>
  </div>
  <div class="fe-legend"></div>
  <div class="fe-charts"></div>
  <div class="fe-scroll"><table class="fe-table"></table></div>
</div>
<script src="{{ '/assets/js/fractal-ema-backtest.js' | relative_url }}" defer></script>

<div data-lang-body="en" lang="en" markdown="1">

## Reading the Numbers

- **Win rates match break-even.** Before costs, a reward multiple of 1.5 needs 40% winners, 2 needs 33.3%, 3 needs 25%, and 5 needs 16.7%. The measured win rates were close to those levels on five symbols. On MU they were 3.6 to 5.6 percentage points higher.
- **MU is one symbol in one strong year.** Long only and with costs, MU added up to +24.6 to +31.3 R, and buying with the full account each time returned +30.3% to +49.9%. Holding MU over the same period returned 216%. Most of the gain came early: +26.1 to +30.3 R in the first half of the period and −5.7 to +5.1 R in the second.
- **The year's price move matters for a long-only rule.** From the first bar to the last, the symbols themselves moved AAPL +22%, MU +216%, NVDA −23%, QQQ +5%, SPY +7%, TSLA −9%.
- **Costs decide the result.** Long only and without costs, 11 of 24 combinations ended above zero in R. With two basis points per fill, 6 did. Many signals put the stop close to the entry, so costs take a large share of each trade's risk.
- **Adding shorts made it worse.** With costs, 3 of the 24 long-and-short combinations ended above zero, all of them on MU.
- **Total R can mislead.** "Sum of % returns" adds each trade's return on its own position value, without compounding. A positive total in R with a negative sum of returns means a few trades with very small stops carried the R total.

## Position Size

R measures each trade against its own stop and says nothing about how much money is in the trade. The position-size buttons replay the same trades through one account per symbol, compounding from trade to trade, with no leverage.

- **0.25%, 0.5%, or 1% risk.** Each trade is sized so that a stop-out loses that share of the account. The position is limited to 100% of the account.
- **Full amount.** Every trade buys with the whole account, whatever the stop distance.

What it showed:

- **The limit sets most position sizes.** The median stop was 0.2% to 0.98% of the entry price, depending on the symbol. A 1% risk would therefore need a position of about 1.0 to 5.0 times the account. Without leverage, the 1% setting hit the limit on 47% to 100% of trades, and the 0.25% setting on 8% to 71%.
- **Position size did not change which symbols made money.** Long only and with costs, 7 of 24 combinations ended with a gain at 0.25% risk, 6 at 0.5%, 6 at 1%, and 5 with the full amount.
- **Sizing by risk held up better than the full amount on TSLA.** At a reward multiple of 5, TSLA added up to +6.5 R. The account return was +1.8% with 0.25% risk and −21.5% with the full amount, because its losing trades tended to have wider stops than its winners.
- The account view allows fractional shares and sizes each trade from its actual entry price.

## The Rule

1. **Trend.** For longs, EMA20 is above EMA50, EMA50 is above EMA100, and the close is above EMA100. Shorts mirror this.
2. **Pullback.** Price touches EMA20 after a full bar away from it. The first three-bar fractal that forms afterwards is the signal. A three-bar fractal is a bar whose low is below the lows on both sides, or whose high is above the highs on both sides.
3. **Entry.** The open of the bar after the fractal is confirmed.
4. **Stop.** EMA50 at the signal bar, or EMA100 if the pullback went through EMA50. It stays fixed.
5. **Target.** The actual entry price plus the reward multiple times the distance to the stop.

## Limits of This Test

- Stops and targets are assumed to fill at their set prices, and gaps fill at the open. Market-order exits in live trading would do worse.
- Positions can stay open overnight. Overnight gaps caused some losses larger than 1R.
- The test covers one year, one bar size, and six symbols, with forward-adjusted prices and no out-of-sample check.
- A position still open at the end of the data is left out.

## Code

- [moomoo strategy](/assets/code/fractal-ema-backtest/moomoo_strategy.py) for the moomoo desktop Algo code editor. It can size each trade by a fixed number of shares, a share of the account, or a fixed risk with a position limit, in whole shares. I checked its interface against the official manual and tested it offline against a mock. It has not been run in the moomoo client.
- [moomoo chart indicator](/assets/code/fractal-ema-backtest/moomoo_indicator.py) draws the fractals, the three EMAs, and the entry candidates.
- [Reference backtest engine](/assets/code/fractal-ema-backtest/strategy_reference.py) and [the script that produced these results](/assets/code/fractal-ema-backtest/run_backtests.py). They use only the Python standard library. Market data is not included.

[All projects]({{ '/projects/' | relative_url }})

</div>

<div data-lang-body="zh" lang="zh-CN" markdown="1" hidden>

## 怎么读这些数字

- **胜率与保本线持平。**不计成本时，盈亏比 1.5 需要 40% 的胜率，2 需要 33.3%，3 需要 25%，5 需要 16.7%。五只标的的实测胜率都在这些水平附近，MU 则高出 3.6 到 5.6 个百分点。
- **MU 只是一只标的、一个强势年份。**只做多且含成本时，MU 累计 +24.6 到 +31.3 R，每笔都用整个账户买入的收益是 +30.3% 到 +49.9%。同期一直持有 MU 的收益是 216%。盈利主要来自前半段：前半段累计 +26.1 到 +30.3 R，后半段只有 −5.7 到 +5.1 R。
- **只做多的规则受当年涨跌影响很大。**从第一根K线到最后一根，各标的自身的涨跌幅是 AAPL +22%, MU +216%, NVDA −23%, QQQ +5%, SPY +7%, TSLA −9%。
- **成本决定结果。**只做多且不计成本时，24 个组合里有 11 个累计 R 为正。每次成交扣 2 个基点后，只有 6 个为正。很多信号的止损离入场价很近，成本占每笔风险的比例很高。
- **加上做空更差。**含成本时，多空都做的 24 个组合里有 3 个累计 R 为正，全部在 MU 上。
- **累计 R 可能有误导。**“百分比收益合计”把每笔交易相对自身仓位的收益率直接相加，不复利。累计 R 为正而百分比合计为负，说明 R 的总和主要来自少数几笔止损距离很小的交易。

## 仓位大小

R 只拿每笔交易和它自己的止损比较，不涉及这笔交易放了多少钱。仓位按钮把同一批交易放进每只标的各自的一个账户里重算，逐笔复利，不加杠杆。

- **风险 0.25%、0.5% 或 1%。**每笔的仓位按“打到止损时亏掉账户的这个比例”来定，仓位上限为账户的 100%。
- **固定金额。**不管止损远近，每笔都用整个账户买入。

结果：

- **大部分仓位是由上限决定的。**各标的的止损距离中位数只有入场价的 0.2% 到 0.98%，所以每笔亏 1% 需要大约 1.0 到 5.0 倍账户资金的仓位。不加杠杆时，1% 这一档有 47% 到 100% 的交易触及上限，0.25% 这一档也有 8% 到 71%。
- **仓位规则没有改变哪些标的赚钱。**只做多且含成本时，24 个组合里账户最终盈利的，风险 0.25% 有 7 个，0.5% 有 6 个，1% 有 6 个，固定金额有 5 个。
- **在 TSLA 上，按风险定仓比固定金额好。**盈亏比为 5 时，TSLA 累计 +6.5 R。按 0.25% 风险，账户收益是 +1.8%；按固定金额是 −21.5%，因为它亏损的交易止损距离往往比盈利的交易更大。
- 账户视图允许买零碎股，并按实际成交价计算每笔仓位。

## 规则

1. **趋势。**做多要求 EMA20 高于 EMA50、EMA50 高于 EMA100，且收盘高于 EMA100。做空对称。
2. **回调。**整根K线离开 EMA20 之后再次触及。此后形成的第一个三根K线分型就是信号。三根K线分型指中间一根的低点低于左右两根的低点，或高点高于左右两根的高点。
3. **入场。**分型确认后下一根K线的开盘。
4. **止损。**信号K线上的 EMA50；回调穿过 EMA50 时改用 EMA100。此后固定不动。
5. **止盈。**实际成交价加上盈亏比乘以到止损的距离。

## 这次测试的边界

- 假设止损和止盈按设定价成交，跳空按开盘价成交。实盘用市价单出场只会更差。
- 持仓可以过夜。隔夜跳空造成了一部分超过 1R 的亏损。
- 只覆盖一年、一个周期、六只标的，使用前复权价格，没有做样本外检验。
- 数据结束时仍未平仓的持仓不计入。

## 代码

- [moomoo 策略代码](/assets/code/fractal-ema-backtest/moomoo_strategy.py)，用于 moomoo 桌面端的量化代码策略编辑器。每笔仓位可以选固定股数、账户的固定比例，或带仓位上限的固定风险，按整股下单。接口已对照官方手册核对，并用模拟接口做了离线测试，尚未在 moomoo 客户端里运行过。
- [moomoo 图表指标](/assets/code/fractal-ema-backtest/moomoo_indicator.py)，画出分型、三条 EMA 和入场候选。
- [参考回测引擎](/assets/code/fractal-ema-backtest/strategy_reference.py)和[生成本页结果的脚本](/assets/code/fractal-ema-backtest/run_backtests.py)。只用 Python 标准库，不包含行情数据。

[全部项目]({{ '/projects/' | relative_url }})

</div>
