---
title: "December 2 Options Review: Risk, Profit and Room for the Next Trade"
title_zh: 12月2日期权复盘：收益背后的风险与机会成本
date: "2026-12-02"
description: The full QQQ ledger comes first, followed by the two 667 Call comparison, a disclosed volatility-path Sharpe estimate, capital use and room for later opportunities.
description_zh: 先看完整QQQ账目，再比较两轮667 Call的收益与风险、用回忆低点估算Sharpe，并反思仓位、心理负担和后续机会。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

![December 2 complete trade overview, including peak-cost and cumulative-premium return ratios](/assets/img/trading-reflections/2026-12-02/trade-overview-two-bases-en.png)

**Trade date and expiration: December 2, 2026 · QQQ 0DTE · ET.** Times are Fidelity Order Time; P/L is before fees.

## What Am I Comparing, and Why?

The selected day ended with **+$41,140 in gross profit**. I want to know what that result cost me in capital, loss exposure, time and psychological strain, and which parts of the execution I would repeat.

The clearest comparison is between my two rounds of **667 Calls**. The first returned **+$36,840** over an 11m 18s order-time span. The second returned **+$6,850** over 2h 14m 59s, after an entry-relative unrealized loss I remember as close to **80%, around 11:00**. I kept holding until it recovered, and the wait felt very uncomfortable.

I am comparing **profit against the capital and holding-period risk it required**. I also want to preserve room for the next opportunity: when a position is deeply underwater, both funds and attention can remain tied to waiting for a rebound.

| Comparison                                | 667 Call · Round 1                | 667 Call · Round 2           |
| ----------------------------------------- | --------------------------------- | ---------------------------- |
| Contracts                                 | 200                               | 200                          |
| Entry premium                             | $29,060                           | $24,400                      |
| Gross realized P/L                        | +$36,840                          | +$6,850                      |
| Gross P/L ÷ entry premium                 | 126.77%                           | 28.07%                       |
| First buy order → final sell order        | 09:41:28 → 09:52:46               | 10:21:13 → 12:36:12          |
| Order-time span                           | 11m 18s                           | 2h 14m 59s                   |
| Worst entry-relative unrealized loss      | Unknown from the available record | nearly 80% · my recollection |
| Modeled one-minute Sharpe · scenario only | approximately 0.9                 | approximately 0.08           |

The time spans run from first buy order to final sale, with partial exits along the way. The first round’s largest intratrade loss is unknown.

$$
\begin{aligned}R_1^{\mathrm{gross}}&=\frac{36{,}840}{29{,}060}\approx126.77\%,\\R_2^{\mathrm{gross}}&=\frac{6{,}850}{24{,}400}\approx28.07\%.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Each round’s gross profit and entry premium.</span>

<span class="intuition-effect">**Meaning：** Round 1 returned 126.77% of entry premium; Round 2 returned 28.07%.</span>

<span class="intuition-limit">**Basis：** Trade-level gross ratios, before fees.</span>

</aside>

## Execution: What I Want to Keep and What I Want to Change

### The Opening 664 Put → 667 Call Sequence

The **664 Put made+$3,900**, including the first partial sale’s loss. The **first 667 Call made+$36,840**. Together they had realized **+$40,740** by 09:52:46. Looking back, this was the part of the day I was most satisfied with, and I should have paused there before deciding whether to continue.

### The 670 Call: The Additional Buy Deserved a Fresh Decision

I bought at **10:02:30** and sold 50 contracts at **10:06:37** for **+$650** gross on that portion. At **10:09:18**, while the rest was still open, I bought another 50. I now regard that additional buy as impulsive. As the position moved against me, I kept holding; the group eventually lost **$8,700**.

The small partial profit should not have been enough to justify another buy. I needed to reconsider the remaining risk and the exit decision.

### The Second 667 Call: Holding On Took Both Capital and Energy

I entered at **10:21:13** and finished closing at **12:36:12**. The group ultimately made **+$6,850**, but I remember being down close to 80% of entry cost around 11:00. I was holding on and waiting for it to come back. It eventually did, but I remained exposed to substantial risk throughout that wait, and I felt very uncomfortable.

**The rebound resolved this trade; it does not make waiting through that loss a process I want to repeat.** The financial exposure and the psychological burden both belong in the review.

I also still held the 670 Calls when I bought the second 667 Calls. Both were same-day QQQ calls. That overlap increased the directional exposure I needed to manage together.

