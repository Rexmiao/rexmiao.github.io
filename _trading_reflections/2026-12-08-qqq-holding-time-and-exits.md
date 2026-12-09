---
title: December 8 QQQ Reflection | Holding Time, Overlapping Positions and Exits
title_zh: 12月8日QQQ复盘｜持仓时间、重叠仓位与退出
date: "2026-12-08"
description: I review eight closed QQQ 0DTE trade groups, the holding period of the 650 Call, overlapping positions and two capital-use ratios.
description_zh: 复盘八组已平仓QQQ 0DTE交易，回看650 Call的持仓过程、仓位重叠，以及两种资金口径。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

This review covers my **December 8, 2026 QQQ trades from 09:34:42 to 12:03:56 ET**. All the QQQ contracts expired that day. The record contains **eight fully closed trade groups and nineteen orders, with 900 contracts bought and 900 sold**. The realized result was a **gross loss of $31,330**, before commissions and fees.

I want to look at the result alongside holding time and the money committed to overlapping positions. The first two completed trades earned $4,280 gross. The following six lost $35,610 gross. The 650 Call is the first position I want to revisit: it remained open while several put positions were added, and it accounted for the largest individual loss in this record.

[![Complete December 8 QQQ trade record, with every buy and sale](/assets/img/trading-reflections/2026-12-08/qqq-trade-record-en.png)](/assets/img/trading-reflections/2026-12-08/qqq-trade-record-en.png)

_Complete QQQ record for the illustrated morning-to-noon window. Trade date and expiration are both December 8. Times follow the supplied order summary in Eastern Time; prices use actual Filled at values. Two SPY orders shown separately in the source are outside this QQQ total._

## Start with the result, then examine how it developed

The 649 Call earned $2,900 gross and the 647 Put earned $1,380 gross. Both were fully closed within a little over two minutes of their respective buys. The next trade, the 648 Put, lost $6,900 in an order-time span of 3 minutes and 8 seconds.

By that third close at 09:50:31, the completed trades had moved from a $4,280 gain to a $2,620 loss. The opening gains did not carry over as an advantage in the next decision. Every new position still needed its own entry and exit judgment.

$$
\Pi_{\mathrm{gross}}=\$98{,}940-\$130{,}270=-\$31{,}330.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Add all sale proceeds and all entry premiums in the eight closed groups. <span class="intuition-effect">Meaning:</span> I recovered $31,330 less than I paid. <span class="intuition-limit">Scope:</span> This is gross realized P/L for the illustrated QQQ trades, before fees; it is not a full-day or account result.
</aside>

I use the holding intervals as a prompt for review. A short trade can lose money quickly, as the 648 Put did. What I need to examine is the price behavior and the reason for continuing each position as time passes.

## The 650 Call: a realized loss of 80.63% of its entry premium

At **10:01:06**, I bought **100 QQQ 650 calls at $1.60**, paying **$16,000**. At **11:52:00**, I sold all 100 at **$0.31**, receiving **$3,100**. The gross loss was **$12,900**. The buy-to-sale order timestamps span **1 hour, 50 minutes and 54 seconds**.

$$
\begin{aligned}
\Pi_{650\mathrm{C}}&=(0.31-1.60)\times100\times100=-\$12{,}900,\\
R_{650\mathrm{C}}&=\frac{-12{,}900}{16{,}000}=-80.625\%\approx-80.63\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> I paid $1.60 per share and sold at $0.31, across 100 standard contracts. <span class="intuition-effect">Meaning:</span> The $1.29 difference became a $12,900 gross loss, or 80.63% of this entry premium. <span class="intuition-limit">Scope:</span> This is the loss realized at exit. The record does not measure the worst unrealized loss or the price path during the holding period.
</aside>

This is the stretch I most want to replay. I want to identify when the reason for holding was still supported, what I was waiting to see, and when I should have reassessed the position. The order list gives me the endpoints; the intervening market data would help me evaluate those decisions.

Next time a position stays open longer than expected, I want to review the entry thesis, remaining capital committed and exit conditions again. A subsequent purchase should not take attention away from a position that is already open.

## The overlap: one call position and three put strikes

While the 650 Call was still open, I bought the 643 Put at 10:41:10 and the 642 Put at 10:46:26. I sold half of the 643 Put at 10:48:32. At 11:41:44, I added the 644 Put. Immediately afterward, the remaining positions had the following acquisition costs:

- **650 Call:** 100 contracts, $16,000.
- **643 Put:** 50 contracts remaining, $6,250.
- **642 Put:** 100 contracts, $11,800.
- **644 Put:** 100 contracts, $11,000.

