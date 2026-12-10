---
title: December 9 Trade Review | P/L Structure and Position Management Across Five Trades
title_zh: 12月9日交易复盘｜五组交易中的盈亏结构与仓位管理
date: "2026-12-09"
description: I review five QQQ, SPXW and AVGO trade groups, focusing on the size of gains and losses, overlapping QQQ puts and the use of capital.
description_zh: 复盘五组QQQ、SPXW与AVGO交易，回看盈亏金额、两组QQQ Put的重叠仓位，以及资金与退出安排。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

## Trading context and scope

This reflection focuses on **five trade groups in my December 9, 2026 record**: two QQQ Put positions, one QQQ combination, one SPXW Put position, and AVGO shares. Using the displayed net quotes for the combination provisionally, these five groups produced a **gross loss of $2,531.60, before commissions and fees**. This is the result for the trades listed here.

What I most want to understand is the structure of the gains and losses: **the three profitable groups gained $2,068.40 in total, while the two QQQ Put positions lost $4,600**. More groups were profitable, yet the final result was still a loss. In reviewing these trades, I need to consider the dollar amounts, positions, and exit process together.

[![Complete record of the five December 9 trade groups, including buy and sell times, quantities, actual execution prices, and gross profit or loss](/assets/img/trading-reflections/2026-12-09/five-trades-record-en.png)](/assets/img/trading-reflections/2026-12-09/five-trades-record-en.png)

_The figure contains the five groups covered in this reflection. Times are ET order times; the SPXW sale at “approximately 15:15” is recorded provisionally from my recollection, the AVGO entry time is left blank, and the combination is calculated provisionally from net quotes._

## Risk and position size: reviewing the two QQQ Put positions together

At **09:33:26**, I bought 50 QQQ 645 Put contracts at an actual execution price of $2.32, for a purchase cost of $11,600. At **09:38:59**, I bought another 30 QQQ 648 Put contracts at $2.52, for a purchase cost of $7,560. Both contracts expired on December 9.

After the second entry, I held both QQQ Put positions at the same time, with a combined original purchase cost of $19,160. They had different strikes, but both were puts on the same underlying. I will review these positions together.

$$
C_{\mathrm{QQQ\ puts}}=50\times100\times2.32+30\times100\times2.52=\$19{,}160.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs:</span> For each QQQ Put position, multiply the number of contracts by the 100 multiplier and the actual purchase price, then add the two amounts. <span class="intuition-effect">Intuition:</span> Once I added the second position, these two groups alone represented $19,160 in purchase cost; an individual contract's quote does not show the full amount involved. <span class="intuition-limit">Scope:</span> This is the original purchase cost of the two QQQ Put positions while both were held. Total account capital, peak capital committed across all positions, and net directional exposure require separate calculations.
</aside>

I sold all of the 645 Put contracts at **12:01:09**, retaining the execution price's full precision of **$1.534**, for a gross loss of $3,930. I sold the 648 Put contracts in two batches: 20 contracts at $2.34 at **12:01:54**, then 10 at $2.21 at **12:04:29**, for a combined gross loss of $670.

$$
\begin{aligned}
R_{645\mathrm{P}}&=\frac{-3{,}930}{11{,}600}\times100\%\approx-33.88\%,\\
R_{648\mathrm{P}}&=\frac{-670}{7{,}560}\times100\%\approx-8.86\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Comparison:</span> Divide each position's realized gross loss by its purchase cost. <span class="intuition-effect">Intuition:</span> By the time I closed the 645 Put position, it had lost about one-third of its purchase premium, making it the main source of losses in this table. <span class="intuition-limit">Scope:</span> These percentages measure the closing loss relative to purchase cost. Maximum intraday drawdown and account return each require their own corresponding data.
</aside>

Measured between order times, the interval from buying to selling the 645 Put was **2 hours, 27 minutes, and 43 seconds**; the interval from buying the 648 Put to its final sale was **2 hours, 25 minutes, and 30 seconds**. These times give me start and end points for replaying the trades. My next step is to review whether the original reasoning still held during that interval and when it needed reassessment, rather than using the final loss alone to explain the entire process.

## Execution and results: putting all five groups in one ledger

