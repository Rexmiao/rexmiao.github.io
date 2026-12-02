---
title: "December 1 Options Review: Expiry Groups, Losses and Peak Capital"
title_zh: 12 月 1 日期权复盘：按到期日看盈亏与峰值资金
date: "2026-12-01"
description: A selected intraday ledger grouped by contract expiry, with gross profit and losses, a net-premium peak-cost estimate and explicit exclusions.
description_zh: 按完整到期日整理入选日内交易，保留盈利与亏损、逐笔现金流、净权利金峰值成本及明确的统计边界。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

## Trading Context and Scope

My selected intraday trades on **December 1, 2026** produced **$27,330 in gross profit**, before commissions and fees. I want to keep the gains and losses together: the QQQ group expiring that day made **$35,480**, while the group expiring the next day lost **$8,150**.

**Every selected trade was opened and closed on December 1, Eastern Time (ET).** The headings **2026-12-01** and **2026-12-02** refer to the contracts’ expiration dates. A next-day expiry does not mean a trade took place the next day or was held overnight.

This review covers only the transactions shown. Closing older positions and other positions left open are excluded from both the P/L and cost calculations. Times are **order times**; the cost reconstruction follows their recorded sequence. Contract prices are quoted per underlying share, with a **100-share multiplier**; spread prices are net premiums per package.

The record does not include a contemporaneous entry signal, stop plan or implied-volatility snapshot for every decision. I can reconcile the ledger; I cannot use the outcome to supply an entry motive that was not recorded.

### My Focus: QQQ Opening Swings With 0DTE Puts

My practical takeaway is to pay particular attention to **short intraday swings in QQQ near the open**. When a pullback setup matches the move I want to trade, I would consider a **put expiring that same day (0DTE)** to express the downward leg.

For contract selection, I would look at a **quoted premium of approximately $2–$3 per share**, or about **$200–$300 per standard 100-share contract**, before fees. This describes the option’s purchase price; I record its strike separately. The premium range is a candidate screen, with the bid–ask spread, time remaining and price action still part of the decision.

Before entering, I want the setup, the actual strike and premium, the intended exit and the loss budget written down. The opening window and the contract screen organize the idea; a single day does not establish a repeatable advantage. This is the focus I am drawing from the review, rather than a claim that every trade below followed that rule.

