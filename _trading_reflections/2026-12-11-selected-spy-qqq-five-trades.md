---
title: December 11 Trade Review | Partial Exits and Capital Use in Five Selected Trades
title_zh: 12月11日交易复盘｜保留五组交易中的分批兑现与资金使用
date: "2026-12-11"
description: "A review of five selected SPY and QQQ option trade groups: partial exits, holding intervals, and two capital bases. These records do not represent the full trading day."
description_zh: 回看保留的五组SPY与QQQ期权交易，比较分批退出、持仓时间与两种资金口径；这份节选不代表当天全部交易表现。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

This reflection covers **five selected SPY and QQQ option trade groups from December 11, 2026**: 130 contracts bought and 130 sold, for a **gross profit of $3,040**, before commissions and fees. This is a selected execution record. The third SPY 700 Put group includes only 20 matched contracts; it cannot represent my full trading day or account performance.

[![Approved original Chinese-language ledger of the five selected SPY and QQQ trade groups, showing buy and sell times, quantities, execution prices, gross P&L, and both capital measures.](/assets/img/trading-reflections/2026-12-11/selected-five-trades-zh.png)](/assets/img/trading-reflections/2026-12-11/selected-five-trades-zh.png)

_The approved original Chinese-language ledger lists all five matched trade groups included in this reflection. Times follow the screenshot order times in Eastern Time (ET); prices are actual execution prices, with a multiplier of 100 per contract. The illustrated scope is not the complete trading-day record. The matching English table below gives every selected trade._

## Trading context and scope

The selected records include three rounds of **SPY 700 Put**, one **SPY 707 Put**, and one **QQQ 641 Put**. All SPY contracts expired on **December 11, 2026**, making them same-day-expiration trades. The QQQ contract expired on **December 14, 2026**. Although I also bought and sold it on December 11, it was **not a 0DTE trade**.

I want to review two questions through these records: **how a profit was realized through partial exits, and how much capital and time the result required.** The final profit is a starting point. Quantities, matched buys and sells, and exit times also need to be examined together.

## Risk and capital use

The five selected groups used **$26,200** in cumulative acquisition premium and returned **$29,240** in sale proceeds.

$$
\begin{aligned}
C_{\mathrm{cum}}&=5{,}400+5{,}400+3{,}000+3{,}240+9{,}160=\$26{,}200,\\
P_{\mathrm{sales}}&=5{,}970+6{,}150+3{,}400+3{,}780+9{,}940=\$29{,}240,\\
\Pi_{\mathrm{selected}}&=29{,}240-26{,}200=\$3{,}040.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Calculation:</span> Sum the acquisition costs and sale proceeds of the matched trades selected for this illustration. <span class="intuition-effect">Intuition:</span> The proceeds exceeded cumulative acquisition premium by $3,040. <span class="intuition-limit">Scope:</span> This is the selected record's gross P&L before costs; cumulative acquisition premium includes reused capital and is not account capital.
</aside>

In order-time sequence, the selected positions did not overlap. **Peak open acquisition cost within this illustration was $9,160**, corresponding to the 20 QQQ 641 Put contracts bought at 14:02:27. This and cumulative acquisition premium answer different questions: the first measures acquisition cost committed to selected positions at the same time; the second measures premium paid across all five groups.

$$
\begin{aligned}
R_{\mathrm{peak}}&=\frac{3{,}040}{9{,}160}\times100\%\approx33.19\%,\\
R_{\mathrm{cum}}&=\frac{3{,}040}{26{,}200}\times100\%\approx11.60\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Denominators:</span> Divide the same $3,040 gross profit by peak selected acquisition cost and cumulative acquisition premium respectively. <span class="intuition-effect">Intuition:</span> With capital reused across trades, both ratios can hold at once. <span class="intuition-limit">Scope:</span> Neither is an account return. The $9,160 is not the full account's peak risk, minimum required capital, or intraday drawdown.
</aside>

