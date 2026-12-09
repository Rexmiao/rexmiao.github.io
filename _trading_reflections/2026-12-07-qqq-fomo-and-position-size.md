---
title: December 7 QQQ 0DTE Review | FOMO, Position Size and a $7,750 Loss
title_zh: 12 月 7 日 QQQ 0DTE 复盘｜FOMO、仓位与 $7,750 的亏损
date: "2026-12-07"
description: I review ten closed QQQ 0DTE trade groups, the $9,400 loss on a second 641 Put entry, and two ways to measure capital use.
description_zh: 复盘十组已平仓 QQQ 0DTE 交易，重点审视第二轮 641 Put 的 $9,400 亏损，并保留两种资金口径。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

On Monday, **December 7, 2026**, I traded QQQ options that expired that same day. The ten groups in this review were fully closed: **1,200 contracts bought, 1,200 sold, and a gross loss of $7,750 before fees**.

The trade I most want to revisit is the second round of the **QQQ 641 Put**. Beside it, I wrote that the market buy involved FOMO, that I got the direction wrong, and that I became trapped in the position. This reflection puts that comment beside the amount I committed and the sequence of decisions around it.

[![December 7 QQQ result and two capital bases](/assets/img/trading-reflections/2026-12-07/summary-en.png)](/assets/img/trading-reflections/2026-12-07/summary-en.png)

_All contracts shown expired December 7. Times below follow the supplied order summary in Eastern Time. Amounts use the standard 100-share multiplier and exclude fees. The review covers these trades, rather than the whole account._

## The ledger: profitable early trades did not protect the rest of the day

The first five completed groups earned **$10,700 gross**. The remaining five lost **$18,450 gross**, leaving the day at **−$7,750**. Six of the ten groups made money; four lost money. Counting wins would miss the size of the losses.

[![First five QQQ trade groups and all entry and exit orders](/assets/img/trading-reflections/2026-12-07/ledger-morning-en.png)](/assets/img/trading-reflections/2026-12-07/ledger-morning-en.png)

[![Later five QQQ trade groups, including the highlighted 641 Put](/assets/img/trading-reflections/2026-12-07/ledger-later-en.png)](/assets/img/trading-reflections/2026-12-07/ledger-later-en.png)

$$
\Pi_{\mathrm{gross}}=\$198{,}170-\$205{,}920=-\$7{,}750.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Add the sale proceeds and entry premiums of all ten closed groups. <span class="intuition-effect">Meaning:</span> I received $7,750 less than I paid. <span class="intuition-limit">Scope:</span> This is realized gross P/L on the illustrated trades, before commissions and fees.
</aside>

The $10,700 describes the first five completed groups. It is not the intraday high of realized P/L: a subsequent partial sale in the fourth 647 Call round briefly increased realized P/L to $11,250. I keep that distinction because a completed-group subtotal and a chronological P/L path answer different questions.

## The second 641 Put: FOMO at the largest entry cost of the day

At **11:02:27**, I bought **200 QQQ 641 puts at $1.41**, committing **$28,200**. I sold 100 at $0.98 at 12:25:45 and the remaining 100 at $0.90 at 12:26:29. The weighted average exit was **$0.94**, and the gross loss was **$9,400**, or **33.33% of this group's entry premium**. The first buy to final sale spans **1 hour, 24 minutes and 2 seconds** in the supplied times.

$$
\begin{aligned}
\bar p_{\mathrm{sell}}&=\frac{100(0.98)+100(0.90)}{200}=0.94,\\
\Pi_{641\mathrm{P},2}&=(0.94-1.41)\times200\times100=-\$9{,}400,\\
R_{641\mathrm{P},2}&=\frac{-9{,}400}{28{,}200}\approx-33.33\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> I paid $1.41 per share and recovered an average of $0.94. <span class="intuition-effect">Meaning:</span> A $0.47 loss per share became $9,400 across 200 standard contracts. <span class="intuition-limit">Scope:</span> The 33.33% is the realized loss relative to this entry cost; it does not measure the worst unrealized loss while I held it.
</aside>

What matters to me is the combination: **FOMO, a direction that proved wrong, and $28,200 committed to the trade**. A quote of $1.41 looks small; the order I actually placed was not small in relation to the other entries in this record.