$$
C_{\mathrm{peak}}=16{,}000+6{,}250+11{,}800+11{,}000=\$45{,}050.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Add the acquisition cost of the contracts still open after the 11:41:44 buy. <span class="intuition-effect">Meaning:</span> The illustrated open cost reached $45,050 and remained there until the next sale at 11:51:22. <span class="intuition-limit">Scope:</span> This measures gross open acquisition cost. It does not measure account equity, net directional exposure or the effectiveness of any hedge.
</aside>

The four remaining positions were closed between **11:51:22 and 11:52:00**. I want to review them together as well as individually: why each position was still open, how much money each required, and what would make me close it. Calls and puts appearing side by side in the ledger do not answer those questions for me.

The last 645 Put also deserves attention to sizing. At $0.98 per share, buying 200 contracts committed **$19,600**. I sold them at $0.83 for a **$3,000 gross loss**. Looking at the full dollar commitment makes the size easier to assess than looking at the option quote alone.

## Two capital bases for the same result

I retain both denominators. **$45,050** was the largest acquisition cost held open at one time in these trades. **$130,270** was the sum of all entry premiums, including capital that could be used again after earlier sales.

$$
R_{\mathrm{peak\ cost}}=\frac{-31{,}330}{45{,}050}\times100\%\approx-69.54\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Divide the full illustrated gross loss by the peak open-position entry cost. <span class="intuition-effect">Meaning:</span> This compares the result with the largest amount of entry cost open simultaneously. <span class="intuition-limit">Scope:</span> It is a capital-use ratio for this record, not an account return or maximum drawdown.
</aside>

$$
R_{\mathrm{cumulative\ premium}}=\frac{-31{,}330}{130{,}270}\times100\%\approx-24.05\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Divide the same loss by the sum of all entry premiums. <span class="intuition-effect">Meaning:</span> This measures the result against the cumulative amount turned over through buys. <span class="intuition-limit">Scope:</span> Recycled capital is counted again in this denominator; the smaller percentage does not reduce the dollar loss. This is also not an account return.
</aside>

## What I want to change next time

- **Set the review and exit conditions before entry.** Include what would make me reduce the position, close it, or reassess it if it stays open longer than expected.
- **Review existing positions before adding another.** Put the new trade beside everything still open and calculate the combined commitment.
- **Translate the quote into dollars before choosing the quantity.** The 200-contract 645 Put entry is a useful reminder of how quickly a low quoted premium becomes a substantial purchase.
- **Review the path as well as the final P/L.** Use the order times to find the relevant market data and examine the decisions between entry and exit.

The main question I take from this record is how I manage an existing position while making the next decision. I want capital, time and attention to be part of the review alongside the final gain or loss.

## Full entry and exit record

All contracts below are **QQQ, expiration December 8, 2026, 0DTE**. Times are ET as shown in the order summary. The $1.987 and $0.909 actual fill prices retain their original precision. Amounts use a multiplier of 100 and exclude fees.

| Contract     | Buy order time · contracts × fill price | Sell order time · contracts × fill price                           |   Entry cost | Sale proceeds |    Gross P/L |
| ------------ | --------------------------------------- | ------------------------------------------------------------------ | -----------: | ------------: | -----------: |
| QQQ 649 Call | 09:34:42 · 100 contracts × $2.15        | 09:35:34 · 50 contracts × $2.42<br>09:36:01 · 50 contracts × $2.46 |      $21,500 |       $24,400 |      +$2,900 |
| QQQ 647 Put  | 09:38:12 · 100 contracts × $1.987       | 09:39:03 · 50 contracts × $2.15<br>09:40:13 · 50 contracts × $2.10 |      $19,870 |       $21,250 |      +$1,380 |
| QQQ 648 Put  | 09:47:23 · 100 contracts × $1.80        | 09:50:31 · 100 contracts × $1.11                                   |      $18,000 |       $11,100 |      −$6,900 |
| QQQ 650 Call | 10:01:06 · 100 contracts × $1.60        | 11:52:00 · 100 contracts × $0.31                                   |      $16,000 |        $3,100 |     −$12,900 |
| QQQ 643 Put  | 10:41:10 · 100 contracts × $1.25        | 10:48:32 · 50 contracts × $1.10<br>11:51:22 · 50 contracts × $0.62 |      $12,500 |        $8,600 |      −$3,900 |
| QQQ 642 Put  | 10:46:26 · 100 contracts × $1.18        | 11:51:52 · 100 contracts × $0.48                                   |      $11,800 |        $4,800 |      −$7,000 |
| QQQ 644 Put  | 11:41:44 · 100 contracts × $1.10        | 11:51:40 · 100 contracts × $0.909                                  |      $11,000 |        $9,090 |      −$1,910 |
| QQQ 645 Put  | 11:56:25 · 200 contracts × $0.98        | 12:03:56 · 200 contracts × $0.83                                   |      $19,600 |       $16,600 |      −$3,000 |
| **Total**    | **900 bought**                          | **900 sold**                                                       | **$130,270** |   **$98,940** | **−$31,330** |

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