After exiting the two QQQ Put positions, I traded 10 QQQ combinations at **12:06:07** for a net debit of $5.45 per combination, then 10 at **12:22:43** for a net credit of $5.80 per combination. Based provisionally on the displayed net quotes, the gross profit was $350.

I bought 10 SPXW 7200 Put contracts at $4.50 at **15:11:19** and sold them at $5.00, for a gross profit of $500; I recorded the sale time from my recollection as **approximately 15:15**. For AVGO, I use the purchase cost of 80 shares at $314.67 and the sale of all 80 at $329.90 at **17:50:37**, giving a gross profit of $1,218.40; the entry time is left blank.

All options below expired on **2026/12/09**; AVGO was a stock position. The table retains all 11 execution records: individual buys and sales use actual fill prices, while the combination retains the displayed net debit and net credit.

| Instrument                          | Buy order time · quantity × price      | Sell order time · quantity × price                                 |     Entry cost |  Sale proceeds |              Gross P/L |
| ----------------------------------- | -------------------------------------- | ------------------------------------------------------------------ | -------------: | -------------: | ---------------------: |
| QQQ 645 Put · 2026/12/09            | 09:33:26 · 50 contracts × $2.32        | 12:01:09 · 50 contracts × $1.534                                   |     $11,600.00 |      $7,670.00 |             −$3,930.00 |
| QQQ 648 Put · 2026/12/09            | 09:38:59 · 30 contracts × $2.52        | 12:01:54 · 20 contracts × $2.34<br>12:04:29 · 10 contracts × $2.21 |      $7,560.00 |      $6,890.00 |               −$670.00 |
| QQQ 652 Call / 649 Put · 2026/12/09 | 12:06:07 · 10 groups × net debit $5.45 | 12:22:43 · 10 groups × net credit $5.80                            |      $5,450.00 |      $5,800.00 | +$350.00 (provisional) |
| SPXW 7200 Put · 2026/12/09          | 15:11:19 · 10 contracts × $4.50        | ~15:15 · 10 contracts × $5.00                                      |      $4,500.00 |      $5,000.00 |               +$500.00 |
| AVGO · shares                       | — · 80 shares × $314.67                | 17:50:37 · 80 shares × $329.90                                     |     $25,173.60 |     $26,392.00 |             +$1,218.40 |
| **Listed total**                    | —                                      | —                                                                  | **$54,283.60** | **$51,752.00** |         **−$2,531.60** |

$$
\begin{aligned}
C_{\mathrm{cum}}&=\$54{,}283.60,\\
P_{\mathrm{sales}}&=\$51{,}752.00,\\
\Pi_{\mathrm{listed}}&=51{,}752.00-54{,}283.60=-\$2{,}531.60.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Totals:</span> Add up the purchase costs and sale proceeds for the five groups, using the combination's net debit and net credit. <span class="intuition-effect">Intuition:</span> The amount recovered in this table was $2,531.60 less than the cumulative amount spent, before deducting commissions and fees. <span class="intuition-limit">Scope:</span> This is the provisional gross result for the five listed groups. Cumulative purchase cost counts reused capital more than once; account capital and capital committed to simultaneous positions need to be checked separately.
</aside>

## Takeaways: the number of profitable groups cannot replace the gain and loss breakdown

Among these five groups, the QQQ combination, SPXW Put, and AVGO all made money, but their combined gain of $2,068.40 was still insufficient to cover the $4,600 loss on the two QQQ Put positions. The loss on the 645 Put alone exceeded the combined gains of the other three profitable groups.

For me, this gap deserves repeated attention: **one larger loss can require several later gains to recover.** I need to understand how much capital each trade may commit and how to respond if losses grow before focusing on how many trades made money.

I also need to consider each instrument in its own context. QQQ and SPXW options and AVGO shares have different quotes, quantity units, and holding processes. Putting them in one table makes it easier to reconcile the dollar amounts; evaluating trade quality still requires reviewing the conditions and execution of each trade.

## What I will do next time

1. **Manage positions on the same underlying together.** Before adding another strike, review my remaining QQQ positions, original purchase costs, and tolerable loss together.
2. **Write down reassessment and exit conditions before entry.** Include what changes would invalidate my original judgment and what to check if I hold longer than expected, so that waiting itself does not become a reason to keep holding.
3. **Bring order-book observations into my trade journal.** Record the price levels I am watching, actual executions, and subsequent price reactions, then compare them with my entry judgment afterward. A screenshot of a large resting order captures only one moment; the ongoing sequence is more useful to record.
4. **Review both amounts and process.** Preserve actual execution-price precision and partial-exit records, distinguish cumulative purchase cost from capital committed to simultaneous positions and from account capital, then assess capital use and exit arrangements.