The market-order comment is my assessment of the entry. To isolate execution quality, I would need the bid, ask, available size and fills at that time. These records do not separate slippage from the subsequent change in the option price. Next time, I want to review the quoted spread and size as well as whether I should enter at all.

The first 641 Put round had already closed at 10:53:22, for a $1,330 gross loss. The 11:02:27 purchase was a **new round**, with a larger quantity and a different entry price. I need to judge that decision on its own rather than treating it as a continuation of the previous position.

## The fourth 647 Call round: assess what remains open before adding

At 10:40:28, I bought 100 calls at $2.01. I sold 50 at $2.12 at 10:41:42, realizing $550 gross on that portion. The remaining 50 were still open when I bought another 50 at $1.56 at 10:54:22. I sold the final 100 at $1.03 at 11:01:44. The group lost **$7,000 gross** overall.

The first partial profit did not resolve the exposure in the rest of the position. Before adding, I want to ask whether I would choose the same combined position from flat, given the information in front of me. I also need to decide what would make me reduce or close it. A cheaper option price alone does not answer either question.

## Two capital bases: the amount open at once and the amount turned over

I retain two denominators because they describe different uses of capital.

- **Peak open-position entry cost: $28,200.** After the 11:02:27 buy, the full second 641 Put position was open. Using the order sequence and the acquisition cost of contracts still held, this was the largest illustrated open cost. Earlier positions had closed by 11:01:44.
- **Cumulative entry premium: $205,920.** This adds every buy in the ten groups, including repeated use of the same capital after sales.

$$
R_{\mathrm{peak\ cost}}=\frac{-7{,}750}{28{,}200}\times100\%\approx-27.48\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Divide the full illustrated gross loss by the largest acquisition cost held open at one time. <span class="intuition-effect">Meaning:</span> This compares the day's result with its peak open cost. <span class="intuition-limit">Scope:</span> The denominator is neither account capital nor the day's maximum mark-to-market exposure, and the ratio is not an account return.
</aside>

$$
R_{\mathrm{cumulative\ premium}}=\frac{-7{,}750}{205{,}920}\times100\%\approx-3.76\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Input:</span> Divide the same loss by all entry premiums added together. <span class="intuition-effect">Meaning:</span> This describes the result relative to the amount turned over through entries. <span class="intuition-limit">Scope:</span> Recycled capital appears more than once in the denominator; the smaller percentage does not make the dollar loss or the concentrated position less important.
</aside>

## What I want to change next time

- **Pause when the reason becomes “I cannot miss this.”** Before submitting, state the entry reason and what would invalidate it.
- **Calculate the dollar commitment before choosing the quantity.** I want to see the full premium at risk beside the contract count and the positions already open.
- **Reassess a new round as a new decision.** An earlier gain or loss does not establish an edge in the next entry.
- **Review the remaining position after a partial sale.** Taking some profit does not decide what to do with the rest or justify adding.
- **Review time and attention as well as P/L.** The second 641 Put tied up $28,200 until the first sale more than an hour later. I want to consider the cost of staying committed when reviewing an entry and its exit conditions.

The record I want to keep is straightforward: I had several profitable trades, then a few much larger losses outweighed them. The most useful correction is to make the size and exit decision while I can still assess the next trade calmly.

## Full entry and exit record

Every contract below is **QQQ, expiration December 7, 2026, 0DTE**. Times are ET as shown in the supplied summary. Quantities and prices reproduce that summary; the three-decimal $0.967 price is preserved.

### 01 · QQQ 650 Call · +$1,250

**Buy** 09:33:19 · 150 contracts @ $1.50

**Sell** 09:42:01 · 50 contracts @ $1.58；09:45:27 · 50 contracts @ $1.62；10:06:54 · 50 contracts @ $1.55

**Entry cost** $22,500 · **Sale proceeds** $23,750

### 02 · QQQ 647 Call · Round 1 · +$1,400

**Buy** 10:13:35 · 100 contracts @ $2.47

**Sell** 10:22:44 · 50 contracts @ $2.65；10:24:10 · 50 contracts @ $2.57

**Entry cost** $24,700 · **Sale proceeds** $26,100

### 03 · QQQ 647 Put · +$3,350

**Buy** 10:26:26 · 100 contracts @ $2.29

**Sell** 10:28:09 · 50 contracts @ $2.53；10:28:30 · 50 contracts @ $2.72