这篇复盘整理的是我 **2026年12月8日，09:34:42—12:03:56 ET** 这段时间里的 QQQ 交易。合约都是当天到期的 0DTE，图示共有 **8组已全部平仓的交易、19条订单，买入900张、卖出900张**。结果是 **已实现毛亏损 $31,330，未扣佣金和费用**。

我想把结果、持仓时长和资金重叠放在同一张账本里看。前两组完成的交易合计毛盈利 $4,280，后六组合计毛亏损 $35,610。其中我最想先回看的，是650 Call：它一直持有到其他几笔 Put 陆续进场之后，也贡献了这份记录中最大的一笔亏损。

[![12月8日QQQ完整交易记录，包含每笔买入和卖出](/assets/img/trading-reflections/2026-12-08/qqq-trade-record-zh.png)](/assets/img/trading-reflections/2026-12-08/qqq-trade-record-zh.png)

_完整图示 QQQ 记录，覆盖上午至午间这一时段。交易日与到期日均为12月8日；时间沿用所提供汇总表中的美东下单时间，价格取实际 Filled at。原始记录另外两条 SPY 订单未计入本 QQQ 合计。_

## 先看结果，再看它是怎样走出来的

649 Call 毛盈利 $2,900，647 Put 毛盈利 $1,380。两笔都在买入后的两分多钟以内完成了退出。接下来648 Put从买入到卖出的下单时间相隔3分08秒，毛亏损 $6,900。

到09:50:31第三笔平仓时，已完成交易的结果从盈利 $4,280 变成亏损 $2,620。前两笔的盈利，并没有成为下一笔交易的优势。每次新开仓，仍然需要独立的入场和退出判断。

$$
\Pi_{\mathrm{gross}}=\$98{,}940-\$130{,}270=-\$31{,}330.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>把八组已平仓交易的卖出回款与买入权利金分别加总。<span class="intuition-effect">含义：</span>最后收回的钱比付出的钱少 $31,330。<span class="intuition-limit">边界：</span>这是图示 QQQ 交易的已实现毛盈亏，未扣费用，不是完整全天或账户结果。
</aside>

我把持仓时长当作复盘线索。像648 Put这样，短时间内也会发生亏损。接下来需要回看的，是价格怎样变化，以及每一段继续持有的依据。

## 650 Call：相对买入成本，最终亏损80.63%

**10:01:06，我以 $1.60 买入100张 QQQ 650 Call，投入 $16,000。11:52:00，以 $0.31 全部卖出，收回 $3,100。** 毛亏损是 **$12,900**，从买入到卖出的下单时间相隔 **1小时50分54秒**。

$$
\begin{aligned}
\Pi_{650\mathrm{C}}&=(0.31-1.60)\times100\times100=-\$12{,}900,\\
R_{650\mathrm{C}}&=\frac{-12{,}900}{16{,}000}=-80.625\%\approx-80.63\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>每股付了 $1.60，最后按 $0.31 卖出，共100张标准合约。<span class="intuition-effect">含义：</span>每股 $1.29 的差额，放到整个仓位上就是 $12,900，约为这笔买入权利金的80.63%。<span class="intuition-limit">边界：</span>这是退出时已经实现的亏损；这份记录没有测出持仓途中最大的浮亏或完整价格路径。
</aside>

这是我最想回放的一段。我想具体看清楚：什么阶段继续持有仍有依据，当时在等什么，以及什么阶段需要重新判断这笔仓位。订单表给出了起点和终点，中间的行情才有助于评估这些决定。

下次持仓时间明显拉长时，我会重新检查入场依据、仍然投入的资金和退出条件。后续新开一笔交易时，也需要把已经持有的仓位放回视野里。

## 仓位重叠：一笔Call和三个Put行权价

持有650 Call期间，我在10:41:10买入643 Put，10:46:26买入642 Put，10:48:32卖掉一半643 Put。11:41:44，又买入644 Put。此时仍在持有的合约，买入成本分别为：

- **650 Call：**100张，$16,000。
- **643 Put：**剩余50张，$6,250。
- **642 Put：**100张，$11,800。
- **644 Put：**100张，$11,000。

$$
C_{\mathrm{peak}}=16{,}000+6{,}250+11{,}800+11{,}000=\$45{,}050.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>把11:41:44买入后仍未平仓的合约，按各自买入成本加起来。<span class="intuition-effect">含义：</span>图示持仓成本达到 $45,050，维持到11:51:22下一笔卖出之前。<span class="intuition-limit">边界：</span>这里计算的是未平仓买入成本总额，不据此衡量账户权益、净方向敞口或对冲效果。
</aside>