### The Afternoon 667 Put: Smaller Follow-Through and a Cleaner Exit

At **13:00:14**, I bought 100 of the 667 Puts at$0.72, then sold 50 at **13:32:11** for$0.85 and 50 at **13:33:03** for$1.04: **+$2,250 gross**. I remember redeploying part of the earlier gains, choosing an entry I liked and using less size. That is a form of follow-through I want to preserve. Earlier gains were still my capital and deserved the same care.

The three later groups together added only **+$400** beyond the opening+$40,740. This is the realized ledger comparison, rather than a reconstruction of the whole account’s equity path.

## How I Compare Sharpe When I Remember the Deep Loss but Not Every Price

I use the prices and times I have, add the recalled low as an explicit scenario point, and estimate how the trade equity fluctuated between them. The question is: **how much average return did each round produce relative to that path’s variability?** [Sharpe’s definition](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm).

The construction is:

1. Use each round’s actual buy and sale records as anchors.
2. Put the second round’s near 80% loss around 11:00. The central illustration rounds this to 80% at 11:00;10:50/11:10 and 75% are comparison scenarios.
3. Interpolate option prices between anchors for both rounds, and value cash plus the remaining options at one-minute intervals.
4. Include the recorded partial exits and calculate the return mean and sample standard deviation.

$$
W_{j,k}=C_{j,k}+100q_{j,k}\widetilde P_{j,k},\qquad r_{j,k}=\frac{W_{j,k}}{W_{j,k-1}}-1.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** C is initial cash plus sale receipts minus purchases; q is remaining contracts; P̃ is the constructed price.</span>

<span class="intuition-effect">**Meaning：** Cash and remaining options are valued together, so partial exits count.</span>

<span class="intuition-limit">**Basis：** Each round uses its own fixed initial premium budget.</span>

</aside>

$$
\widehat{\mathrm{SR}}_{j,1\mathrm{min}}=\frac{\overline{r_j-r_f}}{s(r_j-r_f)},\qquad r_f=0\ \text{in this scenario}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Equal one-minute returns on the constructed trade equity.</span>

<span class="intuition-effect">**Meaning：** Average excess return is divided by return standard deviation.</span>

<span class="intuition-limit">**Basis：** One-minute, unannualized; the illustration sets the risk-free return to zero.</span>

</aside>

| Constructed one-minute path      |   Round 1 |    Round 2 |
| -------------------------------- | --------: | ---------: |
| Mean minute return               |     7.35% |      0.23% |
| Minute-return standard deviation |     8.35% |      2.99% |
| Unannualized scenario Sharpe     | about 0.9 | about 0.08 |

$$
\begin{aligned}\widehat{\mathrm{SR}}_1^{\mathrm{scenario}}&=\frac{0.073533}{0.083478}\approx0.88,\\\widehat{\mathrm{SR}}_2^{\mathrm{scenario}}&=\frac{0.002286}{0.029884}\approx0.077.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Round 1 minute mean/SD 7.3533%/8.3478%; Round 2 0.2286%/2.9884%.</span>

<span class="intuition-effect">**Meaning：** The smooth-path estimates are about 0.9 and 0.08.</span>

<span class="intuition-limit">**Basis：** Both values come from the stated interpolation model.</span>

</aside>

![One-minute volatility and Sharpe path scenarios for the two 667 Call rounds](/assets/img/trading-reflections/2026-12-02/667-call-volatility-estimate-en.png)

These are **constructed scenarios**, not historical quote playback. Twelve versus 135 constructed minute returns reflect different holding windows; interpolation does not add independent market observations. A smoother assumed first-round path can overstate its actual Sharpe. Moving the second-round low across the six loss/time scenarios gives about **0.074–0.087**; that is assumption sensitivity, not a confidence interval.

In the model, the second round’s minute standard deviation is lower, while its **average return per unit of that variability is much smaller**. The near 80% loss describes a different, equally important aspect of risk:

$$
\begin{aligned}A_{\mathrm{entry}}&=\max_t\left(0,\frac{C_0-V_t}{C_0}\right),\\\mathrm{MDD}(W)&=\max_t\left(1-\frac{W_t}{\max_{u\le t}W_u}\right).\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Entry cost C₀, option value V, and trade equity W.</span>

<span class="intuition-effect">**Meaning：** Entry-relative loss measures loss below cost; drawdown measures the fall from a previous equity peak.</span>