This reminds me to avoid describing the result using only the larger percentage. **Any comparison of returns should state both the denominator and which trades were selected.** The execution table also cannot reconstruct price fluctuations during the holding periods. I do not treat these capital ratios as a Sharpe ratio or a risk-adjusted return.

## Execution and results

| Instrument / expiration                                | Buy time · quantity × price | Sell time · quantity × price                   |  Entry cost |    Proceeds |   Gross P&L |
| ------------------------------------------------------ | --------------------------- | ---------------------------------------------- | ----------: | ----------: | ----------: |
| SPY 700 Put · Round 1<br>2026/12/11                    | 09:31:55 · 30 × $1.80       | 09:39:06 · 20 × $2.06<br>09:44:14 · 10 × $1.85 |      $5,400 |      $5,970 |       +$570 |
| SPY 700 Put · Round 2<br>2026/12/11                    | 09:48:08 · 30 × $1.80       | 09:52:00 · 20 × $2.10<br>10:01:40 · 10 × $1.95 |      $5,400 |      $6,150 |       +$750 |
| SPY 700 Put · Round 3 (selected portion)<br>2026/12/11 | 10:03:31 · 20 × $1.50       | 10:06:13 · 10 × $1.80<br>10:12:03 · 10 × $1.60 |      $3,000 |      $3,400 |       +$400 |
| SPY 707 Put<br>2026/12/11                              | 11:42:09 · 30 × $1.08       | 12:01:15 · 30 × $1.26                          |      $3,240 |      $3,780 |       +$540 |
| QQQ 641 Put<br>2026/12/14                              | 14:02:27 · 20 × $4.58       | 14:15:36 · 20 × $4.97                          |      $9,160 |      $9,940 |       +$780 |
| **Selected subtotal**                                  | **130 contracts bought**    | **130 contracts sold**                         | **$26,200** | **$29,240** | **+$3,040** |

The selected records for the first three SPY 700 Put rounds each show two sales, realizing **$570, $750, and $400** respectively. A later sale did not automatically mean a higher price: round one sold at $2.06 and then $1.85; round two at $2.10 and then $1.95; the selected part of round three at $1.80 and then $1.60. **Partial exits were carried through into the executions, but final profitability alone does not establish that keeping each remaining position was the best decision.**

From the buy order to the last sell order in this table, the three selected rounds lasted **12m19s, 13m32s, and 8m32s** respectively. These intervals identify windows for reviewing the market at the time. They do not mean the positions were continuously profitable and cannot replace a record of maximum unrealized loss.

The SPY 707 Put round spanned **19m06s** and made $540 gross; the QQQ 641 Put round spanned **13m09s** and made $780 gross. Across the selected records, SPY contributed **$2,260** and QQQ **$780**. The QQQ group's $780 gross profit was the largest among the five selected groups, and its $9,160 acquisition cost was also the largest. I will therefore compare profit, capital committed, and elapsed time together.

## Takeaways

The most useful habit to preserve here is **recording how partial profits were realized**. For example, round one is more informative when broken into $520 earned on 20 contracts and $50 on 10 contracts, rather than simply “30 contracts made $570.” That makes it possible to review what happened to the remaining position after the first sale.

I also need to distinguish **making a profit, using capital efficiently, and keeping the trading process under control**. The table verifies some information about the first two, but does not provide complete intraday quotes, unrealized losses, or an account equity path. Five profitable selected groups therefore do not establish a strategy's win rate or consistency. Excluded records must also remain part of any assessment of the full day's execution.

## What I will do next time

1. **Write down the observations supporting entry and the conditions that would change my assessment.** This will let the next review refer to the information available at the time, instead of inferring reasons from the outcome.
2. **When taking partial exits, also record the conditions for managing the remaining position.** After the first sale, reassess how much remains, how much acquisition cost is still committed, and what subsequent changes would require an exit.
3. **Check expiration dates separately from trade dates.** SPY expiring that day and QQQ expiring on the next trading day should not share the same 0DTE label.
4. **A presentation can be selective; an overall assessment should return to the complete ledger.** Record open positions, maximum unrealized loss, and capital committed together, then judge whether the result justified those risks.

