---
title: December 14 Trade Review | Partial Exits, Losses and Capital Turnover
title_zh: 12月14日交易复盘｜分批退出、亏损记录与资金周转
date: "2026-12-14"
description: I review five completed QQQ and SPY option trade groups, comparing partial exits, the loss on the first QQQ 644 Put round, and two measures of capital use.
description_zh: 复盘五组已完成的QQQ与SPY期权交易，比较分批退出、QQQ 644 Put第一轮亏损，以及峰值和累计两种资金口径。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

This reflection covers **the 5 sets of QQQ and SPY option trades shown in the screenshots for December 14, 2026**: 250 contracts bought and 250 sold, with a gross profit of **$8,480**, before commissions and fees. QQQ contributed $4,760 in gross profit and SPY contributed $3,720. The $1,060 loss in the first round of QQQ 644 Put is also retained in full.

[![Complete record of the five QQQ and SPY trades on December 14, including buy and sell times, quantities, actual fill prices, profit and loss, and two capital bases; original Chinese graphic with an English ledger below](/assets/img/trading-reflections/2026-12-14/qqq-spy-full-record-zh.png)](/assets/img/trading-reflections/2026-12-14/qqq-spy-full-record-zh.png)

_“Complete” in the original Chinese graphic refers to the buy and sell details for the 5 sets of trades in this article; the English ledger below accompanies that graphic. Times are order times in U.S. Eastern Time (ET), prices are actual fill prices, and each contract has a multiplier of 100. Canceled orders, other underlyings, and records outside the screenshots are excluded._

## Trading Context and Record Scope

The 5 sets of trades were **QQQ 647 Call, QQQ 647 Put, two rounds of QQQ 644 Put, and SPY 703 Put**. Both the trade date and expiration date were December 14, 2026, making all of them 0DTE trades.

I want to focus this reflection on **the exit process, the loss record, and capital turnover**. The final $8,480 tells me how much these fills earned in aggregate. The trade-by-trade record lets me examine which exit batches realized the profits, how the loss was realized, and how much premium I actually committed each time.

## Risk and Capital Use

These 5 sets of trades involved **$42,950** in cumulative purchase premiums and **$51,430** in total sale proceeds.

$$
\begin{aligned}
C_{\mathrm{cum}}&=13{,}600+8{,}300+7{,}050+7{,}000+7{,}000=\$42{,}950,\\
P_{\mathrm{sales}}&=14{,}730+11{,}740+5{,}990+8{,}250+10{,}720=\$51{,}430,\\
\Pi_{\mathrm{shown}}&=51{,}430-42{,}950=\$8{,}480.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Calculation:</span> Add up the purchase costs and sale proceeds for the 5 sets of trades separately. <span class="intuition-effect">Intuition:</span> The amount recovered from selling exceeded the cumulative premiums paid by $8,480. <span class="intuition-limit">Scope:</span> This is the realized profit and loss of the trades shown, before fees; it is not the result for the full account or all trades that day.
</aside>

In order-time sequence, these 5 positions did not overlap. **The peak purchase cost of open positions shown was $13,600**, immediately after buying 50 QQQ 647 Call contracts at 09:36:15: 50 × $2.72 × 100. That position was fully sold at 09:37:59, before the next one was opened.

I therefore retain two capital bases: peak position cost measures the purchase cost tied up simultaneously in the positions shown, while cumulative purchase premiums include repeated use of capital.

$$
\begin{aligned}
R_{\mathrm{peak}}&=\frac{8{,}480}{13{,}600}\times100\%\approx62.35\%,\\
R_{\mathrm{cum}}&=\frac{8{,}480}{42{,}950}\times100\%\approx19.74\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Denominators:</span> Divide the same $8,480 gross profit by the $13,600 peak cost and the $42,950 cumulative purchase premiums. <span class="intuition-effect">Intuition:</span> These reflect different measures of capital use; I should not retain only the larger percentage. <span class="intuition-limit">Scope:</span> Neither is an account return. The peak is based on purchase cost, not peak intraday market value, maximum drawdown, or the Sharpe ratio.
</aside>

## Execution and Results