<span class="intuition-limit">**Basis：** The first line applies before partial exits with fixed quantity; the second includes cash.</span>

</aside>

$$
\frac{1}{1-80\%}-1=400\%.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** An illustrative value falling from 100 to 20.</span>

<span class="intuition-effect">**Meaning：** Recovering an 80% loss requires a 400% rise from the trough.</span>

<span class="intuition-limit">**Basis：** A rounded arithmetic example, rather than a rebound forecast.</span>

</aside>

## Two Capital Bases for the Day’s Gross Return

$$
G=3{,}900+36{,}840-8{,}700+6{,}850+2{,}250=41{,}140\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** The five closed QQQ groups in the ledger.</span>

<span class="intuition-effect">**Meaning：** Their gross result totals+$41,140.</span>

<span class="intuition-limit">**Basis：** Selected closed trades, before commissions and fees.</span>

</aside>

The **$115,960 cumulative entry premium** counts every buy, including reused capital; sale proceeds total $157,100. The **$43,350 peak open-position entry cost** asks how much original purchase cost remained in the selected open positions at the same time.

$$
C_{\mathrm{peak,shown}}=\max_t\sum_{\ell}q_{\ell}^{\mathrm{open}}(t)m_{\ell}P_{\ell}^{\mathrm{entry}}=18{,}950+24{,}400=43{,}350\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Remaining 670 Call entry cost $18,950 plus second-round 667 Call cost $24,400.</span>

<span class="intuition-effect">**Meaning：** The costs overlap after 10:21:13 and before 12:26:50, giving a$43,350 peak.</span>

<span class="intuition-limit">**Basis：** Remaining-lot original entry cost, estimated in order-time sequence.</span>

</aside>

$$
\begin{aligned}R_{\mathrm{peak,gross}}&=\frac{41{,}140}{43{,}350}\times100\%\approx94.90\%,\\R_{\mathrm{cumulative,gross}}&=\frac{41{,}140}{115{,}960}\times100\%\approx35.48\%.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** The same$41,140 gross profit divided by$43,350 peak cost and$115,960 cumulative premium.</span>

<span class="intuition-effect">**Meaning：** The ratios are 94.90% and 35.48%; the denominators answer different questions.</span>

<span class="intuition-limit">**Basis：** Selected-trade gross ratios, rather than account returns.</span>

</aside>

![Peak open-position cost versus cumulative premium, with both gross return ratios](/assets/img/trading-reflections/2026-12-02/capital-two-bases-en.png)

Peak open-position cost is not the cash deficit after offsetting sale receipts. That other cash-gap calculation is$31,500 here, assuming immediate reuse of receipts. The 94.90% above consistently uses the$43,350 open-position-cost definition.

## Next Time: Leave Room for the Better Entry

**A position that becomes deeply underwater early can consume more than money.** While I am focused on getting out of it, it becomes harder to act on a later entry I consider better. Reducing impulsive exposure can preserve capital, attention and the ability to participate when the next opportunity appears.

My changes are:

1. **Pause after a good opening sequence.** A profitable start does not oblige me to place another trade; the next entry needs its own reason.
2. **Size so I can still make decisions.** Count overlapping QQQ calls together, and leave usable capital for later opportunities.
3. **Make the loss and exit decision before I am trapped in waiting.** Decide what would invalidate the entry and how much loss I am prepared to carry.
4. **Re-entry gets a fresh review.** Reassess location, remaining time and available capital rather than carry the earlier trade’s momentum into another order.
5. **Review the experience as well as the result.** Record capital used, intratrade loss, duration and psychological burden alongside P/L; use available quote paths to refine the volatility comparison.

For me, better position management means keeping the ability to choose. **Avoiding an impulsive, oversized commitment can leave more room for a better entry and for the upside that follows it.**

## Appendix: The Matched Trade Ledger