The habit I want to retain is this: **whenever I look at a profit, I will also look at which trades produced it, how much capital they used, and what I took on while holding them.**

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

这篇复盘整理我在 **2026年12月11日保留的5组SPY与QQQ期权交易**，共买入、卖出各130张，毛盈利 **$3,040**，未扣佣金及费用。它是一份筛选后的成交记录；第3轮SPY 700 Put只保留其中20张的买卖配对，不能据此概括当天全部交易或账户表现。

[![12月11日保留的5组SPY与QQQ交易完整记录图，包含买卖时间、数量、成交价、毛盈亏与两种资金口径](/assets/img/trading-reflections/2026-12-11/selected-five-trades-zh.png)](/assets/img/trading-reflections/2026-12-11/selected-five-trades-zh.png)

_图中完整列出本篇保留的5组配对记录。时间沿用截图订单时间，美东ET；价格采用实际成交价，每张乘数100。图示统计范围不等于当天完整交易记录。_

## 交易背景与记录范围

这次保留的记录包括三轮 **SPY 700 Put**、一轮 **SPY 707 Put**，以及一轮 **QQQ 641 Put**。SPY合约均在 **2026年12月11日到期**，属于当天到期交易；QQQ合约在 **2026年12月14日到期**，虽然也是当天买入并卖出，但不能把它一起写成0DTE。

我想通过这些记录回看两个问题：**一笔盈利是怎样分批兑现的，以及这笔结果占用了多少资金、持续了多长时间。** 最后的盈利数字只是一个起点，数量、买卖配对和退出时间也需要放在一起看。

## 风险与资金使用

这5组记录累计支付买入权利金 **$26,200**，卖出回款 **$29,240**。

$$
\begin{aligned}
C_{\mathrm{cum}}&=5{,}400+5{,}400+3{,}000+3{,}240+9{,}160=\$26{,}200,\\
P_{\mathrm{sales}}&=5{,}970+6{,}150+3{,}400+3{,}780+9{,}940=\$29{,}240,\\
\Pi_{\mathrm{selected}}&=29{,}240-26{,}200=\$3{,}040.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">计算：</span>分别加总本图保留配对的买入成本与卖出回款。<span class="intuition-effect">直观理解：</span>卖出收回的金额比累计买入多出$3,040。<span class="intuition-limit">范围：</span>这是筛选后记录的毛盈亏，尚未扣费；累计买入包含资金重复周转，不是账户本金。
</aside>

按订单先后顺序，本图保留的持仓没有相互重叠。**图示峰值未平仓买入成本是$9,160**，对应14:02:27买入的20张QQQ 641 Put。它与累计买入权利金回答的是不同问题：前者看保留持仓同时占用的买入成本，后者看这批交易累计花了多少权利金。

$$
\begin{aligned}
R_{\mathrm{peak}}&=\frac{3{,}040}{9{,}160}\times100\%\approx33.19\%,\\
R_{\mathrm{cum}}&=\frac{3{,}040}{26{,}200}\times100\%\approx11.60\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">分母：</span>同样的$3,040毛盈利，分别除以图示峰值持仓买入成本和累计买入权利金。<span class="intuition-effect">直观理解：</span>资金多次周转后，两个比率可以同时成立。<span class="intuition-limit">范围：</span>两者均非账户收益率；$9,160也不是完整账户的峰值风险、最低所需资金或盘中回撤。
</aside>

这提醒我，不能只挑更大的百分比描述结果。**比较收益时，应当同时说明分母和保留了哪些交易。** 成交表也不足以还原持仓期间的价格波动；这篇不把两个资金比率当作Sharpe Ratio或风险调整后的收益。

## 执行与结果