| Contract (all expire 2026/12/14) | Buy time · quantity × fill price | Sell time · quantity × fill price                                                                                                        | Purchase cost | Sale proceeds |   Gross P&L |
| -------------------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------: | ------------: | ----------: |
| QQQ 647 Call                     | 09:36:15 · 50 contracts × $2.72  | 09:37:59 · 50 contracts × $2.946                                                                                                         |       $13,600 |       $14,730 |     +$1,130 |
| QQQ 647 Put                      | 09:50:39 · 50 contracts × $1.66  | 09:56:23 · 10 contracts × $2.11<br>09:56:48 · 10 contracts × $2.28<br>09:58:52 · 10 contracts × $2.55<br>10:00:55 · 20 contracts × $2.40 |        $8,300 |       $11,740 |     +$3,440 |
| QQQ 644 Put · Round 1            | 10:54:56 · 50 contracts × $1.41  | 10:59:40 · 30 contracts × $1.31<br>11:05:47 · 20 contracts × $1.03                                                                       |        $7,050 |        $5,990 |     −$1,060 |
| QQQ 644 Put · Round 2            | 11:27:23 · 50 contracts × $1.40  | 11:31:49 · 50 contracts × $1.65                                                                                                          |        $7,000 |        $8,250 |     +$1,250 |
| SPY 703 Put                      | 12:05:48 · 50 contracts × $1.40  | 12:14:55 · 20 contracts × $1.74<br>12:16:15 · 10 contracts × $2.06<br>12:16:35 · 10 contracts × $2.21<br>12:17:42 · 10 contracts × $2.97 |        $7,000 |       $10,720 |     +$3,720 |
| **Total shown**                  | **250 contracts bought**         | **250 contracts sold**                                                                                                                   |   **$42,950** |   **$51,430** | **+$8,480** |

The QQQ 647 Call buy and sell orders were **1 minute 44 seconds** apart, producing $1,130 in gross profit. I retain the sell fill price to three decimal places, **$2.946**, to avoid changing the actual amount by rounding the price before calculating.

QQQ 647 Put was sold in four batches for a gross profit of $3,440, with **10 minutes 16 seconds** between the buy order and the final sell order. The sell prices were $2.11, $2.28, $2.55, and $2.40, respectively; the final batch was not sold at the highest price. For SPY 703 Put, the four sell prices were $1.74, $2.06, $2.21, and $2.97, respectively, producing $3,720 in gross profit over **11 minutes 54 seconds**.

**Scaling out can produce different outcomes.** In my review, I need to compare how much of the position remained after each sale and what happened to that remaining portion, rather than looking only at the final price.

The two rounds of QQQ 644 Put lasted **10 minutes 51 seconds** and **4 minutes 26 seconds**, respectively. In the first round, I exited in batches at $1.31 and $1.03, realizing a $1,060 loss. In the second round, I sold the entire position at $1.65 for a gross profit of $1,250. **The two rounds combined produced only +$190**, so I need to evaluate them separately and reconcile their combined result.

## Lessons from the Review

In the record shown, the 4 profitable sets earned a total of **$9,540**, while 1 set lost **$1,060**, leaving a gross profit of $8,480. I will retain the losing set because it is as necessary as the profitable trades for understanding the execution process.

The reminder I most want to retain is this: **Making the money back later does not remove the need to review the earlier trade.** The $1,250 profit in the second round of QQQ 644 Put cannot replace an examination of the first round’s $1,060 loss. I need to review the actual exits in the first round and the new entry in the second round separately.

At the same time, **profit, capital use, and risk during the trade need to be assessed separately**. This fill record lets me reconcile realized results and purchase costs, but it does not provide a complete history of position quotes or the path to the largest unrealized loss. Neither 62.35% nor 19.74% alone establishes that the trading process involved low risk, or supports a judgment about the strategy’s consistency.

## What I Will Do Next