**Entry cost** $22,900 · **Sale proceeds** $26,250

### 04 · QQQ 647 Call · Round 2 · +$2,150

**Buy** 10:31:45 · 100 contracts @ $2.20

**Sell** 10:33:36 · 50 contracts @ $2.37；10:33:51 · 50 contracts @ $2.46

**Entry cost** $22,000 · **Sale proceeds** $24,150

### 05 · QQQ 647 Call · Round 3 · +$2,550

**Buy** 10:36:39 · 100 contracts @ $2.20

**Sell** 10:37:18 · 50 contracts @ $2.51；10:38:53 · 50 contracts @ $2.40

**Entry cost** $22,000 · **Sale proceeds** $24,550

### 06 · QQQ 647 Call · Round 4 · −$7,000

**Buy** 10:40:28 · 100 contracts @ $2.01；10:54:22 · 50 contracts @ $1.56

**Sell** 10:41:42 · 50 contracts @ $2.12；11:01:44 · 100 contracts @ $1.03

**Entry cost** $27,900 · **Sale proceeds** $20,900

### 07 · QQQ 641 Put · Round 1 · −$1,330

**Buy** 10:52:39 · 100 contracts @ $1.10

**Sell** 10:53:22 · 100 contracts @ $0.967

**Entry cost** $11,000 · **Sale proceeds** $9,670

### 08 · QQQ 641 Put · Round 2 · −$9,400

**Buy** 11:02:27 · 200 contracts @ $1.41

**Sell** 12:25:45 · 100 contracts @ $0.98；12:26:29 · 100 contracts @ $0.90

**Entry cost** $28,200 · **Sale proceeds** $18,800

### 09 · QQQ 644 Call · −$2,300

**Buy** 12:32:28 · 100 contracts @ $1.10

**Sell** 12:37:56 · 100 contracts @ $0.87

**Entry cost** $11,000 · **Sale proceeds** $8,700

### 10 · QQQ 642 Put · +$1,580

**Buy** 12:44:02 · 10 contracts @ $1.48；12:45:51 · 90 contracts @ $1.36

**Sell** 12:50:25 · 100 contracts @ $1.53

**Entry cost** $13,720 · **Sale proceeds** $15,300

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

**2026 年 12 月 7 日，周一**，我交易的是 QQQ 当天到期的期权。这份复盘里的十组交易已经全部平仓：**累计买入 1,200 张、卖出 1,200 张，已实现毛亏损 $7,750，未扣手续费。**

我最想回头看的，是第二轮 **QQQ 641 Put**。我在这笔旁边写了：这轮 market buy 有些问题，FOMO 了，结果方向看错被套。这篇把这句反思和实际投入的资金、前后的交易顺序放在一起看。

[![12月7日QQQ交易结果与两种资金口径](/assets/img/trading-reflections/2026-12-07/summary-zh.png)](/assets/img/trading-reflections/2026-12-07/summary-zh.png)

_图示合约均于 12 月 7 日到期。下文时间沿用所提供汇总表中的美东时间，每张乘数为 100，盈亏均未扣费用。这里统计的是图示交易，不是整个账户。_

## 先看账本：前面的盈利没有保护后面的交易

前五组已经完成的交易合计赚了 **$10,700**。后五组合计亏了 **$18,450**，最后全天变成 **−$7,750**。十组里有六组盈利、四组亏损，只数做对了几笔，看不出亏损集中在哪里。

[![前五组QQQ交易的全部买卖时间与金额](/assets/img/trading-reflections/2026-12-07/ledger-morning-zh.png)](/assets/img/trading-reflections/2026-12-07/ledger-morning-zh.png)

[![后五组QQQ交易及重点641Put第二轮](/assets/img/trading-reflections/2026-12-07/ledger-later-zh.png)](/assets/img/trading-reflections/2026-12-07/ledger-later-zh.png)

$$
\Pi_{\mathrm{gross}}=\$198{,}170-\$205{,}920=-\$7{,}750.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>把十组已平仓交易的卖出回款和买入权利金分别加总。<span class="intuition-effect">含义：</span>收回的钱比付出的钱少 $7,750。<span class="intuition-limit">边界：</span>这是图示交易的已实现毛盈亏，尚未扣除佣金及费用。
</aside>