| 合约／到期日                                  | 买入时间·数量×价格      | 卖出时间·数量×价格                                 |    买入成本 |    卖出回款 |      毛盈亏 |
| --------------------------------------------- | ----------------------- | -------------------------------------------------- | ----------: | ----------: | ----------: |
| SPY 700 Put · 第1轮<br>2026/12/11             | 09:31:55 · 30张 × $1.80 | 09:39:06 · 20张 × $2.06<br>09:44:14 · 10张 × $1.85 |      $5,400 |      $5,970 |       +$570 |
| SPY 700 Put · 第2轮<br>2026/12/11             | 09:48:08 · 30张 × $1.80 | 09:52:00 · 20张 × $2.10<br>10:01:40 · 10张 × $1.95 |      $5,400 |      $6,150 |       +$750 |
| SPY 700 Put · 第3轮（保留部分）<br>2026/12/11 | 10:03:31 · 20张 × $1.50 | 10:06:13 · 10张 × $1.80<br>10:12:03 · 10张 × $1.60 |      $3,000 |      $3,400 |       +$400 |
| SPY 707 Put<br>2026/12/11                     | 11:42:09 · 30张 × $1.08 | 12:01:15 · 30张 × $1.26                            |      $3,240 |      $3,780 |       +$540 |
| QQQ 641 Put<br>2026/12/14                     | 14:02:27 · 20张 × $4.58 | 14:15:36 · 20张 × $4.97                            |      $9,160 |      $9,940 |       +$780 |
| **保留记录小计**                              | **买入130张**           | **卖出130张**                                      | **$26,200** | **$29,240** | **+$3,040** |

前三轮SPY 700 Put的保留记录都分两次卖出，分别兑现 **$570、$750和$400**。第二次卖出价并不都比第一次高：第1轮是$2.06之后卖$1.85，第2轮是$2.10之后卖$1.95，第3轮保留部分是$1.80之后卖$1.60。**这说明分批退出确实落实到了成交，但不能仅凭最终盈利，就认定每次保留仓位都做得最好。**

从买入订单到本表最后一笔卖出订单，三轮保留记录分别相隔 **12分19秒、13分32秒和8分32秒**。这些时间给出了回看当时行情的区间，不代表其间一直盈利，也不能替代最大浮亏记录。

SPY 707 Put这一轮相隔 **19分06秒**，毛盈利$540；QQQ 641 Put这一轮相隔 **13分09秒**，毛盈利$780。保留记录中，SPY合计毛盈利 **$2,260**，QQQ合计毛盈利 **$780**。QQQ这一组的毛盈利$780是保留的5组中最高的，买入成本$9,160也是最高的，所以我会把金额、资金占用和时间一起比较。

## 复盘结论

这次最值得留下的，是**把分批兑现过程写清楚**。例如第1轮不是简单记录“30张盈利$570”，而是拆成20张盈利$520、10张盈利$50；这样才能回看第一批退出之后，剩余仓位经历了什么。

我也需要区分三件事：**有盈利、资金效率较高、交易过程可控。** 本表能够核对前两者的部分信息，但没有提供完整的盘中报价、浮亏和账户净值路径。因此，保留的5组全部盈利不构成策略胜率或稳定性的证据；被排除记录也不能在评价整日执行时消失。

## 下次怎么做

1. **入场时写下观察依据和改变判断的条件。** 让下次复盘能对照当时的信息，而不只从成交结果倒推理由。
2. **分批退出时，同时记录剩余仓位的处理条件。** 第一批卖出后，重新核对还持有多少、还占用多少成本，以及后续什么变化需要退出。
3. **把到期日和交易日分开核对。** SPY当天到期与QQQ跨到下一交易日到期，不应使用同一个0DTE标签。
4. **展示可以节选，整体评价仍回到完整账本。** 同时记录未平仓持仓、最大浮亏与资金占用，再判断收益是否值得承担这些风险。

我希望留下的习惯是：**每次看盈利，都同时看它来自哪些交易、用了多少资金，以及在持仓过程中承担了什么。**

</div>