For terminology, [OIC distinguishes an option’s premium from its strike price](https://www.optionseducation.org/optionsoverview/options-basics), and [Cboe defines 0DTE by expiry on the trading day](https://www.cboe.com/tradable-products/0dte).

## Execution and Outcome

![December 1 selected intraday option trades, grouped by full expiration date](/assets/img/trading-reflections/2026-12-01/expiry-grouped-overview-en.png)

_All trading took place on December 1 ET. The expiry-grouped overview includes both profitable and losing positions. Gross amounts exclude commissions and fees; the displayed ratio is not an account return._

### Expiration Date: 2026-12-01

The eight QQQ groups below total **+$35,480**. I retain every partial exit and the original price precision when reconciling the result.

| Contract · full expiration | Entry · ET · contracts × price | Exit · ET · contracts × price                                           |    Gross P/L |
| -------------------------- | ------------------------------ | ----------------------------------------------------------------------- | -----------: |
| QQQ 658 Put · 2026-12-01   | 09:30:05 · 150 × $1.74         | 09:34:57 · 50 × $2.00<br>09:38:13 · 50 × $2.08<br>10:15:12 · 50 × $1.83 |  **+$3,450** |
| QQQ 663 Put · 2026-12-01   | 09:50:26 · 100 × $2.06         | 10:05:09 · 100 × $2.28                                                  |  **+$2,200** |
| QQQ 663 Call · 2026-12-01  | 10:18:34 · 100 × $1.75         | 10:33:49 · 100 × $2.64                                                  |  **+$8,900** |
| QQQ 665 Call · 2026-12-01  | 10:39:11 · 100 × $1.86         | 10:54:33 · 50 × $2.29<br>10:57:37 · 50 × $3.78                          | **+$11,750** |
| QQQ 665 Put · 2026-12-01   | 10:59:11 · 100 × $1.179        | 11:20:07 · 50 × $1.33<br>11:21:08 · 50 × $1.35                          |  **+$1,610** |
| QQQ 667 Call · 2026-12-01  | 11:27:30 · 100 × $1.91         | 11:52:45 · 100 × $2.02                                                  |  **+$1,100** |
| QQQ 667 Put · 2026-12-01   | 11:57:24 · 100 × $1.266        | 12:00:00 · 50 × $1.63<br>12:03:02 · 50 × $1.56                          |  **+$3,290** |
| QQQ 668 Call · 2026-12-01  | 12:08:29 · 200 × $1.077        | 12:30:18 · 100 × $1.16<br>12:43:40 · 100 × $1.312                       |  **+$3,180** |

The 663 Call exit was **10:33:49 ET**. Entry prices such as **$1.179, $1.266 and $1.077**, and the **$1.312** final exit, stay at three decimal places; rounding them before multiplication would change the ledger.

### Expiration Date: 2026-12-02

The NVDA 150 Put lost **$2,900**. It was bought and sold on December 1 despite its December 2 expiry.

| Contract · full expiration | Entry · ET · contracts × price | Exit · ET · contracts × price |   Gross P/L |
| -------------------------- | ------------------------------ | ----------------------------- | ----------: |
| NVDA 150 Put · 2026-12-02  | 09:43:16 · 100 × $1.28         | 10:17:42 · 100 × $0.99        | **−$2,900** |

The QQQ Put record below contains **five cash-flow events**, all on December 1, for contracts expiring **2026-12-02**. I keep this sequence together; it does not represent five independent round trips.

| Order time · ET | QQQ contract · full expiration               | Quantity and price      |    Cash flow |
| --------------- | -------------------------------------------- | ----------------------- | -----------: |
| 12:45:21        | 668/658 Put spread · net debit · 2026-12-02  | 50 packages · net $2.89 | **−$14,450** |
| 14:07:13        | Buy 669 Put · 2026-12-02                     | 100 contracts · $3.71   | **−$37,100** |
| 14:07:50        | 658/669 Put spread · net credit · 2026-12-02 | 50 packages · net $2.86 | **+$14,300** |
| 14:30:08        | Sell to close 669 Put · 2026-12-02           | 50 contracts · $3.56    | **+$17,800** |
| 15:58:24        | Sell to close 668 Put · 2026-12-02           | 50 contracts · $2.84    | **+$14,200** |

$$
G_{\mathrm{QQQ,Dec2}}=(14{,}300+17{,}800+14{,}200)-(14{,}450+37{,}100)=-5{,}250\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** Five QQQ cash-flow events: $51,550 paid and $46,300 received.</span>

<span class="intuition-effect">**Meaning：** The confirmed closed-trade ledger reconciles to a $5,250 gross loss.</span>

<span class="intuition-limit">**Boundary：** The five events form one recorded sequence. Net cash flow alone would not establish realized P/L without the confirmed position status; individual spread fill prices are not supplied.</span>

</aside>

### Reconcile Both Expiry Groups

| Full expiration date | Selected record                            |    Gross P/L |
| -------------------- | ------------------------------------------ | -----------: |
| 2026-12-01           | Eight QQQ groups                           |     +$35,480 |
| 2026-12-02           | NVDA 150 Put                               |      −$2,900 |
| 2026-12-02           | QQQ Put sequence                           |      −$5,250 |
| **Selected total**   | **All opened and closed on 2026-12-01 ET** | **+$27,330** |

$$
G_{\mathrm{shown}}=35{,}480-2{,}900-5{,}250=27{,}330\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** The two expiry groups: +$35,480 and −$8,150.</span>

<span class="intuition-effect">**Meaning：** The NVDA loss and the later QQQ loss both reduce the selected day’s result.</span>

<span class="intuition-limit">**Boundary：** This is gross P/L for the selected trades, before commissions and fees; it is not whole-account performance.</span>

</aside>

## Risk and Capital: Explain the Denominator

![Gross profit reconciliation and the selected-trade peak net-premium cost estimate](/assets/img/trading-reflections/2026-12-01/profit-and-peak-cost-en.png)

_The peak shown is estimated from order sequence and net premiums. It is not my account capital or a measure of all positions._

The illustrated peak is the interval **after 14:07:13 and before the 14:07:50 spread receipt**. At that point, the recorded cost of the **QQQ 668/658 Put spread, expiration 2026-12-02**, overlaps the purchase of **QQQ 669 Put, expiration 2026-12-02**.

$$
C_{\mathrm{peak,shown}}^{\mathrm{est}}=14{,}450+37{,}100=51{,}550\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** The $14,450 net premium of the 668/658 Put spread, plus $37,100 paid for the 669 Put.</span>

<span class="intuition-effect">**Meaning：** Both costs overlap after the 14:07:13 order and before the 14:07:50 spread receipt, giving the selected-trade peak-cost estimate.</span>

<span class="intuition-limit">**Boundary：** Spreads use net premium. This is an order-sequence estimate, not a reconstruction of every fill, whole-account capital or a broker margin requirement.</span>

</aside>

For this cost measure I use the spread’s **net premium**, not the sum of gross purchases of its individual contracts. Detailed individual spread fills are unavailable, so I do not reconstruct them or label this estimate as a verified gross-cost maximum for the whole account.

$$
R_{\mathrm{shown,gross}}=\frac{27{,}330}{51{,}550}\times100\%\approx53.02\%.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**Inputs：** The same $27,330 gross P/L and $51,550 selected peak-cost estimate.</span>

<span class="intuition-effect">**Meaning：** The ratio compares the selected day’s gross result with the selected trades’ peak net-premium cost.</span>

<span class="intuition-limit">**Boundary：** 53.02% is not an account return, a time-weighted return, or a strategy expectation. Other positions and fees are outside this calculation.</span>

</aside>

The result is approximately **53.01648885%**, displayed as **53.02%**. Here the denominator is the selected trades’ **peak concurrent cost**, not cumulative buying throughout the day. It also does not reveal the maximum intraday drawdown: that would require the positions’ valuation paths, which this ledger does not provide.

## Takeaways

- **Show both gains and losses.** The +$35,480 group and the −$8,150 group belong in the same review. The positive final sum should not hide which positions lost money.
- **Keep trading date and expiry separate.** Both expiry groups were traded on December 1. Grouping by expiry helps organize this record, but a single day cannot establish that one expiry is systematically better.
- **Write the cost convention next to the percentage.** The $51,550 estimate uses net premiums and recorded order sequence. A different cost convention would answer a different question.
- **Keep the scope fixed.** Older-position closes and other open positions, including MU, AVGO, GOOGL and NVDA 160 Call, contribute to none of the P/L or costs here. I do not assign missing opening costs to force a result.

This is a selected execution review, with no complete account equity curve, fee total, or forward sample of the same strategy. It supports reconciliation of this record; it does not establish a repeatable win rate or net strategy edge.

## What I’ll Record Next Time

For the next review, I want the record to include:

1. The entry condition and invalidation condition written before the order, together with full expiry, quantity and intended exposure.
2. Order times and actual fill times where available, plus net and individual contract prices for a spread when the export supplies them.
3. Fees, the planned loss budget and intraday valuation changes, so gross outcome, net outcome and drawdown can be assessed separately.
4. Both losing and profitable trades under a consistent inclusion rule.

Those are improvements to the next record, not claims about risk controls already used on December 1. I want this review to remain a clear ledger I can compare with later evidence.

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

## 交易背景与统计范围

**2026 年 12 月 1 日**，这份入选日内交易记录的**毛盈利为 $27,330**，未扣佣金与费用。我把盈利和亏损放在一起看：当天到期的 QQQ 组盈利 **$35,480**，次日到期的组亏损 **$8,150**。

**图示入选交易都在 12 月 1 日美东时间（ET）开仓并平仓。** 图中的 **2026-12-01** 和 **2026-12-02** 是合约到期日。合约次日到期，不表示交易发生在次日，也不表示这笔仓位持有过夜。

这篇只统计图示交易。旧仓平仓、其他留仓均不计入盈亏和成本。时间采用**订单时间**，峰值成本按记录中的订单顺序估算；合约价格按每股报价、每张乘数 **100** 计算，价差价格采用每组净权利金。

现有记录没有为每次决策同时附上入场信号、止损计划或隐含波动率快照。我可以核对这份账，但不会用最后的盈亏反推当时没有记录的入场动机。

### 我会重点观察：QQQ 开盘波段与 0DTE Put

这次复盘后，我会重点关注 **QQQ 开盘时段的短线波段**。出现与我判断一致的回落机会时，可以考虑用**当日到期（0DTE）的 Put**表达这一段向下波动。

在合约筛选上，我会关注**每股权利金约 $2–$3**的 Put；按标准每张乘数 100，约为**每张 $200–$300**，未计费用。这个区间指期权买入价格，行权价另外记录。它是候选筛选条件，还要一起看买卖价差、剩余时间和标的价格表现。

下单前，我希望把入场条件、实际行权价与权利金、退出安排和亏损预算写清楚。开盘时段和合约筛选条件可以帮助组织这个想法，一天的结果还不足以证明稳定优势。这是本次复盘提炼出的关注方向，不是说下面每笔交易都按同一规则执行。

术语说明可参见 [OIC 对权利金与行权价的区分](https://www.optionseducation.org/optionsoverview/options-basics)，以及 [Cboe 对 0DTE 的定义](https://www.cboe.com/tradable-products/0dte)。

## 执行与结果

![12月1日入选期权日内交易，按完整到期日分组](/assets/img/trading-reflections/2026-12-01/expiry-grouped-overview-zh.png)

_所有交易均发生在 12 月 1 日 ET。总览按到期日分组，同时保留盈利和亏损；毛额未扣佣金与费用，图示比例不是账户收益率。_

### 到期日：2026-12-01

以下八组 QQQ 合计**毛盈利 +$35,480**。分批卖出和成交价格原有的小数精度都保留，方便逐笔对账。

| 合约 · 完整到期日         | 买入 · ET · 张数 × 价格 | 卖出 · ET · 张数 × 价格                                                 |       毛盈亏 |
| ------------------------- | ----------------------- | ----------------------------------------------------------------------- | -----------: |
| QQQ 658 Put · 2026-12-01  | 09:30:05 · 150 × $1.74  | 09:34:57 · 50 × $2.00<br>09:38:13 · 50 × $2.08<br>10:15:12 · 50 × $1.83 |  **+$3,450** |
| QQQ 663 Put · 2026-12-01  | 09:50:26 · 100 × $2.06  | 10:05:09 · 100 × $2.28                                                  |  **+$2,200** |
| QQQ 663 Call · 2026-12-01 | 10:18:34 · 100 × $1.75  | 10:33:49 · 100 × $2.64                                                  |  **+$8,900** |
| QQQ 665 Call · 2026-12-01 | 10:39:11 · 100 × $1.86  | 10:54:33 · 50 × $2.29<br>10:57:37 · 50 × $3.78                          | **+$11,750** |
| QQQ 665 Put · 2026-12-01  | 10:59:11 · 100 × $1.179 | 11:20:07 · 50 × $1.33<br>11:21:08 · 50 × $1.35                          |  **+$1,610** |
| QQQ 667 Call · 2026-12-01 | 11:27:30 · 100 × $1.91  | 11:52:45 · 100 × $2.02                                                  |  **+$1,100** |
| QQQ 667 Put · 2026-12-01  | 11:57:24 · 100 × $1.266 | 12:00:00 · 50 × $1.63<br>12:03:02 · 50 × $1.56                          |  **+$3,290** |
| QQQ 668 Call · 2026-12-01 | 12:08:29 · 200 × $1.077 | 12:30:18 · 100 × $1.16<br>12:43:40 · 100 × $1.312                       |  **+$3,180** |

663 Call 的卖出时间为 **10:33:49 ET**。**$1.179、$1.266、$1.077** 的买入价，以及 **$1.312** 的最后一批卖出价，都保留三位小数；先四舍五入再乘张数，会改变账目。

### 到期日：2026-12-02

NVDA 150 Put **毛亏损 $2,900**。虽然合约在 12 月 2 日到期，买入和卖出都在 12 月 1 日。

| 合约 · 完整到期日         | 买入 · ET · 张数 × 价格 | 卖出 · ET · 张数 × 价格 |      毛盈亏 |
| ------------------------- | ----------------------- | ----------------------- | ----------: |
| NVDA 150 Put · 2026-12-02 | 09:43:16 · 100 × $1.28  | 10:17:42 · 100 × $0.99  | **−$2,900** |

下面是 QQQ Put 的**五条现金流事件**，交易日均为 12 月 1 日，合约到期日均为 **2026-12-02**。我把这段记录放在一起，不把它写成五笔独立往返交易。

| 订单时间 · ET | QQQ 合约 · 完整到期日                  | 数量与价格         |       现金流 |
| ------------- | -------------------------------------- | ------------------ | -----------: |
| 12:45:21      | 668/658 Put 价差 · 净支出 · 2026-12-02 | 50 组 · 净额 $2.89 | **−$14,450** |
| 14:07:13      | 买入 669 Put · 2026-12-02              | 100 张 · $3.71     | **−$37,100** |
| 14:07:50      | 658/669 Put 价差 · 净回款 · 2026-12-02 | 50 组 · 净额 $2.86 | **+$14,300** |
| 14:30:08      | 卖出平仓 669 Put · 2026-12-02          | 50 张 · $3.56      | **+$17,800** |
| 15:58:24      | 卖出平仓 668 Put · 2026-12-02          | 50 张 · $2.84      | **+$14,200** |

$$
G_{\mathrm{QQQ,Dec2}}=(14{,}300+17{,}800+14{,}200)-(14{,}450+37{,}100)=-5{,}250\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** QQQ 的五条现金流：支出 $51,550，回款 $46,300。</span>

<span class="intuition-effect">**直观理解：** 按已确认的平仓结果核对，这一组毛亏损为 $5,250。</span>

<span class="intuition-limit">**边界：** 五条事件属于同一段记录。只有净现金流还不能单独证明已实现盈亏；这里沿用已确认的平仓状态，不补造价差内部各合约的成交价。</span>

</aside>

### 把两个到期组核对到总额

| 完整到期日       | 入选记录                          |       毛盈亏 |
| ---------------- | --------------------------------- | -----------: |
| 2026-12-01       | QQQ 八组                          |     +$35,480 |
| 2026-12-02       | NVDA 150 Put                      |      −$2,900 |
| 2026-12-02       | QQQ Put 这段记录                  |      −$5,250 |
| **入选交易合计** | **均在 2026-12-01 ET 开仓、平仓** | **+$27,330** |

$$
G_{\mathrm{shown}}=35{,}480-2{,}900-5{,}250=27{,}330\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 两个到期组：+$35,480 与 −$8,150。</span>

<span class="intuition-effect">**直观理解：** NVDA 的亏损和随后 QQQ 的亏损，都要从入选交易的盈利中扣掉。</span>

<span class="intuition-limit">**边界：** 这是入选交易的毛盈亏，未扣佣金与费用，不代表全账户表现。</span>

</aside>

## 风险与资金：先解释分母

![毛盈亏核对与图示峰值净权利金成本](/assets/img/trading-reflections/2026-12-01/profit-and-peak-cost-zh.png)

_图示峰值按订单顺序和净权利金估算，不是账户本金，也没有涵盖全部持仓。_

这次图示峰值出现在**14:07:13 新买入之后、14:07:50 价差回款之前**。这段时间里，**QQQ 668/658 Put 价差（到期日 2026-12-02）**的账面买入净成本，与新买入的 **QQQ 669 Put（到期日 2026-12-02）**成本同时占用。

$$
C_{\mathrm{peak,shown}}^{\mathrm{est}}=14{,}450+37{,}100=51{,}550\ \mathrm{USD}.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 668/658 Put 价差净成本 $14,450，加上 669 Put 买入成本 $37,100。</span>

<span class="intuition-effect">**直观理解：** 在 14:07:13 新买入后、14:07:50 价差回款前，两项成本同时占用，得到图示峰值成本估计。</span>

<span class="intuition-limit">**边界：** 价差按净权利金计。这里按订单顺序估算，不是逐笔撮合时间重建，也不是账户本金或券商保证金。</span>

</aside>

这个成本口径使用价差的**净权利金**，不把内部各合约的买入毛额相加。现有材料没有逐个合约的完整价差成交明细，我不补造这些价格，也不把这个估计称为全账户买入毛成本的精确峰值。

$$
R_{\mathrm{shown,gross}}=\frac{27{,}330}{51{,}550}\times100\%\approx53.02\%.
$$

<aside class="reflection-intuition" markdown="1">

<span class="intuition-input">**输入：** 同一份记录中的毛盈亏 $27,330，与图示峰值成本估计 $51,550。</span>

<span class="intuition-effect">**直观理解：** 把入选交易的全天毛盈亏，与这些交易的峰值净权利金成本作比较。</span>

<span class="intuition-limit">**边界：** 53.02% 不是账户收益率、时间加权收益率或策略预期收益；其他仓位与费用均未纳入。</span>

</aside>

计算结果约为 **53.01648885%**，展示为 **53.02%**。分母是入选交易的**峰值同时占用成本**，不是全天累计买入金额。它也没有回答盘中最大回撤是多少；回撤还需要持仓的估值路径，当前账本没有提供这些数据。

## 复盘结论

- **盈利和亏损一起呈现。** +$35,480 的组与 −$8,150 的组应当留在同一篇复盘里。最终合计为正，也要能看到哪些仓位亏了钱。
- **交易日与到期日分开记。** 两个到期组都在 12 月 1 日交易。按到期日整理可以帮助看清这份记录，但一天的结果还不能说明哪种到期日长期更好。
- **百分比旁边写明成本口径。** $51,550 使用净权利金，并依订单顺序估算。换一种分母，比较的问题也会改变。
- **统计范围保持一致。** 旧仓平仓及 MU、AVGO、GOOGL、NVDA 160 Call 等其他留仓，不贡献本篇的盈亏或成本。我不会为缺少开仓成本的记录强行配对计算。

这是一份入选交易执行复盘，没有完整账户净值曲线、费用合计，也没有同一策略的前瞻样本。它支持这份账目的核对，还不足以建立稳定胜率或期权策略的净收益优势。

## 下次怎么记

下一次复盘，我希望把以下记录补齐：

1. 下单前的入场条件、失效条件、完整到期日、数量及预期敞口。
2. 能取得的订单时间与实际成交时间；价差若能导出明细，同时保留净价和各合约价格。
3. 费用、计划亏损预算与盘中估值变化，让毛结果、净结果和回撤可以分别核对。
4. 使用一致的纳入规则，同时留下盈利和亏损记录。

这些是下一次记录的改进方向，不是对 12 月 1 日已经执行过哪些风控措施的补充叙述。我希望这篇先成为一份清楚的账本，再与后续证据比较。

</div>
