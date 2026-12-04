---
title: "December 4 Review: After the OpenAI Revenue Miss, Trade Volatility, Not Direction"
title_zh: 12月4日复盘：OpenAI 收入不及预期之后，交易波动率而不是方向
date: "2026-12-04"
description: Checking whether the OpenAI report was systemic, whether implied volatility was fully priced, and how an inverted-term-structure QQQ calendar works.
description_zh: 核对 OpenAI 消息是否为系统性风险、隐含波动率是否已被定满，并拆解 QQQ 倒挂 calendar 的结构与风险。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

This is a pre-market planning review, not a record of executed trades. No position had been opened when it was written. Prices come from moomoo: overnight quotes as of 02:07 ET on December 4, and option prices from the December 3 regular-session close (options do not trade overnight). Nothing here is investment advice.

## Trading Context and Plan

After the December 3 close, the _Wall Street Journal_ reported that OpenAI ended November with about $50 billion in annualized revenue, roughly flat from two months earlier and nearly 20% below its internal fourth-quarter target. This was a press report from a single source, not an earnings release. QQQ had closed the regular session up 0.89% at 672.16; in the overnight session it traded at 658.31 (−2.06%) at 02:07 ET. November payrolls were due at 8:30 ET, and the December 11 expiry also covered the FOMC decision and Broadcom earnings on December 9 and CPI on December 10.

My notes that night:

- **Principles:** control position size, diversify, do not guess direction, and do not let the news drive my judgment.
- **Read:** an OpenAI problem is not a systemic risk; QQQ was down about 2.3%, which may be an overreaction for a single day; payrolls were still ahead.
- **Ideas:**
  - Use cash to look for oversold names that have nothing to do with AI but were dragged down anyway.
  - Use options to trade volatility rather than direction: find names whose volatility had not been fully absorbed, and consider spreads or straddles.
  - When the term structure is inverted (near-dated IV above longer-dated IV), consider a calendar: sell the near month and buy the far month at the same at-the-money strike. It earns from near-month IV falling and the near month's faster time decay; the maximum loss is the debit; its main enemy is a large one-way move in a short time.
  - **Don't let market news f\*\*\* your mind.**

## What the Data Showed

**Most semiconductors only gave back Thursday's rally.**

| Symbol    | vs. Thursday close (overnight) | vs. Wednesday close |
| --------- | ------------------------------ | ------------------- |
| QQQ       | −2.1% to −2.4%                 | −1.4%               |
| NVDA      | −4.8%                          | −5.5%               |
| SOXX      | −4.9%                          | −0.8%               |
| AMD       | −5.7%                          | +1.0%               |
| MU        | −5.2%                          | +0.3%               |
| SNDK      | −6.7%                          | +4.8%               |
| ORCL      | −4.4%                          | −3.9%               |
| DIA       | −0.4%                          |                     |
| XLV / XLP | +0.7% / +0.7%                  |                     |

The names that actually fell were those tied most directly to OpenAI spending, such as NVDA, ORCL, AVGO and TSM. Defensive sectors rose overnight, which looks more like rotation than a systemic sell-off. Overnight volume was very thin (NVDA traded under 1% of its regular-session volume), so these prices are only a rough guide.

**Implied volatility was already elevated and inverted before the report.**

| Symbol | 1-week IV | Jan 15 IV | 5-day realized | 20-day realized |
| ------ | --------- | --------- | -------------- | --------------- |
| QQQ    | ~28.5%    | ~25%      | 19%            | 48%             |
| SMH    | ~57%      | ~46%      | 43%            | 95%             |
| SNDK   | ~112%     | ~94%      | 116%           | 162%            |
| MU     | ~81%      | ~72%      | 58%            | 140%            |
| AMD    | ~79%      | ~66%      | 63%            | 136%            |

Part of the near-month premium reflects FOMC, CPI and Broadcom earnings, not only OpenAI. Every name's IV sat below its 20-day realized volatility; SNDK's IV was roughly equal to its 5-day realized volatility, making it the clearest case of volatility that was not fully priced.

## Risk and Position Sizing

The structure under consideration was a QQQ put calendar: sell the December 11 655 put and buy the January 15 655 put, using whichever strike is at the money around 10:00 ET.

- **Debit:** about $960 to $1,040 per spread, depending on how near-month IV reprices at the open. The maximum loss is the debit.
- **Theoretical maximum profit:** about +80% to +100%, only if QQQ closes exactly at the strike on December 11 and January IV is unchanged.
- **Breakevens at the December 11 expiry:** roughly ±3% to ±3.7%.
- **Alternative:** a double calendar (650 put plus 665 call) widens the profitable range but costs about twice as much and has a lower maximum return.
- **Sizing:** number of spreads = the maximum loss I accept on one trade ÷ the debit per spread. Check that a loss of half the debit in one day is tolerable. Calendars on QQQ, SMH and NVDA count as one trade.