| QQQ contract · exp. 2026-12-02 | Buy · ET | Sell · ET | Contracts | Entry price | Exit price | Gross P/L |
| ------------------------------ | -------- | --------- | --------: | ----------: | ---------: | --------: |
| QQQ 664 Put                    | 09:30:02 | 09:32:19  |        50 |       $2.10 |      $1.64 |   −$2,300 |
| QQQ 664 Put                    | 09:30:02 | 09:36:31  |        50 |       $2.10 |      $2.63 |   +$2,650 |
| QQQ 664 Put                    | 09:30:02 | 09:40:04  |        50 |       $2.10 |      $2.81 |   +$3,550 |
| QQQ 667 Call · Round 1         | 09:41:28 | 09:50:13  |       100 |      $1.453 |      $3.29 |  +$18,370 |
| QQQ 667 Call · Round 1         | 09:44:28 | 09:51:45  |        50 |      $1.453 |      $3.09 |   +$8,185 |
| QQQ 667 Call · Round 1         | 09:44:28 | 09:52:46  |        50 |      $1.453 |      $3.51 |  +$10,285 |
| QQQ 670 Call                   | 10:02:30 | 10:06:37  |        50 |       $0.97 |      $1.10 |     +$650 |
| QQQ 670 Call                   | 10:02:30 | 12:35:26  |       100 |       $0.97 |      $0.53 |   −$4,400 |
| QQQ 670 Call                   | 10:02:30 | 12:36:56  |        50 |       $0.97 |      $0.43 |   −$2,700 |
| QQQ 670 Call                   | 10:09:18 | 12:36:56  |        50 |       $0.88 |      $0.43 |   −$2,250 |
| QQQ 667 Call · Round 2         | 10:21:13 | 12:26:50  |       100 |       $1.22 |      $1.31 |     +$900 |
| QQQ 667 Call · Round 2         | 10:21:13 | 12:35:12  |        50 |       $1.22 |      $1.83 |   +$3,050 |
| QQQ 667 Call · Round 2         | 10:21:13 | 12:36:12  |        50 |       $1.22 |      $1.80 |   +$2,900 |
| QQQ 667 Put                    | 13:00:14 | 13:32:11  |        50 |       $0.72 |      $0.85 |     +$650 |
| QQQ 667 Put                    | 13:00:14 | 13:33:03  |        50 |       $0.72 |      $1.04 |   +$1,600 |

The two 670 Call rows at 12:36:56 allocate one 100-contract sale into two 50-contract FIFO cost lots. All five groups shown are closed. Prices are per underlying share, with a 100 multiplier per contract; the first 667 Call entry price retains three decimals.

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

![12月2日完整逐笔交易总览，含峰值与累计两种资金口径收益率](/assets/img/trading-reflections/2026-12-02/trade-overview-two-bases-zh.png)

**交易日与到期日：2026年12月2日 · QQQ 0DTE · 美东时间ET。** 时间为Fidelity下单时间，盈亏未扣费用。

## 这次到底在比较什么，为什么要比较？

这一天图示交易最终实现 **毛盈利$41,140**。我更想知道，为了这笔收益，我使用了多少资金，承担了多大的持仓风险、时间成本和心理压力，以及哪些执行值得再做一次。

最直接的对比，是两轮 **667 Call**。第一轮在11分18秒的订单时间跨度内实现 **毛盈利$36,840**；第二轮持仓跨度2小时14分59秒，最终 **毛盈利$6,850**，但我记得在 **11:00前后，相对买入成本一度浮亏接近80%**。我一直扛着等它回来，整个过程也很难受。

我要比较的是：**这笔收益，是用多少资金、承受多少过程风险换来的。** 我也想为下一次机会留出空间——当仓位陷入深亏，资金和注意力都容易被“等它反弹”牵住。

| 对比项                   | 667 Call · 第 1 轮  | 667 Call · 第 2 轮  |
| ------------------------ | ------------------- | ------------------- |
| 买入数量                 | 200 张              | 200 张              |
| 买入权利金               | $29,060             | $24,400             |
| 已实现毛盈亏             | +$36,840            | +$6,850             |
| 毛盈亏 ÷ 买入权利金      | 126.77%             | 28.07%              |
| 首次买单 → 最后卖单      | 09:41:28 → 09:52:46 | 10:21:13 → 12:36:12 |
| 订单时间跨度             | 11 分 18 秒         | 2 小时 14 分 59 秒  |
| 相对成本的最大盘中浮亏   | 现有记录无法核定    | 接近 80% · 我的回忆 |
| 一分钟 Sharpe · 情景估算 | 约 0.9              | 约 0.08             |

时间跨度从首次买单算到最后一笔卖单，中间包含分批退出；第一轮盘中的最大浮亏目前未知。

$$
\begin{aligned}R_1^{\mathrm{gross}}&=\frac{36{,}840}{29{,}060}\approx126.77\%,\\R_2^{\mathrm{gross}}&=\frac{6{,}850}{24{,}400}\approx28.07\%.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 各轮毛盈利与买入权利金。</span>