$10,700 是前五组完成交易的小计，不是盘中已实现盈亏的最高值。之后第四轮 647 Call 有一笔部分卖出，额外实现 $550 盈利，当时累计已实现盈亏短暂到了 $11,250。完成交易的小计和按时间排列的盈亏路径，要分开记录。

## 第二轮 641 Put：FOMO 碰上了当天最大的一笔投入

**11:02:27，我以 $1.41 买入 200 张 QQQ 641 Put，投入 $28,200。** 12:25:45 以 $0.98 卖出 100 张，12:26:29 再以 $0.90 卖出剩余 100 张。平均卖价是 **$0.94**，毛亏损 **$9,400**，占这笔买入权利金的 **33.33%**。按表中的时间，从首笔买入到最后卖出，跨了 **1 小时 24 分 02 秒**。

$$
\begin{aligned}
\bar p_{\mathrm{sell}}&=\frac{100(0.98)+100(0.90)}{200}=0.94,\\
\Pi_{641\mathrm{P},2}&=(0.94-1.41)\times200\times100=-\$9{,}400,\\
R_{641\mathrm{P},2}&=\frac{-9{,}400}{28{,}200}\approx-33.33\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>每股付了 $1.41，最后平均收回 $0.94。<span class="intuition-effect">含义：</span>每股差 $0.47，放到 200 张标准合约上，就是 $9,400 的亏损。<span class="intuition-limit">边界：</span>33.33% 是相对这笔买入成本的最终亏损，不代表持仓途中最严重的浮亏。
</aside>

对我来说，需要放在一起反思的是：**FOMO、方向判断出错，以及这次投入的 $28,200。** 看报价时，$1.41 很小；真正下出去的仓位，放在当天其他交易里并不小。

“市价买入有问题”是我对这次入场的评价。要单独判断成交质量，还需要当时的买卖报价、深度和实际成交记录。这张表无法把滑点和之后期权价格的变化拆开。下次提交前，我要同时看价差、可成交数量，以及自己到底该不该进场。

第一轮 641 Put 已在 10:53:22 平仓，毛亏损 $1,330。11:02:27 的买入是**新的一轮交易**，数量更多、入场价格也不同。我需要单独审视这个决定，不能把它当成上一笔还在继续。

## 第四轮 647 Call：卖掉一部分之后，剩下的仓位仍要重新判断

10:40:28，我以 $2.01 买入 100 张；10:41:42 以 $2.12 卖出其中 50 张，这一部分毛盈利 $550。剩余 50 张仍在持有时，我又于 10:54:22 以 $1.56 买入 50 张。最后 100 张在 11:01:44 以 $1.03 卖出，整组毛亏损 **$7,000**。

前半笔有盈利，并没有解决剩余仓位的风险。下次加仓前，我想先问自己：如果现在没有持仓，我还会不会选择买入同样规模的合并仓位？同时，我要明确什么情况下减掉或者全部退出。期权价格更便宜了，本身回答不了这些问题。

## 两种资金口径：同时占用多少，累计周转多少

我保留两个分母，因为它们讲的是两件事。

- **图示峰值持仓买入成本：$28,200。** 11:02:27 买入后，第二轮 641 Put 的 200 张全部在持。按表中订单顺序、以仍持有合约的买入成本计算，这是当天图示持仓成本的峰值。此前仓位已于 11:01:44 平掉。
- **累计买入权利金：$205,920。** 把十组里的每次买入都加起来，其中包含平仓后再次使用同一笔资金。

$$
R_{\mathrm{peak\ cost}}=\frac{-7{,}750}{28{,}200}\times100\%\approx-27.48\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>全天图示毛亏损，除以同一时刻仍在持有的最大买入成本。<span class="intuition-effect">含义：</span>把当天结果和峰值持仓成本放在一起比较。<span class="intuition-limit">边界：</span>分母不是账户本金，也不是盘中最大的市值风险敞口；这项比率不是账户收益率。
</aside>

$$
R_{\mathrm{cumulative\ premium}}=\frac{-7{,}750}{205{,}920}\times100\%\approx-3.76\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">代入：</span>同一笔亏损，除以所有买入权利金的总和。<span class="intuition-effect">含义：</span>看这一天累计周转的买入金额对应了怎样的结果。<span class="intuition-limit">边界：</span>重复周转的资金会被多次计入分母；百分比变小，不代表美元亏损或集中持仓的风险变小。
</aside>