这些剩余仓位在 **11:51:22—11:52:00** 之间陆续平掉。我想逐笔看，也放在一起看：每一笔为什么还在持有，各占用多少资金，以及分别在什么条件下退出。账本上同时出现 Call 和 Put，本身没有回答这些问题。

最后一笔645 Put也值得从仓位大小回看。报价是 $0.98，买入200张对应的投入是 **$19,600**；之后以 $0.83 卖出，毛亏损 **$3,000**。把整笔投入换算成美元，才能更直观地判断这笔仓位有多大。

## 同一个结果，保留两个资金分母

我仍然并列记录这两种口径。**$45,050** 是图示交易在同一时刻仍未平仓的最大买入成本；**$130,270** 是所有买入权利金的累计金额，其中包含之前卖出后可以再次使用的资金。

$$
R_{\mathrm{peak\ cost}}=\frac{-31{,}330}{45{,}050}\times100\%\approx-69.54\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>图示毛亏损除以峰值持仓买入成本。<span class="intuition-effect">含义：</span>把最终结果和同一时刻最大的持仓买入成本放在一起比较。<span class="intuition-limit">边界：</span>这是这份记录的资金使用口径，不是账户收益率，也不是最大回撤。
</aside>

$$
R_{\mathrm{cumulative\ premium}}=\frac{-31{,}330}{130{,}270}\times100\%\approx-24.05\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>同一笔亏损除以累计买入权利金。<span class="intuition-effect">含义：</span>看这段交易累计周转的买入金额，对应了怎样的结果。<span class="intuition-limit">边界：</span>重复周转的资金会再次进入分母；比例较小，不会减少实际美元亏损，这项也不是账户收益率。
</aside>

## 下次我想怎么做

- **入场前写清楚复核和退出条件。** 包括什么情况下减仓、全部退出，以及持有时间超出预期时如何重新判断。
- **新开仓之前，先看已经持有的仓位。** 把新的一笔和所有未平仓交易放在一起，计算合并投入。
- **先把报价换成美元，再决定张数。** 645 Put买入200张的例子，提醒我低报价也可以对应一笔不小的资金投入。
- **复盘时把过程和最终盈亏一起看。** 用订单时间定位对应行情，检查从入场到退出之间的决定。

这份记录留给我的主要问题，是怎样在做下一笔决定的同时，管理好已经持有的仓位。我希望把资金、时间和注意力，都放进对一笔交易的评价里。

## 完整买入与卖出记录

以下合约均为 **QQQ，到期日2026年12月8日，0DTE**。时间沿用汇总表中的 ET 下单时间，实际成交价 $1.987 和 $0.909 保留原有精度；每张乘数100，金额未扣费用。

| 合约         | 买入时间 · 张数 × 成交价   | 卖出时间 · 张数 × 成交价                             |     买入成本 |    卖出回款 |       毛盈亏 |
| ------------ | -------------------------- | ---------------------------------------------------- | -----------: | ----------: | -----------: |
| QQQ 649 Call | 09:34:42 · 100 张 × $2.15  | 09:35:34 · 50 张 × $2.42<br>09:36:01 · 50 张 × $2.46 |      $21,500 |     $24,400 |      +$2,900 |
| QQQ 647 Put  | 09:38:12 · 100 张 × $1.987 | 09:39:03 · 50 张 × $2.15<br>09:40:13 · 50 张 × $2.10 |      $19,870 |     $21,250 |      +$1,380 |
| QQQ 648 Put  | 09:47:23 · 100 张 × $1.80  | 09:50:31 · 100 张 × $1.11                            |      $18,000 |     $11,100 |      −$6,900 |
| QQQ 650 Call | 10:01:06 · 100 张 × $1.60  | 11:52:00 · 100 张 × $0.31                            |      $16,000 |      $3,100 |     −$12,900 |
| QQQ 643 Put  | 10:41:10 · 100 张 × $1.25  | 10:48:32 · 50 张 × $1.10<br>11:51:22 · 50 张 × $0.62 |      $12,500 |      $8,600 |      −$3,900 |
| QQQ 642 Put  | 10:46:26 · 100 张 × $1.18  | 11:51:52 · 100 张 × $0.48                            |      $11,800 |      $4,800 |      −$7,000 |
| QQQ 644 Put  | 11:41:44 · 100 张 × $1.10  | 11:51:40 · 100 张 × $0.909                           |      $11,000 |      $9,090 |      −$1,910 |
| QQQ 645 Put  | 11:56:25 · 200 张 × $0.98  | 12:03:56 · 200 张 × $0.83                            |      $19,600 |     $16,600 |      −$3,000 |
| **合计**     | **买入900张**              | **卖出900张**                                        | **$130,270** | **$98,940** | **−$31,330** |

</div>