The reminder I take from this reflection is specific: the next time I make a decision, first understand the potential loss and the positions still tying up capital, then decide whether the new opportunity is worth adding.

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

## 交易背景与复盘范围

这篇复盘聚焦 **2026年12月9日记录中的五组交易**：两组QQQ Put、一组QQQ组合、一组SPXW Put，以及AVGO股票。按组合显示的净报价暂计，这五组交易的**毛亏损为$2,531.60，未扣佣金及费用**。这是本表所列交易的结果。

我最想看清楚的是盈亏结构：**三组正收益合计$2,068.40，两组QQQ Put亏损合计$4,600**。盈利的组数更多，最后却仍然亏损。复盘时，我需要把每一笔的金额、仓位和退出过程放在一起看。

[![12月9日五组交易完整记录图，包含买卖时间、数量、实际成交价和毛盈亏](/assets/img/trading-reflections/2026-12-09/five-trades-record-zh.png)](/assets/img/trading-reflections/2026-12-09/five-trades-record-zh.png)

_图中包含本篇五组交易，时间为美东ET订单时间；SPXW卖出“约15:15”按回忆暂记，AVGO买入时间留空，组合按净报价暂计。_

## 风险与仓位：两笔QQQ Put要合起来看

**09:33:26**，我买入50张QQQ 645 Put，实际成交价为$2.32，买入成本$11,600。**09:38:59**，我又买入30张QQQ 648 Put，成交价$2.52，买入成本$7,560。两份合约都在12月9日到期。

第二笔开仓后，两组QQQ Put同时存在，原买入成本合计$19,160。它们的行权价不同，但都是同一标的的看跌期权。我会把这部分仓位一起审视。

$$
C_{\mathrm{QQQ\ puts}}=50\times100\times2.32+30\times100\times2.52=\$19{,}160.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">投入：</span>把两组QQQ Put的张数、每张100的乘数和实际买入价相乘后相加。<span class="intuition-effect">直观理解：</span>第二笔加入后，仅这两组就对应$19,160的买入成本，不能只看某一张合约的报价。<span class="intuition-limit">口径：</span>这是两组QQQ Put同时持有时的原买入成本；全账户本金、全部仓位的峰值占用和净方向风险，需要另外统计。
</aside>

645 Put在 **12:01:09** 全部卖出，成交价保留为 **$1.534**，毛亏损$3,930。648 Put分两次卖出：**12:01:54**卖20张@$2.34，**12:04:29**卖10张@$2.21，合计毛亏损$670。

$$
\begin{aligned}
R_{645\mathrm{P}}&=\frac{-3{,}930}{11{,}600}\times100\%\approx-33.88\%,\\
R_{648\mathrm{P}}&=\frac{-670}{7{,}560}\times100\%\approx-8.86\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">比较：</span>分别用每组已实现毛亏损除以该组的买入成本。<span class="intuition-effect">直观理解：</span>645 Put平仓时损失了约三分之一的买入权利金，是本表亏损的主要来源。<span class="intuition-limit">口径：</span>这里衡量的是平仓损失相对买入成本的比例；盘中最大回撤和账户收益率需要各自对应的数据。
</aside>

按订单时间计算，645 Put的买入到卖出跨度为 **2小时27分43秒**；648 Put从买入到最后一笔卖出为 **2小时25分30秒**。这些时间给了我回放交易的起止点。下一步要复查的是：持有过程中原来的理由是否仍然成立，什么时候需要重新评估，而不能只用最终亏损去解释整段过程。

## 执行与结果：把五组交易放进同一本账

两组QQQ Put退出后，QQQ组合在 **12:06:07** 以每组净支出$5.45成交10组，**12:22:43**以每组净收入$5.80成交10组，按显示净报价暂计毛盈利$350。

SPXW 7200 Put在 **15:11:19** 买入10张@$4.50，卖出价$5.00，毛盈利$500；卖出时间按回忆记为 **约15:15**。AVGO股票按80股@$314.67的买入成本核算，在 **17:50:37** 卖出80股@$329.90，毛盈利$1,218.40；买入时间留空。