1. **Write down my observations and the conditions that would change my assessment before opening a position.** When trading the same contract again, reassess the current conditions rather than simply carrying forward the previous round’s conclusion.
2. **Update the plan for the remaining position after each partial sale.** Record how many contracts remain, their purchase cost, and what I need to observe before the next exit.
3. **Record each round in the same contract separately and reconcile the combined result.** Retain both the profit or loss of each round and the aggregate result, so that I do not remember only the later profitable round.
4. **Add data from the holding period.** Record the largest unrealized loss, quote changes, and capital committed, then compare them with the final profit to build a more complete risk review over time.

Next time, I want to answer more clearly: **How did I earn this money, what did I bear along the way, and is the same process worth repeating?**

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

这篇复盘记录 **2026年12月14日截图中的5组QQQ与SPY期权交易**，共买入、卖出各250张，毛盈利 **$8,480**，未扣佣金及费用。QQQ合计毛盈利$4,760，SPY合计毛盈利$3,720；其中QQQ 644 Put第1轮亏损$1,060，也完整保留在记录中。

[![12月14日QQQ与SPY五组交易完整记录，包含买卖时间、数量、实际成交价、盈亏及两种资金口径](/assets/img/trading-reflections/2026-12-14/qqq-spy-full-record-zh.png)](/assets/img/trading-reflections/2026-12-14/qqq-spy-full-record-zh.png)

_图中“完整”指本篇5组交易的买卖明细。时间为美东ET订单时间，价格采用实际成交价，每张乘数100；不包含撤单、其他标的或截图外记录。_

## 交易背景与记录范围

这次的5组交易分别是 **QQQ 647 Call、QQQ 647 Put、两轮QQQ 644 Put，以及SPY 703 Put**。交易日和到期日均为2026年12月14日，都是0DTE。

我想把这次复盘的重点放在 **退出过程、亏损记录和资金周转** 上。最后的$8,480告诉我这些成交合计赚了多少；逐笔记录才能让我继续检查，盈利是在哪一批兑现的、亏损是怎样实现的，以及每次实际投入了多少权利金。

## 风险与资金使用

这5组交易累计支付买入权利金 **$42,950**，累计卖出回款 **$51,430**。

$$
\begin{aligned}
C_{\mathrm{cum}}&=13{,}600+8{,}300+7{,}050+7{,}000+7{,}000=\$42{,}950,\\
P_{\mathrm{sales}}&=14{,}730+11{,}740+5{,}990+8{,}250+10{,}720=\$51{,}430,\\
\Pi_{\mathrm{shown}}&=51{,}430-42{,}950=\$8{,}480.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">计算：</span>分别加总5组交易的买入成本和卖出回款。<span class="intuition-effect">直观理解：</span>卖出收回的金额比累计支付的权利金多$8,480。<span class="intuition-limit">范围：</span>这是图示交易未扣费的已实现盈亏，不是完整账户或全天所有交易的结果。
</aside>

按订单时间顺序，这5组持仓没有重叠。**图示峰值未平仓买入成本是$13,600**，出现在09:36:15买入50张QQQ 647 Call之后：50 × $2.72 × 100。该组在09:37:59全部卖出，之后才开下一组。

所以我会同时保留两种资金口径：峰值持仓成本看本图持仓同时占用的买入成本，累计买入权利金则包含资金多次周转。

$$
\begin{aligned}
R_{\mathrm{peak}}&=\frac{8{,}480}{13{,}600}\times100\%\approx62.35\%,\\
R_{\mathrm{cum}}&=\frac{8{,}480}{42{,}950}\times100\%\approx19.74\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">分母：</span>把同样的$8,480毛盈利分别除以$13,600峰值成本和$42,950累计买入权利金。<span class="intuition-effect">直观理解：</span>两者反映不同的资金使用口径，不能只保留更大的百分比。<span class="intuition-limit">范围：</span>两项均非账户收益率；峰值按买入成本计算，不是盘中市值峰值、最大回撤或Sharpe Ratio。
</aside>

## 执行与结果