<span class="intuition-effect">**直观理解：** 第一轮对应126.77%，第二轮对应28.07%。</span>

<span class="intuition-limit">**口径：** 以单轮买入权利金为分母，未扣费用。</span>

</aside>

## 执行与结果：哪些值得保留，哪些需要改

### 开盘664 Put到667 Call：值得保留的两段执行

**664 Put整组毛盈利$3,900**，其中第一批卖出的亏损也如实计入；随后，**第一轮667 Call毛盈利$36,840**。到09:52:46，两组合计已实现 **+$40,740**。回头看，这是当天我最满意的一段，当时应该先停下来，再决定是否继续。

### 670 Call：再次买入，需要重新作决定

我在 **10:02:30** 买入，**10:06:37** 先卖出50张，这一部分毛盈利 **$650**。但在 **10:09:18**，原先仓位还没清掉，我又买入50张。现在看，这次追加并不理智。之后仓位开始亏损，我继续持有，整组最终 **毛亏损$8,700**。

前面一点部分兑现的盈利，不足以支持下一次买入。我需要重新看剩余风险，以及什么时候退出。

### 第二轮667 Call：资金和人都被牵住了

第二轮 **10:21:13** 买入，直到 **12:36:12** 才全部平仓，最终 **毛盈利$6,850**。但我记得，11:00前后相对成本一度浮亏接近80%。我一直在熬，等它涨回来，最后也确实熬到了反弹。等待期间，我一直处在很高的风险暴露里，整个人也很难受。

**这次反弹让我结束了这笔交易，但这种硬扛的过程，并不是我希望重复的执行方式。** 账面上的风险，以及实际承受的心理压力，都应该计入这次复盘。

而且，买入第二轮667 Call时，我还没有平掉670 Call。两组都是QQQ、同一天到期的看涨期权，需要把共同的方向暴露放在一起管理。

### 下午667 Put：更少仓位，找到位置后及时离场

**13:00:14**，我以$0.72买入100张667 Put；在 **13:32:11** 以$0.85卖出50张，**13:33:03** 以$1.04卖出剩余50张，**毛盈利$2,250**。按我的回忆，这笔用了前面一部分盈利，选择一个认可的位置，以更少仓位参与，再分批离场。这种有选择的后续参与值得保留，前面的盈利也仍然是需要认真对待的资金。

后面三组合计，只在开盘的$40,740之外 **净增$400**。这是实际已实现账目的对比，不是全账户权益曲线。

## 记得深亏，但记不清每个报价，Sharpe怎么比较？

我的做法是：用能确定的买卖价格和时间作锚点，把记得的深亏位置作为明确的情景点，再估算持仓权益中间经历了怎样的波动。要回答的问题是：**每轮的平均收益，相对于这段路径的波动，究竟有多大？** [Sharpe的定义](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm)。

具体分四步：

1. 以两轮实际买入、分批卖出的价格与订单时间作锚点。
2. 将第二轮低点放在回忆中的11:00前后；中心情景按11:00、80%取整演示，再用10:50／11:10及75%浮亏作对照。
3. 两轮都在锚点之间插值重建期权价格，把现金和剩余期权放在一起，每分钟估值一次。
4. 将分批卖出的数量变化计入，计算分钟收益的均值和样本标准差。

$$
W_{j,k}=C_{j,k}+100q_{j,k}\widetilde P_{j,k},\qquad r_{j,k}=\frac{W_{j,k}}{W_{j,k-1}}-1.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** C 为初始现金加卖出回款、减买入支出；q 为剩余张数；P̃ 为重建价格。</span>

<span class="intuition-effect">**直观理解：** 现金和剩余期权一起估值，分批卖出的变化也计入。</span>

<span class="intuition-limit">**口径：** 每轮使用自身完整买入权利金作为固定初始预算。</span>

</aside>

$$
\widehat{\mathrm{SR}}_{j,1\mathrm{min}}=\frac{\overline{r_j-r_f}}{s(r_j-r_f)},\qquad r_f=0\ \text{in this scenario}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 重建交易权益的一分钟等间隔收益。</span>

<span class="intuition-effect">**直观理解：** 平均超额收益除以收益标准差，得到波动调整后的比值。</span>

<span class="intuition-limit">**口径：** 一分钟口径、不年化，示例无风险收益取零。</span>

</aside>