## 下次我想怎么改

- **当理由变成“怕错过”时，先停一下。** 提交前把入场依据和什么情况下判断失效说清楚。
- **先算投入的美元，再决定张数。** 把整笔权利金、合约数量和当前其他仓位摆在一起看。
- **新一轮交易单独判断。** 前一笔赚了或者亏了，都不能证明下一笔有优势。
- **部分止盈后，重新看剩余仓位。** 卖掉一部分，并没有替我决定剩下的怎么办，更没有自动成为加仓理由。
- **复盘时也算上时间和注意力。** 第二轮 641 Put 从投入 $28,200 到第一次卖出，隔了一个多小时。审视入场和退出条件时，我也要考虑持续占着这个仓位的代价。

这次我想留下的记录很直接：有几笔赚到了钱，后来几笔更大的亏损把它们覆盖了。真正需要改的，是在还能冷静判断下一笔交易的时候，就把仓位和退出决定做好。

## 完整买卖记录

下列合约标的均为 **QQQ，到期日均为 2026 年 12 月 7 日，属于 0DTE**。时间为所提供汇总表中的 ET；数量和价格沿用该表，$0.967 保留三位小数。

### 01 · QQQ 650 Call · +$1,250

**买入** 09:33:19 · 150 张 @ $1.50

**卖出** 09:42:01 · 50 张 @ $1.58；09:45:27 · 50 张 @ $1.62；10:06:54 · 50 张 @ $1.55

**买入成本** $22,500 · **卖出回款** $23,750

### 02 · QQQ 647 Call · 第1轮 · +$1,400

**买入** 10:13:35 · 100 张 @ $2.47

**卖出** 10:22:44 · 50 张 @ $2.65；10:24:10 · 50 张 @ $2.57

**买入成本** $24,700 · **卖出回款** $26,100

### 03 · QQQ 647 Put · +$3,350

**买入** 10:26:26 · 100 张 @ $2.29

**卖出** 10:28:09 · 50 张 @ $2.53；10:28:30 · 50 张 @ $2.72

**买入成本** $22,900 · **卖出回款** $26,250

### 04 · QQQ 647 Call · 第2轮 · +$2,150

**买入** 10:31:45 · 100 张 @ $2.20

**卖出** 10:33:36 · 50 张 @ $2.37；10:33:51 · 50 张 @ $2.46

**买入成本** $22,000 · **卖出回款** $24,150

### 05 · QQQ 647 Call · 第3轮 · +$2,550

**买入** 10:36:39 · 100 张 @ $2.20

**卖出** 10:37:18 · 50 张 @ $2.51；10:38:53 · 50 张 @ $2.40

**买入成本** $22,000 · **卖出回款** $24,550

### 06 · QQQ 647 Call · 第4轮 · −$7,000

**买入** 10:40:28 · 100 张 @ $2.01；10:54:22 · 50 张 @ $1.56

**卖出** 10:41:42 · 50 张 @ $2.12；11:01:44 · 100 张 @ $1.03

**买入成本** $27,900 · **卖出回款** $20,900

### 07 · QQQ 641 Put · 第1轮 · −$1,330

**买入** 10:52:39 · 100 张 @ $1.10

**卖出** 10:53:22 · 100 张 @ $0.967

**买入成本** $11,000 · **卖出回款** $9,670

### 08 · QQQ 641 Put · 第2轮 · −$9,400

**买入** 11:02:27 · 200 张 @ $1.41

**卖出** 12:25:45 · 100 张 @ $0.98；12:26:29 · 100 张 @ $0.90

**买入成本** $28,200 · **卖出回款** $18,800

### 09 · QQQ 644 Call · −$2,300

**买入** 12:32:28 · 100 张 @ $1.10

**卖出** 12:37:56 · 100 张 @ $0.87

**买入成本** $11,000 · **卖出回款** $8,700

### 10 · QQQ 642 Put · +$1,580

**买入** 12:44:02 · 10 张 @ $1.48；12:45:51 · 90 张 @ $1.36

**卖出** 12:50:25 · 100 张 @ $1.53

**买入成本** $13,720 · **卖出回款** $15,300

</div>