以下期权均在 **2026/12/09** 到期；AVGO为股票。表内保留全部11条成交记录：单笔买卖按实际成交价记账，组合保留显示的净支出与净收入。

| 合约                                | 买入订单时间 · 数量 × 成交价   | 卖出订单时间 · 数量 × 成交价                         |       买入成本 |       卖出回款 |           毛盈亏 |
| ----------------------------------- | ------------------------------ | ---------------------------------------------------- | -------------: | -------------: | ---------------: |
| QQQ 645 Put · 2026/12/09            | 09:33:26 · 50 张 × $2.32       | 12:01:09 · 50 张 × $1.534                            |     $11,600.00 |      $7,670.00 |       −$3,930.00 |
| QQQ 648 Put · 2026/12/09            | 09:38:59 · 30 张 × $2.52       | 12:01:54 · 20 张 × $2.34<br>12:04:29 · 10 张 × $2.21 |      $7,560.00 |      $6,890.00 |         −$670.00 |
| QQQ 652 Call / 649 Put · 2026/12/09 | 12:06:07 · 10 组 × 净支出$5.45 | 12:22:43 · 10 组 × 净收入$5.80                       |      $5,450.00 |      $5,800.00 | +$350.00（暂计） |
| SPXW 7200 Put · 2026/12/09          | 15:11:19 · 10 张 × $4.50       | 约15:15 · 10 张 × $5.00                              |      $4,500.00 |      $5,000.00 |         +$500.00 |
| AVGO · 股票                         | — · 80 股 × $314.67            | 17:50:37 · 80 股 × $329.90                           |     $25,173.60 |     $26,392.00 |       +$1,218.40 |
| **本表合计**                        | —                              | —                                                    | **$54,283.60** | **$51,752.00** |   **−$2,531.60** |

$$
\begin{aligned}
C_{\mathrm{cum}}&=\$54{,}283.60,\\
P_{\mathrm{sales}}&=\$51{,}752.00,\\
\Pi_{\mathrm{listed}}&=51{,}752.00-54{,}283.60=-\$2{,}531.60.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">汇总：</span>加总五组交易的买入成本和卖出回款，组合沿用净支出与净收入。<span class="intuition-effect">直观理解：</span>本表回收的金额比累计投入少$2,531.60，佣金和费用尚未扣除。<span class="intuition-limit">口径：</span>这是所列五组交易的毛额暂计结果。累计买入成本会重复计入周转资金，账户本金和同时持仓占用应另行核对。
</aside>

## 复盘结论：盈利组数不能代替盈亏结构

这五组里，QQQ组合、SPXW Put和AVGO都是正收益，但合起来的$2,068.40仍然不足以覆盖两笔QQQ Put的$4,600亏损。645 Put单独一组的亏损，已经超过其余三组的正收益总和。

对我来说，最值得反复看的就是这个差距：**一笔较大的亏损，可能需要后面多笔盈利才能弥补。** 我需要先理解每笔交易可能占用多少资金、亏损扩大时如何处理，再去看盈利的笔数。

同时，我也要把不同工具放回各自的背景。QQQ与SPXW期权、AVGO股票的报价、数量单位和持仓过程不同。把它们放在同一张表里，方便的是核对金额；评估交易质量时，还要逐笔看当时的条件和执行。

## 下次怎么做

1. **同一标的的仓位一起管理。** 新增另一个行权价之前，先把仍在场的QQQ仓位、原买入成本和可承受亏损放在一起看。
2. **在开仓前写清重新评估和退出的条件。** 包括什么变化会让原判断失效，以及持有超过预期时要检查什么，避免让等待本身变成继续持有的理由。
3. **把盘口观察接进交易日志。** 记录关注的价位、实际成交与价格随后的反应，交易后再对照入场判断。大挂单的截图只保留一个时刻，持续过程更值得记录。
4. **复盘时同时看金额与过程。** 保留实际成交精度和分批退出记录，分清累计买入成本、同时持仓占用与账户本金，再评价资金使用和退出安排。

这篇给我的提醒很具体：下一次做决定时，先把可能承担的损失和仍占用的仓位看清，再判断这笔机会是否值得加入。

</div>