Entry conditions, all required after 10:00 ET: near-month IV clearly above Thursday's ~29% (33% or more) with the gap to January widening to 6 points or more; the opening gap has finished; the strike is at the money.

Exit rules: take profit at +25% to +30%; also close when the remaining upside is less than half of what is at risk, or when the inversion has normalized. Stop out if QQQ moves about 2.5% from the strike, if the loss reaches 40% to 50% of the debit, or if the short put goes clearly in the money. Decide before the December 8 close whether to hold through FOMC and CPI. Always close both legs together with a limit order near the mid.

## Takeaways

1. **Verify "the news must raise volatility" with data.** Check where IV was before the report and what is on the event calendar.
2. **What a calendar really is:** selling the fast-decaying near month and buying the slow-decaying far month. It is short gamma and long vega. It fears a fast, large one-way move and tolerates back-and-forth swings: a 2% move followed by a 2% reversal ends close to where it started, while two 2% moves in the same direction do real damage.
3. **The maximum profit is not "near-month price ÷ debit".** It is the far option's value at the near expiry minus the debit. In the example, the near put's 11.62 decays to zero, but the far put also loses about 1.64 over those seven days, so the theoretical maximum is about 9.99 rather than 11.62. The far option's IV at that time is unknown when the trade is opened.
4. **Using puts is not a bearish bet.** At the same strike, put and call calendars have nearly the same payoff. The extra risk with puts is early assignment after a sharp sell-off.
5. **Choosing the strike is a directional view.** If I do not want to guess, I use the at-the-money strike or a double calendar.
6. **Calendars are closed, not exercised.** The best time to take profit is when the price is near the strike and the profit target is reached. If the price has moved away, follow the stop rule instead of waiting for it to come back.
7. **Not guessing direction is not the same as having no view.** A calendar bets that realized movement will be smaller than priced; a straddle bets it will be larger. Both need evidence such as IV versus realized volatility. Without it, no position is the best position.

## What I'll Do Next Time

- Check the facts first: what was actually reported, by whom, and whether it is an earnings release.
- Compare implied volatility with realized volatility and look at the event calendar before deciding whether volatility is cheap or expensive.
- Write down the entry conditions, take-profit and stop-loss rules before the open, and size by maximum loss.
- Do not trade the first 15 to 30 minutes after a gap, and do not enter until the opening repricing of IV is visible.

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

这是一篇盘前计划复盘，不是已执行交易的记录。写这篇时还没有开仓。数据来自 moomoo：夜盘价格截至纽约时间 12月4日 02:07，期权价格为 12月3日常规收盘价（期权夜盘不交易）。本文不构成投资建议。

## 交易背景与计划

12月3日收盘后，《华尔街日报》报道：OpenAI 11月底年化收入约 500 亿美元，和两个月前持平，比内部第四季度目标低近 20%。这是单一来源的媒体报道，不是财报。QQQ 当天常规时段收涨 0.89%（672.16），夜盘 02:07 为 658.31（−2.06%）。早上 8:30 公布 11月非农；12月11日到期之前，还有 12月9日的 FOMC 和博通财报、12月10日的 CPI。

我当晚的想法：

- **原则：** 控制仓位，分散风险，不猜涨跌，不让新闻扰乱判断。
- **判断：** OpenAI 出问题不是系统性风险；QQQ 跌了约 2.3%，单日可能超跌；早上还有非农。
- **想法：**
  - 用现金找和 AI 无关、却被一起拖下去的超跌股。
  - 用期权交易波动率，不押方向：找波动还没被消化的股票，做价差（spread）或跨式（straddle）。
  - IV 倒挂（近月高于远月）时做 calendar：卖近月、买远月，同一个平值行权价。赚的是近月 IV 回落和近月更快的时间衰减；最大亏损就是成本；最怕股价短期大幅单边移动。
  - **Don't let market news f\*\*\* your mind.**

## 数据验证

**大多数半导体只是吐回了周四的涨幅。**

| 标的      | 相对周四收盘（夜盘） | 相对周三收盘 |
| --------- | -------------------- | ------------ |
| QQQ       | −2.1% 至 −2.4%       | −1.4%        |
| NVDA      | −4.8%                | −5.5%        |
| SOXX      | −4.9%                | −0.8%        |
| AMD       | −5.7%                | +1.0%        |
| MU        | −5.2%                | +0.3%        |
| SNDK      | −6.7%                | +4.8%        |
| ORCL      | −4.4%                | −3.9%        |
| DIA       | −0.4%                |              |
| XLV / XLP | +0.7% / +0.7%        |              |