| 合约（均2026/12/14到期） | 买入时间·数量×成交价    | 卖出时间·数量×成交价                                                                                     |    买入成本 |    卖出回款 |      毛盈亏 |
| ------------------------ | ----------------------- | -------------------------------------------------------------------------------------------------------- | ----------: | ----------: | ----------: |
| QQQ 647 Call             | 09:36:15 · 50张 × $2.72 | 09:37:59 · 50张 × $2.946                                                                                 |     $13,600 |     $14,730 |     +$1,130 |
| QQQ 647 Put              | 09:50:39 · 50张 × $1.66 | 09:56:23 · 10张 × $2.11<br>09:56:48 · 10张 × $2.28<br>09:58:52 · 10张 × $2.55<br>10:00:55 · 20张 × $2.40 |      $8,300 |     $11,740 |     +$3,440 |
| QQQ 644 Put · 第1轮      | 10:54:56 · 50张 × $1.41 | 10:59:40 · 30张 × $1.31<br>11:05:47 · 20张 × $1.03                                                       |      $7,050 |      $5,990 |     −$1,060 |
| QQQ 644 Put · 第2轮      | 11:27:23 · 50张 × $1.40 | 11:31:49 · 50张 × $1.65                                                                                  |      $7,000 |      $8,250 |     +$1,250 |
| SPY 703 Put              | 12:05:48 · 50张 × $1.40 | 12:14:55 · 20张 × $1.74<br>12:16:15 · 10张 × $2.06<br>12:16:35 · 10张 × $2.21<br>12:17:42 · 10张 × $2.97 |      $7,000 |     $10,720 |     +$3,720 |
| **图示合计**             | **买入250张**           | **卖出250张**                                                                                            | **$42,950** | **$51,430** | **+$8,480** |

QQQ 647 Call从买入到卖出订单相隔 **1分44秒**，毛盈利$1,130。卖出成交价保留三位小数 **$2.946**，避免先四舍五入再计算，改变实际金额。

QQQ 647 Put分四批退出，毛盈利$3,440，买入到最后卖出相隔 **10分16秒**。卖价依次为$2.11、$2.28、$2.55、$2.40，最后一批并没有卖在最高价；SPY 703 Put的四批卖价则依次为$1.74、$2.06、$2.21、$2.97，毛盈利$3,720，相隔 **11分54秒**。

**同样是分批卖出，结果会不同。** 复盘时，我需要对照每次卖出后还剩多少仓位，以及剩余部分后来经历了什么，而不只看最后一笔价格。

两轮QQQ 644 Put分别相隔 **10分51秒**和 **4分26秒**。第1轮在$1.31和$1.03分批退出，实现亏损$1,060；第2轮在$1.65全部卖出，毛盈利$1,250。**两轮合计只有+$190**，因此这两笔既要分开评价，也要合起来核对。

## 复盘结论

这次图示记录里，4组盈利合计 **$9,540**，1组亏损 **$1,060**，最后净得毛盈利$8,480。我会保留亏损那一组，因为它和盈利交易一样，都是理解执行过程的必要部分。

我最想留下的提醒是：**后来赚回来，不等于前一笔交易就不需要复盘。** 第二轮QQQ 644 Put盈利$1,250，不能替代对第一轮$1,060亏损的检查；第一轮的实际退出、第二轮的重新入场，需要分别回看。

与此同时，**盈利金额、资金使用和过程风险需要分开看**。这张成交表能够核对已实现结果和买入成本，却没有给出完整的持仓报价与最大浮亏路径。62.35%和19.74%都不能单独证明交易过程的风险较低，也不能据此判断策略稳定性。

## 下次怎么做

1. **开仓前写清观察依据与改变判断的条件。** 再次交易同一个合约时，重新检查当下条件，而不是只延续上一轮的结论。
2. **分批卖出后，更新剩余仓位的处理计划。** 同时记录还持有多少张、对应买入成本和下一次退出需要观察什么。
3. **同一合约多轮交易，分别记录并合计核对。** 既保留每轮的盈亏，也保留合并后的结果，避免只记住后来盈利的一轮。
4. **补上持仓过程的数据。** 记录最大浮亏、报价变化与资金占用，再与最后盈利一起比较，逐步建立更完整的风险复盘。

我希望下一次能更清楚地回答：**这笔钱是怎样赚到的，中间承担了什么，以及同样的过程是否值得重复。**

</div>