| 重建的一分钟路径 | 第一轮 | 第二轮 |
| ---------------- | -----: | -----: |
| 平均分钟收益     |  7.35% |  0.23% |
| 分钟收益标准差   |  8.35% |  2.99% |
| 未年化情景Sharpe |  约0.9 | 约0.08 |

$$
\begin{aligned}\widehat{\mathrm{SR}}_1^{\mathrm{scenario}}&=\frac{0.073533}{0.083478}\approx0.88,\\\widehat{\mathrm{SR}}_2^{\mathrm{scenario}}&=\frac{0.002286}{0.029884}\approx0.077.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 第一轮分钟均值／标准差为7.3533%／8.3478%；第二轮为0.2286%／2.9884%。</span>

<span class="intuition-effect">**直观理解：** 平滑情景估算分别约0.9和0.08。</span>

<span class="intuition-limit">**口径：** 两项来自同一套明确的路径重建假设。</span>

</aside>

![两轮667 Call的一分钟波动与Sharpe情景估算](/assets/img/trading-reflections/2026-12-02/667-call-volatility-estimate-zh.png)

这里是 **重建情景**，不是历史行情回放。两轮分别有12和135个构造的一分钟收益点，反映持仓窗口不同；插值没有增加独立行情信息。第一轮若被重建得过于平滑，估算Sharpe可能被抬高。第二轮在六个低点／时间对照情景中约为 **0.074—0.087**，这是对假设变化的观察，不是统计置信区间。

模型中，第二轮的分钟标准差较低，但它的 **平均收益相对于这份波动小得多**。而接近80%的成本浮亏，是同样需要重视的另一种风险描述：

$$
\begin{aligned}A_{\mathrm{entry}}&=\max_t\left(0,\frac{C_0-V_t}{C_0}\right),\\\mathrm{MDD}(W)&=\max_t\left(1-\frac{W_t}{\max_{u\le t}W_u}\right).\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 买入成本C₀、期权市值V，以及含现金的交易权益W。</span>

<span class="intuition-effect">**直观理解：** 成本浮亏看跌破成本多少；最大回撤看从之前的权益高点跌下来多少。</span>

<span class="intuition-limit">**口径：** 第一式适用于减仓前固定数量的持仓，第二式使用含现金的权益。</span>

</aside>

$$
\frac{1}{1-80\%}-1=400\%.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 取整数演示：价值从100跌到20。</span>

<span class="intuition-effect">**直观理解：** 亏掉80%后，要从谷底上涨400%才能回到起点。</span>

<span class="intuition-limit">**口径：** 这是算术示例，反弹幅度不是预测。</span>

</aside>

## 两种资金口径，分别看收益率

$$
G=3{,}900+36{,}840-8{,}700+6{,}850+2{,}250=41{,}140\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 总览中五组已平仓QQQ交易。</span>

<span class="intuition-effect">**直观理解：** 逐组加总，毛盈利为$41,140。</span>

<span class="intuition-limit">**口径：** 仅图示五组已平仓成交，未扣佣金与费用。</span>

</aside>

**累计买入权利金$115,960**，把每次买入都计入，包含资金重复周转；累计卖出收入为$157,100。**峰值持仓买入成本$43,350**，则看图示仓位同时未平仓时，其原始买入成本最高是多少。

$$
C_{\mathrm{peak,shown}}=\max_t\sum_{\ell}q_{\ell}^{\mathrm{open}}(t)m_{\ell}P_{\ell}^{\mathrm{entry}}=18{,}950+24{,}400=43{,}350\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 剩余670 Call成本$18,950，加第二轮667 Call成本$24,400。</span>

<span class="intuition-effect">**直观理解：** 10:21:13买入后至12:26:50卖出前，两组重叠，峰值为$43,350。</span>

<span class="intuition-limit">**口径：** 按剩余未平仓份额的原始买入成本和订单顺序估算。</span>

</aside>

$$
\begin{aligned}R_{\mathrm{peak,gross}}&=\frac{41{,}140}{43{,}350}\times100\%\approx94.90\%,\\R_{\mathrm{cumulative,gross}}&=\frac{41{,}140}{115{,}960}\times100\%\approx35.48\%.\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 同一份毛盈利$41,140，除以峰值成本$43,350或累计权利金$115,960。</span>

<span class="intuition-effect">**直观理解：** 得到94.90%和35.48%；两个分母回答不同的问题。</span>