真正跌下去的是和 OpenAI 开支关系最直接的 NVDA、ORCL、AVGO、TSM。防御板块夜盘上涨，更像板块轮动，而不是系统性抛售。夜盘成交量很小（NVDA 不到常规时段的 1%），这些价格只能作为粗略参考。

**隐含波动率在消息出来之前就已经偏高，并且倒挂。**

| 标的 | 1 周 IV | 1月15日 IV | 过去 5 日实际波动 | 过去 20 日实际波动 |
| ---- | ------- | ---------- | ----------------- | ------------------ |
| QQQ  | ~28.5%  | ~25%       | 19%               | 48%                |
| SMH  | ~57%    | ~46%       | 43%               | 95%                |
| SNDK | ~112%   | ~94%       | 116%              | 162%               |
| MU   | ~81%    | ~72%       | 58%               | 140%               |
| AMD  | ~79%    | ~66%       | 63%               | 136%               |

近月偏贵，有一部分是 FOMC、CPI 和博通财报带来的，不全是 OpenAI。所有标的的 IV 都低于过去 20 日的实际波动；SNDK 的 IV 和它过去 5 日的实际波动差不多，是“波动最没吃满”的一个。

## 风险与仓位

讨论的结构是 QQQ put calendar：卖 12月11日 655 Put，买 1月15日 655 Put，以纽约时间 10:00 左右的平值为准。

- **成本：** 每组约 $960 至 $1,040，取决于开盘后近月 IV 怎么重新定价。最大亏损就是成本。
- **理论最大盈利：** 约 +80% 至 +100%，前提是 12月11日 QQQ 正好收在行权价、1月 IV 不变。
- **12月11日的盈亏平衡：** 约 ±3% 至 ±3.7%。
- **备选：** 双 calendar（650 Put 加 665 Call），盈利区间更宽，但成本约为两倍，最大收益率更低。
- **仓位：** 组数 = 单笔能接受的最大亏损 ÷ 每组成本。确认一天之内亏掉一半成本也承受得起。QQQ、SMH、NVDA 的 calendar 算作同一笔交易。

进场条件，10:00 之后三条都要满足：近月 IV 明显高于周四的约 29%（33% 以上），且和 1月 IV 的差扩大到 6 点以上；开盘跳空已经走完；行权价选平值。

退出规则：赚到 +25% 至 +30% 止盈；剩下还能赚的不到押着的钱的一半，或者倒挂已经回归，也平仓。QQQ 偏离行权价约 2.5%、亏损达到成本的 40% 至 50%、或者卖出的 put 变成明显实值，就止损。12月8日收盘前决定要不要带着仓位过 FOMC 和 CPI。两条腿永远一起平，用中间价附近的限价单。

## 复盘结论

1. **用数据验证“新闻一定推高波动”。** 先看消息出来之前 IV 是多少，再看事件日历。
2. **calendar 的本质：** 卖衰减快的近月、买衰减慢的远月。它是负 gamma、多 vega，最怕短时间内又快又大的单边移动，不怕来回震荡：先涨 2% 再跌 2%，结果和不动差不多；连续两天同一个方向各 2%，才真正伤人。
3. **最大盈利不是“近月价格 ÷ 成本”。** 而是近月到期时远月的价值减去成本。例子里近月 put 的 11.62 会全部归零，但远月在这 7 天里也损失约 1.64，所以理论最大盈利约 9.99，而不是 11.62。远月到时候的 IV 是多少，开仓时无法知道。
4. **用 put 不代表看空。** 同一行权价，put calendar 和 call calendar 的盈亏几乎一样；用 put 的额外风险是大跌后可能被提前行权。
5. **选择行权价就是在表达方向观点。** 不想猜方向，就选平值或者用双 calendar。
6. **calendar 不行权，只整组平仓。** 股价在行权价附近、利润到止盈线时平仓最划算；股价走远了，按止损规则处理，不要等它回来。
7. **不猜方向，不等于没有观点。** calendar 押的是实际波动比定价小，straddle 押的是比定价大，两者都需要 IV 与实际波动对比这类证据。没有证据的时候，空仓就是最好的仓位。

## 下次怎么做

- 先核对事实：到底报道了什么、来源是谁、是不是财报。
- 先比较隐含波动和实际波动、看事件日历，再判断波动率是贵还是便宜。
- 开盘前写好进场条件、止盈和止损规则，按最大亏损定仓位。
- 跳空开盘后头 15 到 30 分钟不交易；没看到 IV 开盘后怎么重新定价，不进场。

</div>