<span class="intuition-limit">**口径：** 两项都是图示毛收益比，不是账户收益率。</span>

</aside>

![峰值持仓成本与累计买入权利金，两项毛收益率](/assets/img/trading-reflections/2026-12-02/capital-two-bases-zh.png)

峰值持仓成本，与卖出回款冲抵买入支出后的资金缺口不同。后一个算法在本账目下为$31,500，假设回款可即时复用。上面的94.90%始终采用$43,350的持仓成本口径。

## 下次怎么做：为更好的进场机会留出仓位

**第二轮较早陷入深亏后，被占用的不只有资金，还有注意力和作决定的余地。** 当我一直想着怎么从原有仓位里脱身，后面即使看到更好的进场位置，也很难从容参与。控制冲动、给仓位留出余量，也是在为后续机会保留参与能力。

我想做的调整是：

1. **开盘有一轮好的执行后，先停下来。** 开局顺利，不意味着必须再下一单；新的入场需要新的理由。
2. **仓位要让我仍然有选择。** 把重叠的QQQ看涨仓位合在一起考虑，留出后续可以使用的资金。
3. **在被“等它回来”牵住之前，作好亏损和退出决定。** 提前想清什么情况说明入场判断失效，以及自己准备承受多少损失。
4. **再次买入，重新判断。** 看新的位置、剩余时间和可用资金，避免把上一笔的情绪直接带进下一笔。
5. **复盘同时看结果和经历。** 将资金使用、盘中浮亏、持仓时间和心理负担与盈亏放在一起；有更完整报价时，再细化波动比较。

对我来说，更好的仓位管理，是让自己保有选择权。**少一次冲动和过量占用，就可能为后面更好的进场位置、以及那笔交易的上行空间，留出余地。**

## 附：逐笔配对账目

| QQQ 合约 · 到期 2026-12-02 | 买入 · ET | 卖出 · ET | 张数 | 买入价 | 卖出价 |   毛盈亏 |
| -------------------------- | --------- | --------- | ---: | -----: | -----: | -------: |
| QQQ 664 Put                | 09:30:02  | 09:32:19  |   50 |  $2.10 |  $1.64 |  −$2,300 |
| QQQ 664 Put                | 09:30:02  | 09:36:31  |   50 |  $2.10 |  $2.63 |  +$2,650 |
| QQQ 664 Put                | 09:30:02  | 09:40:04  |   50 |  $2.10 |  $2.81 |  +$3,550 |
| QQQ 667 Call · 第 1 轮     | 09:41:28  | 09:50:13  |  100 | $1.453 |  $3.29 | +$18,370 |
| QQQ 667 Call · 第 1 轮     | 09:44:28  | 09:51:45  |   50 | $1.453 |  $3.09 |  +$8,185 |
| QQQ 667 Call · 第 1 轮     | 09:44:28  | 09:52:46  |   50 | $1.453 |  $3.51 | +$10,285 |
| QQQ 670 Call               | 10:02:30  | 10:06:37  |   50 |  $0.97 |  $1.10 |    +$650 |
| QQQ 670 Call               | 10:02:30  | 12:35:26  |  100 |  $0.97 |  $0.53 |  −$4,400 |
| QQQ 670 Call               | 10:02:30  | 12:36:56  |   50 |  $0.97 |  $0.43 |  −$2,700 |
| QQQ 670 Call               | 10:09:18  | 12:36:56  |   50 |  $0.88 |  $0.43 |  −$2,250 |
| QQQ 667 Call · 第 2 轮     | 10:21:13  | 12:26:50  |  100 |  $1.22 |  $1.31 |    +$900 |
| QQQ 667 Call · 第 2 轮     | 10:21:13  | 12:35:12  |   50 |  $1.22 |  $1.83 |  +$3,050 |
| QQQ 667 Call · 第 2 轮     | 10:21:13  | 12:36:12  |   50 |  $1.22 |  $1.80 |  +$2,900 |
| QQQ 667 Put                | 13:00:14  | 13:32:11  |   50 |  $0.72 |  $0.85 |    +$650 |
| QQQ 667 Put                | 13:00:14  | 13:33:03  |   50 |  $0.72 |  $1.04 |  +$1,600 |

670 Call的两行12:36:56，来自同一笔100张卖单，按FIFO分配到两个各50张的成本批次。图示五组均已平仓。价格按每股报价、每张乘数100计算；第一轮667 Call买入价保留三位小数。

</div>
