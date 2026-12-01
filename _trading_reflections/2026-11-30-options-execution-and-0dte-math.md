---
title: "November 30 Options Review: Execution, Capital Bases and the Mathematics of a 0DTE Put Idea"
title_zh: 11 月 30 日期权复盘：逐笔执行、资金口径与 0DTE Put 的数学检验
date: 2026-11-30
description: Four closed trades, one open position, and a complete mathematical and empirical framework for testing an intraday put idea without mistaking gross trade ratios for account returns.
description_zh: 把四笔已平仓、一笔留仓与日内 Put 假设放在同一篇复盘中：保留逐笔记录、两种资金口径、定价数学、首达时间检验和执行边界。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

## 0. Why I Put Execution and Mathematics in One Review

For the selected November 30 trades shown here, I closed **55 contracts and realized $1,078 in gross profit**; another **five QQQ puts remained open**. That outcome deserves a record, but four profitable trades cannot tell me whether I have a repeatable edge, which contract to buy, how much to buy or when to exit.

I want to test a specific idea: find short pullbacks in an otherwise strong market and express that view with puts close to expiration. This review connects the actual record with a mathematical framework. **The trade record describes outcomes that occurred; the strategy categories are retrospective; the mathematics and historical statistics offer explanations still to be tested. None substitutes for the others.**

The purpose is not to give four profitable trades an attractive story. It is to turn the next entry, contract choice, position size, exit and stopping conditions into testable statements. The P/L decomposition asks which component made money; the martingale benchmark asks under which assumptions an exit rule cannot create a return from nothing; Kelly asks how much confidence is needed before discussing size; first-passage analysis asks what “falling faster” actually means.

This review is dated **November 30, 2026**. The intraday underlying research uses **253 complete regular trading sessions from November 20, 2025 through November 25, 2026**, excluding the reviewed trading day. Previous-session volatility and other requirements leave **250 sessions and 16,500 starting points** for first-passage analysis. There are no historical option quotes, and the research remains marked `execution_eligible=false`, meaning **this research does not yet qualify for trade execution**.

## 1. The Original Idea: Four Hypotheses, Not Four Conclusions

My research idea is to find intraday declines on broadly rising days, buy same-day-expiry puts (0DTE), hold for several to several dozen minutes, and treat **taking profit at 20%–30%** as a candidate rule. That rule needs testing; it does not mean every trade that day followed it. The record also includes a call, next-day expirations and an open position.

- **H1:** Do prices fall faster than they rise, making short-horizon puts easier to profit from?
- **H2:** Are relatively low-IV underlyings such as QQQ and GOOGL more suitable than highly volatile individual stocks? “Low IV” itself requires matching the observation time and maturity.
- **H3:** Can SPY and QQQ provide advance information about short-term moves in large constituents such as GOOGL?
- **H4:** Can volatility, the entry signal and time remaining support an appropriate exit rule, rather than a fixed profit target chosen from experience?

## 2. The Trading Day: Start With What the Record Can Establish

This covers only the trades shown, **not my whole account or year-to-date performance**. All times are **Eastern Time (ET)** and follow the order times in the supplied material; they are not independently verified timestamps for each actual match. The multiplier is **100 per contract**.

![Selected November 30 option trades: order times, gross P/L and two capital bases](/assets/img/trading-reflections/2026-11-30/options-execution-two-bases-en-v1.png)

_The previously confirmed branded trade-summary image. All figures cover the selected trades, before commissions and fees; neither percentage is an account return._

### 2.1 Entries, Exits and the Position Left Open

| Contract                | Entry: ET, quantity and price                      | Exit: ET, quantity and price               | Realized gross P/L |
| ----------------------- | -------------------------------------------------- | ------------------------------------------ | -----------------: |
| QQQ Nov 30, 654 Put     | 09:32:43 · 20 × $2.48                              | 10:14:54 · 20 × $2.66                      |              +$360 |
| GOOGL Nov 30, 290 Put   | 11:35:34 · 20 × $1.27                              | 11:45:36 · 20 × $1.46                      |              +$380 |
| NVDA Nov 30, 152.5 Call | 12:00:48 · 10 × **$0.582**                         | 12:42:01 · 5 × $0.70; 12:44:44 · 5 × $0.73 |              +$133 |
| QQQ Dec 1, 654 Put      | 13:03:02 · 5 × $2.19                               | 13:04:33 · 5 × $2.60                       |              +$205 |
| **Closed-trade total**  | **55 contracts; cumulative entry premiums $9,177** | **Proceeds $10,255**                       |        **+$1,078** |

The NVDA entry stays at three decimal places: $582 of entry cost and proceeds of $350 and $365 produce $133 of gross profit. Rounding $0.582 to $0.58 first would change the result.

**Source boundary:** I subsequently revised the first QQQ trade and the GOOGL trade to **20 contracts**; the original screenshots show 10. This retains my explicit revision without describing 20 as independently verified by the original broker screenshots. Other positions and unmatched transactions are excluded and are not forced into assumed losses.

**Open position: QQQ Dec 1, 654 Put.** Bought five contracts at $2.18 at 15:57:58 ET, for **$1,090** of entry premium. The status remains **Leave open**. **Last $2.71** is the quote recorded in the supplied material, not a refreshed quote. **No unrealized P/L is calculated, and this position contributes to none of the P/L or return ratios in this review.**

### 2.2 Holding Times and Individual Outcomes

| Trade                        | Holding time                                       | Gross profit / that trade's entry premium | Entry premium |
| ---------------------------- | -------------------------------------------------- | ----------------------------------------: | ------------: |
| QQQ 654P, same-day expiry    | 42 min 11 sec                                      |                                     +7.3% |        $4,960 |
| GOOGL 290P, same-day expiry  | 10 min 02 sec                                      |                                    +15.0% |        $2,540 |
| NVDA 152.5C, same-day expiry | First exit 41 min 13 sec; final exit 43 min 56 sec |                                    +22.9% |          $582 |
| QQQ 654P, next-day expiry    | 91 sec                                             |                                    +18.7% |        $1,095 |

All four are winners, with no losing observations. They cannot estimate a win rate, average loss or tail risk. NVDA was a call and the last two QQQ positions expire the next day, so this record cannot be called a backtest of one 0DTE put strategy.

### 2.3 Why I Retain Two Capital Bases

The four closed positions occupied successive holding windows. The selected trades' peak concurrent entry cost was **$4,960**. Cumulative entry premiums for the closed trades were **$9,177**, including repeated use of capital and excluding the $1,090 open position.

$$
\frac{1{,}078}{4{,}960}\approx21.73\%,\qquad
\frac{1{,}078}{9{,}177}\approx11.75\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the same $1,078 realized gross profit, divided by the selected trades' peak concurrent entry cost or cumulative closed-trade entry premiums.</span>
<span class="intuition-effect">Intuition: the first denominator describes peak capital tied up in these trades; the second counts every entry premium, including capital used repeatedly.</span>
<span class="intuition-limit">Limits: neither is an account return; $4,960 is neither my whole account capital nor its full peak exposure. Costs have not been deducted.</span>
</aside>

![One gross profit, two denominators: peak concurrent entry cost and cumulative entry premiums](/assets/img/trading-reflections/2026-11-30/capital-bases-explained-en.png)

The 11.75% is a premium-weighted result for these four profitable trades, **not an estimate of what a future strategy earns on an average winning trade**. I keep both ratios to make capital occupancy and cumulative turnover explicit.

### 2.4 Retrospective Categories Are Not Recorded Entry Motives

| Trade                                      | Category the original draft wanted to discuss                    | What the record establishes and what is still missing                                                                   |
| ------------------------------------------ | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| QQQ 654P, same-day expiry, about 42 min    | A small, slower pullback after the open; directional trading     | Time and outcome are known; the price path and whether this was my contemporaneous view need quotes and a journal       |
| GOOGL 290P, same-day expiry, about 10 min  | A pullback after an individual stock's rise; directional trading | Without the underlying's time-stamped path, a profitable put cannot establish a preceding rally or its exact P/L source |
| QQQ 654P, next-day expiry, 91 sec          | A fast decline; speed and magnitude                              | The holding period was short, but price, IV and spread contributions cannot yet be separated                            |
| NVDA 152.5C, same-day expiry, about 43 min | A news-driven directional trade                                  | “News-driven” is an unverified category, not a recorded entry reason of mine                                            |
| QQQ 654P, next-day expiry, left open       | Overnight holding                                                | Overnight risk is present; the position cannot use the same exit assumptions as intraday closed trades                  |

I will treat these as **retrospective labels to verify**, rather than assert that I mixed pre-existing strategies that day. The largest trade, $4,960, had the lowest return ratio; the smallest, $582, had the highest. That is an observation, **not proof of a sizing mistake**: ex-ante risk, signal strength and the loss distribution were not fully recorded.

## 3. Mathematics: Each Formula Must Answer an Execution Question

### 3.1 Where a Short-Horizon Option Trade's P/L Comes From

Let $$V$$ be the option value per share, $$S$$ the underlying price, $$t$$ calendar time, and $$\sigma_{\rm imp}$$ implied volatility. A local expansion is:

$$
dV\approx\Delta\,dS+\tfrac12\Gamma(dS)^2+\Theta\,dt+\mathcal V\,d\sigma_{\rm imp}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the underlying move, elapsed time and change in implied volatility.</span>
<span class="intuition-effect">Intuition: direction contributes Delta P/L, curvature contributes Gamma P/L, and time and IV also change the premium.</span>
<span class="intuition-limit">Limits: this is a local approximation; cross terms, jumps, quote changes and fees are incomplete. It is not an attribution of the actual trade's P/L.</span>
</aside>

Long ordinary vanilla options have positive Gamma. Long-option Theta is usually negative in familiar low-rate, no-dividend cases, but **long-put Theta is not negative for every combination of rates, dividends and moneyness**.

Under Black–Scholes with zero rates, zero dividends and local continuous moves, the PDE at fixed IV permits this part of Gamma and Theta to be combined:

$$
\tfrac12\Gamma S^2\bigl(\sigma_{\rm real}^2-\sigma_{\rm imp}^2\bigr)dt.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the local volatility that occurs and the implied volatility already priced into the premium.</span>
<span class="intuition-effect">Intuition: buying convexity resembles paying a volatility budget in advance. This component can offset time decay when realized volatility exceeds that budget.</span>
<span class="intuition-limit">Limits: direction still contributes, and jumps require full repricing. This is not the complete expected return of an arbitrary unhedged put and excludes transaction costs.</span>
</aside>

I will therefore record direction, local convexity and time, and IV changes separately. These are major model components, not an exhaustive list of real-market effects.

### 3.2 The Martingale Benchmark: What an Exit Rule Cannot Create

“Fair pricing” does not imply zero drift under the physical probability measure. I first take a benchmark with **a European option that has no intermediate payments and whose discounted value is a true martingale under pricing measure $$\mathbb Q$$**. With the additional assumptions of zero rates and no costs, it reduces to the original draft's martingale expression:

$$
\mathbb E^{\mathbb Q}[V_t\mid\mathcal F_s]=V_s,\qquad s<t,
\qquad\mathbb E^{\mathbb Q}[V_\tau]=V_0\quad\text{(when optional-stopping conditions hold)}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: a zero-rate, costless pricing benchmark and the same current information.</span>
<span class="intuition-effect">Intuition: within this benchmark, merely choosing a different exit button does not automatically create an additional average return.</span>
<span class="intuition-limit">Limits: actual trading uses P, which need not equal Q. Interest requires discounting, and fees and bid–ask spreads cannot be omitted.</span>
</aside>

Optional stopping requires a true martingale and the corresponding integrability conditions; it is used here only with a bounded holding horizon and the applicable conditions. Actual American-style ETF and stock options also carry an early-exercise right. Their discounted values are generally Snell envelopes/supermartingales, so this equality cannot simply be applied to them. The result gives equal expectations only within the stated benchmark, not a claim that exit rules cannot change the sign of an edge in any market or under any signal. Real signals, risk premia, executable quotes, time-varying opportunities and exit costs can give different rules different physical expected returns. Exit rules also change tails, drawdowns, capital turnover and utility.

### 3.3 Break-Even Win Rates and Kelly Sizing

Let the win probability be $$p$$, with $$q=1-p$$. A win earns $$b$$ times the amount invested and a loss loses $$a$$ times that amount, both measured consistently after the same costs. The break-even win rate is:

$$
p^*=\frac{a}{a+b}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the size of a winning result and the size of a losing result.</span>
<span class="intuition-effect">Intuition: small wins and large losses demand a high win rate; counting today's winners is not enough.</span>
<span class="intuition-limit">Limits: actual P/L is not two fixed numbers. The following is sensitivity analysis for a two-point model, not a measured strategy win rate.</span>
</aside>

| Assumed winning return b | Assumed losing fraction a | Break-even win rate |
| ------------------------ | ------------------------- | ------------------: |
| 11.75%                   | 50%                       |               81.0% |
| 11.75%                   | 100%                      |               89.5% |
| 25%                      | 50%                       |               66.7% |
| 25%                      | 100%                      |               80.0% |

The first row borrows that day's weighted 11.75% only as a scenario parameter. It is not a statistical estimate of the population's average winning return.

For a fraction $$f$$ of the account invested, expected log growth per trade in the two-point model is:

$$
g(f)=p\ln(1+fb)+q\ln(1-fa),\qquad
f^*=\frac{pb-qa}{ab}=\frac p a-\frac q b.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: win probability, outcome sizes and the fraction of the account committed each time.</span>
<span class="intuition-effect">Intuition: even with the same trading edge, excessive size can reduce compound growth.</span>
<span class="intuition-limit">Limits: this is an exact interior solution for two fixed outcomes with known probabilities, requiring 1−fa&gt;0. Long-only sizing also needs nonnegativity, a risk budget and other constraints.</span>
</aside>

The numerator is $$\mu=pb-qa$$. Only at zero edge do the second moment and variance both equal $$ab$$. The link to “mean divided by variance” is a near-zero-edge, small-bet expansion:

$$
\mu=0\Longrightarrow\operatorname{Var}(R)=\mathbb E[R^2]=ab,
\qquad f^*\approx\frac{\mu}{\sigma_R^2},
\qquad G_N\approx N\frac{\mu^2}{2\sigma_R^2}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: after-cost mean, volatility and trade count N over a comparable period.</span>
<span class="intuition-effect">Intuition: a compounding objective cares about how much each trade earns, how unstable the outcomes are and how often the opportunity can repeat.</span>
<span class="intuition-limit">Limits: the last two expressions assume small bets, an edge near zero and repeatable, approximately independent and stationary opportunities. They are not a universal ranking formula for exit rules.</span>
</aside>

With a 20% win and a 30% loss, a truly known 65% win rate gives an exact two-point Kelly fraction of about **41.7%**; at 60% it becomes zero. That sensitivity is precisely why an estimated win rate cannot be treated as known. With 100 trades and a 65% win rate, the binomial standard error is about **4.77 percentage points**. “±5 percentage points” is roughly one standard error; a usual normal-approximation 95% interval is about **±9.35 percentage points**, not ±5.

### 3.4 Skew Premium in a Short Round Trip

Static put skew and the way IV moves when the underlying falls are related but distinct. If maturity, relative strike, the IV surface and liquidity are approximately unchanged between entry and exit, part of a static skew premium may offset over a round trip. **This is only a local estimate.** The surface moves, relative moneyness changes and skew can steepen or flatten; the extra premium paid on entry cannot be assumed to return in full.

The original draft estimated the following orders of magnitude for a QQQ ATM 0DTE held for ten minutes: Theta decay of **2%–3%** of premium, roughly **0.5%** of additional skew-related decay, a **0.4%–0.8%** spread, and random underlying moves producing option-price changes of **±20%–35%**. I retain these as **rough estimates to check against option snapshots**. Without an entry time, quotes and a volatility model, ±20%–35% is not a statistical confidence interval, and none of these figures is the actual cost of that day's trades.

With parameters locally fixed, some time decay can be approximated over a small holding interval. A spread is not charged by the minute, and IV and directional P/L do not generally scale linearly with time. “Shorter holding can reduce some exposures” is worth testing; “skew is not a major cost” has not been established by this dataset.

### 3.5 How to Measure “Falling Faster Than Rising”

First split squared returns by direction:

$$
RV=\sum_i r_i^2,\qquad
RS^-=\sum_i r_i^2\mathbf1\{r_i<0\},\qquad
D=\frac{RS^-}{RV}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: squared positive and negative returns measured over the same interval.</span>
<span class="intuition-effect">Intuition: D above one-half means declines contributed more squared variation.</span>
<span class="intuition-limit">Limits: D=0.5 balances this contribution; it does not establish a symmetric distribution or equally fast upward and downward paths.</span>
</aside>

Jumps are assessed with a Lee–Mykland-type test and an intraday volatility adjustment following the approach of Boudt–Croux–Laurent. I first retain the original draft's raw-return bipower expression:

$$
\widehat v_i^{\rm raw}=
\frac1{K-2}\sum_{j=i-K+2}^{i-1}|r_j||r_{j-1}|.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: products of adjacent absolute returns, over a window K=270 bars.</span>
<span class="intuition-effect">Intuition: adjacent products provide a local volatility scale relatively robust to an isolated large jump.</span>
<span class="intuition-limit">Limits: this expression is not multiplied by π/2 and is not directly the true variance. With intraday seasonality, the actual script first standardizes returns.</span>
</aside>

The script first standardizes returns using a robust minute-of-day factor $$f_i$$, then calculates the local product average, so that naturally high opening volatility is not all classified as news jumps:

$$
x_i=\frac{r_i}{f_i},\qquad
\widehat v_i=\frac1{K-2}\sum_{j=i-K+2}^{i-1}|x_j||x_{j-1}|,
\qquad L_i=\frac{x_i}{\sqrt{\widehat v_i}}
=\frac{r_i}{f_i\sqrt{\widehat v_i}}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the current minute's return, that time of day's typical volatility pattern and the preceding local scale.</span>
<span class="intuition-effect">Intuition: the same move can be unusual at midday and ordinary near the open.</span>
<span class="intuition-limit">Limits: f is normalized to mean square 1. This exploratory script estimates the pattern over the full sample; it is not a fully out-of-sample real-time detector.</span>
</aside>

Writing $$c=\sqrt{2/\pi}$$, the script's extreme-value normalization is:

$$
C_n=\frac{\sqrt{2\ln n}}c-
\frac{\ln\pi+\ln\ln n}{2c\sqrt{2\ln n}},\quad
S_n=\frac1{c\sqrt{2\ln n}},\quad
\frac{\max_i|L_i|-C_n}{S_n}\ \Rightarrow\ G,
\quad \Pr(G\le z)=e^{-e^{-z}}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: n=390 testing locations in a session and the center and scale of the largest abnormal observation.</span>
<span class="intuition-effect">Intuition: repeated observation naturally produces a larger maximum; the threshold must account for those repeated looks.</span>
<span class="intuition-limit">Limits: Gumbel is an asymptotic benchmark after suitable normalization. It does not say that the raw maximum |L| follows that distribution directly in a finite sample.</span>
</aside>

At 1% intraday significance, the script's statistic threshold is about **5.47**. Multiplying by $$c$$ gives the report's approximately **4.36 local standard deviations**—about 4.4 in the verbal summary. The bipower scale without $$\pi/2$$ goes with that constant and cannot be mixed with another normalization. High-frequency noise, minute-close sampling and concatenation across sessions can still affect detection.

### 3.6 Expressing Asymmetry With a Lévy Process

The CGMY model has Lévy density:

$$
\nu(x)=
\begin{cases}
C e^{-G|x|}|x|^{-1-Y},&x<0,\\
C e^{-Mx}x^{-1-Y},&x>0.
\end{cases}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: jump activity C, small-jump shape Y, and left- and right-tail decay G and M.</span>
<span class="intuition-effect">Intuition: the two tails can have different thickness. With the other model conditions fixed, G&lt;M means the negative-jump tail decays more slowly.</span>
<span class="intuition-limit">Limits: parameters must satisfy the Lévy-measure conditions, such as C&gt;0, G,M&gt;0 and Y&lt;2. A heavier negative tail is not itself proof of faster actual declines.</span>
</aside>

Exponential tempering makes the large-jump tails thinner than those of a pure stable process and permits finite polynomial moments under valid parameters. Existence of the process does not automatically provide every exponential moment needed. The price and pricing restriction must identify the probability measure:

$$
S_t=S_0e^{X_t},\qquad
\mathbb E^{\mathbb Q}[e^{X_t}]=e^{(r-q)t}
\quad\text{(with the required exponential moment and drift compensation)}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the log-return process, pricing interest rate r and dividend yield q.</span>
<span class="intuition-effect">Intuition: a jump model used to price options needs its drift adjusted to satisfy the no-arbitrage restriction.</span>
<span class="intuition-limit">Limits: M&gt;1 is a common sufficient condition. Parameters under physical measure P cannot simply be used as option-pricing parameters under Q.</span>
</aside>

A pure Lévy process's stationary independent increments cannot capture volatility clustering. I retain a time change as one extension:

$$
X_t\longmapsto X_{T(t)},\qquad
T(t)=\int_0^t a_u\,du,\qquad a_u\ge0.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: a nonnegative activity rate a that varies with the time of day and market state.</span>
<span class="intuition-effect">Intuition: let the model's market clock run faster in volatile periods and slower in quiet ones.</span>
<span class="intuition-limit">Limits: matching variance requires a variance-scale clock rate—the square of a seasonal amplitude—not multiplication by raw volatility. Dependence and martingale conditions need separate checks.</span>
</aside>

### 3.7 Writing the Exit as an Optimal-Stopping Problem

Let $$t$$ explicitly denote **calendar time**, and $$T$$ expiry or a mandatory liquidation time. $$Z_t$$ contains the underlying, volatility, beliefs about the signal and the necessary quote state. I use $$U$$ for the decision value of continuing or selling, separate from the market option price $$V$$. A discretized one-step comparison is:

$$
U(t,Z_t)=\max\left\{
V_t^{\rm bid}-c_{\rm sell},\quad
\mathbb E^{\mathbb P}\!\left[e^{-r\Delta t}U(t+\Delta t,Z_{t+\Delta t})
-c_{\rm hold}\mid\mathcal F_t\right]\right\},\qquad t<T.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: what I can actually receive by selling now, and the possible outcomes and costs of waiting.</span>
<span class="intuition-effect">Intuition: compare cashing out with continuing at each step; the exit boundary moves with time and the signal.</span>
<span class="intuition-limit">Limits: this requires a physical-probability model and an explicit terminal settlement rule. Without an estimated transition distribution, there is no solved optimal boundary.</span>
</aside>

The original draft called t remaining time but then advanced it by t+dt. Here it is calendar time to avoid that reversal. The terminal condition must distinguish an expiry payoff, actual settlement and a forced sale before expiry; these are not always equivalent.

Rodosthenous and Zhang's Omega-clock structure is worth studying. It increases a state-dependent discounting cost in adverse states. Under particular spectrally negative Lévy, infinite-horizon asset-sale models, stop-loss or trailing-stop rules can become part of an optimum. It does not directly determine a boundary for my finite-horizon 0DTE put. The signal, option convexity, costs and quote state need a separate model and typically numerical solution. A paper's title does not replace that work.

### 3.8 What Each Mathematical Step Assumes and How to Complete It

| Section                     | Core assumptions                                                        | Real-world gap                                                   | How I would address it                                             |
| --------------------------- | ----------------------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------ |
| 3.1 Local P/L decomposition | Small continuous changes and a differentiable price function            | Jumps, cross terms, near-expiry nonlinearity and quote frictions | Add cross terms and reprice fully across jumps                     |
| 3.2 Martingale benchmark    | Discounted Q prices; the simple form also needs zero rates and no costs | P≠Q; actual entry at ask and exit at bid                         | Compare executable net proceeds under a physical model             |
| 3.3 Two-point Kelly         | Known probabilities, two fixed outcomes and log utility                 | Parameter error, correlated trades, continuous P/L and gaps      | A general distribution, risk constraints and parameter uncertainty |
| 3.5 Asymmetry               | Fixed-interval statistics describe some variation                       | Path order and speed remain unmeasured                           | First-passage times, two-sided barriers and sampling limitations   |
| 3.6 Lévy                    | Stationary independent increments                                       | Volatility clustering, intraday seasonality and clustered jumps  | Variance clocks or self-excitation; recheck pricing restrictions   |
| 3.7 Optimal stopping        | Known transition distribution and signal drift                          | Beliefs change while holding                                     | Include beliefs and quote states in the state space                |

**Executable prices and general Kelly.** Both supplementary expressions from the original draft remain, with costs and measures made explicit. Here $$C_\tau$$ is the present value of costs at entry:

$$
\mathbb E^{\mathbb P}[e^{-r\tau}V_\tau^{\rm bid}]
-V_0^{\rm ask}-\mathbb E^{\mathbb P}[C_\tau],
\qquad
\max_{f\in\mathcal A}\mathbb E^{\mathbb P}[\ln(1+fR)].
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: entry ask, exit bid, complete costs and the physical P/L distribution.</span>
<span class="intuition-effect">Intuition: profitability and size should be discussed using net outcomes that can actually be executed.</span>
<span class="intuition-limit">Limits: feasible set A must constrain ruin, concentration and correlated exposures. Only the costless, zero-rate case reduces to the original simple form.</span>
</aside>

**Cross terms and Vanna.** The original draft's second-order extension is:

$$
dV\approx\cdots+\operatorname{Vanna}\,dS\,d\sigma_{\rm imp}
+\tfrac12\operatorname{Volga}(d\sigma_{\rm imp})^2,
\qquad\operatorname{Vanna}=\frac{\partial\Delta}{\partial\sigma}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: price and IV moving simultaneously, rather than one at a time.</span>
<span class="intuition-effect">Intuition: the same Delta exposure changes with IV, creating a cross effect between the two changes.</span>
<span class="intuition-limit">Limits: rising IV first produces a first-order Vega contribution. Not every extra gain is Vanna, and it is not exclusive to OTM puts.</span>
</aside>

Under the same Black–Scholes parameters, call and put Vanna are equal:

$$
\operatorname{Vanna}
=-e^{-q\tau}\phi(d_1)\frac{d_2}{\sigma},
\qquad d_1=\frac{\ln(S/K)+(r-q+\tfrac12\sigma^2)\tau}{\sigma\sqrt\tau},
\qquad d_2=d_1-\sigma\sqrt\tau.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: moneyness, maturity, rates, dividends and IV.</span>
<span class="intuition-effect">Intuition: d2 determines Vanna's sign. With price and IV negatively correlated, the cross term can add or subtract.</span>
<span class="intuition-limit">Limits: “all OTM puts have negative Vanna and ATM Vanna is zero” is not a valid simplification. ATM Vanna is generally not exactly zero, and all ordinary long vanilla options have positive model Vega.</span>
</aside>

The original covariance expression for the cross contribution also remains. With coefficients locally fixed, continuous changes and higher-order drift products neglected, it can be written:

$$
\mathbb E[\operatorname{Vanna}\,dS\,d\sigma_{\rm imp}]
\approx\operatorname{Vanna}\,\operatorname{Cov}(dS,d\sigma_{\rm imp}).
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the direction of joint underlying and IV changes over the same short interval.</span>
<span class="intuition-effect">Intuition: with negative covariance, a state with negative Vanna can receive a positive local cross contribution.</span>
<span class="intuition-limit">Limits: put/call type or moneyness alone does not determine Vanna's sign. This component also excludes first-order Vega and repricing across jumps.</span>
</aside>

**How many observations?** The original approximate precision calculation and the extension for statistical power are:

$$
n_{\rm precision}\approx\left(\frac{1.96\,\sigma_R}{\mu}\right)^2,
\qquad
n_{\rm power}\approx
\left(\frac{(z_{0.975}+z_{0.8})\sigma_R}{\mu}\right)^2.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: expected edge, per-trade noise, desired precision and detection probability.</span>
<span class="intuition-effect">Intuition: when noise greatly exceeds the edge, a few profitable observations cannot easily separate skill from chance.</span>
<span class="intuition-limit">Limits: this is independent-sample planning under a normal approximation, not automatic validity after 370 trades. Multiple testing, heavy tails and dependence change the information required.</span>
</aside>

Keeping the hypothetical 20% win, 30% loss and 65% win rate gives a mean of 2.5%. The original used the near-zero-edge $$\sqrt{ab}\approx24.5\%$$ as a standard deviation, giving about **370 observations for precision and 750 for approximately 80% power**. The exact two-point standard deviation is **23.85%**, giving about **350 and 714 observations**. The difference is the variance approximation, not two conflicting hard thresholds. Overlapping holdings, same-day dependence and nonstationarity further reduce effective sample size.

**Speed requires a path.** For log price $$Y$$, define the two one-sided first-passage times:

$$
\tau_\pm(x)=\inf\{u>0:\ \pm(Y_{t+u}-Y_t)\ge x\}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: one starting point, equally distant upper and lower barriers, and the price path observed over time.</span>
<span class="intuition-effect">Intuition: ask not only where the price ends, but which side it reaches first, how long it takes and whether it gets there within a short horizon.</span>
<span class="intuition-limit">Limits: minute closes miss intraminute touches. One-sided reach events are not mutually exclusive and do not directly define a take-profit/stop-loss strategy.</span>
</aside>

An increasing downside squared-variation share at longer intervals suggests investigating path structure. It does not by itself establish that declines occur in consecutive bars. First-passage analysis is closer to the original question but remains limited by sampling.

**Clustered jumps.** The original Hawkes intensity remains a model to estimate:

$$
\lambda_t=\lambda_0+\sum_{t_i<t}\alpha e^{-\beta(t-t_i)},
\qquad\lambda_0>0,\ \alpha\ge0,\ \beta>0.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: past jump times and their influence on subsequent event intensity.</span>
<span class="intuition-effect">Intuition: after a jump, the chance of another can temporarily rise and then recede.</span>
<span class="intuition-limit">Limits: a stationary univariate case usually also requires α/β&lt;1. Stronger downward self-excitation is clustering evidence, not identification of forced liquidation or stop-loss cascades.</span>
</aside>

Upward and downward events can have separate intensities and excite one another. That estimation has not been completed here.

**Exiting with unknown drift.** I can treat signal validity as a hidden state, begin with prior $$\pi_0$$ and update $$\pi_t$$ using observation likelihoods. In a particular model, a price that persistently fails to move as expected can weaken the belief, making a time stop part of an optimal rule. Belief does not decline monotonically on every path. Ekström and Lu's two-drift asset-sale model shows that such boundaries can be solved; it does not establish the same result for my option. The joint transitions of signal, volatility and option value need separate estimation.

## 4. Which Contract Expresses the View I Actually Have Confidence In?

### 4.1 Two Asymmetries, Both With a Price

| Object of interest        | Source                                                                               | Costs and conditions that remain                                                                                           |
| ------------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| Convex payoff shape       | As a put becomes more ITM, its absolute Delta generally rises; calls are also convex | Premium and time value. Gamma–Theta cancellation requires the simplified local conditions in 3.1, not every complete trade |
| Downside-tail probability | The underlying's physical path and state; see Section 5                              | Downside insurance may already be expensive. This study provides weak, in-sample tail evidence, not a universal law        |

A sudden large put gain can combine direction, convexity, Vega and cross terms. An entry opportunity requires comparing **the conditional physical distribution, the prices already embedded in the option and costs**. Underpriced downside tails are one possible source of edge, not the only one. Directional drift, IV changes and exit execution also affect expected return.

### 4.2 ITM, ATM and OTM: Which Exposures Am I Taking?

| Moneyness | Price components                 | Common expression of a short-term view                                    | Time decay / premium                                   |
| --------- | -------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------ |
| ITM       | Intrinsic value plus time value  | Usually more directional, while retaining volatility and expiry risks     | Often lower, not guaranteed                            |
| ATM       | Approximately all time value     | Delta, Gamma and Theta all matter; standard BS Gamma is often high nearby | Often intermediate, depending on parameters            |
| OTM       | All time value and often cheaper | Greater dependence on magnitude, speed and surface changes                | Often higher; the spread can also be a larger fraction |

“ATM is half direction and half volatility” was an intuition in the original draft, not a mathematical 50/50 identity. “Only OTM puts benefit from rising IV” is also false. An ITM put is not equivalent to a short stock position, and an OTM put does not require a crash to be profitable. I need the full outcome under a specified path and actual quotes.

### 4.3 Illustrative Repricing: One Target, Different Arrival Times

Both original BS tables are preserved in Appendix A. Here I give an explicitly reproducible version, avoiding different time conventions hidden behind the same stated 1.4% volatility.

Assume **S=659, 390 minutes initially remaining, a 1.4% standard deviation over the full remaining session, r=q=0 and constant annualized IV**. The first four moves below are repriced **after 10 minutes**; the final column is repriced **after 30 minutes**. Skew, IV changes, spreads, commissions and early exercise are excluded. This is a European BS illustration, not that day's executable quotes for American-style ETF or stock options.

$$
w(u)=0.014\sqrt{\frac{390-u}{390}},\qquad
P(S,K,u)=K\Phi(-d_2)-S\Phi(-d_1),\quad
d_1=\frac{\ln(S/K)}{w(u)}+\frac{w(u)}2,\quad d_2=d_1-w(u).
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: the same initial spot, contract and volatility budget, plus elapsed trading minutes u.</span>
<span class="intuition-effect">Intuition: reaching the same target earlier generally leaves more time value; reaching it later can produce a different result.</span>
<span class="intuition-limit">Limits: shrinking the volatility budget by the square root of time is an assumption of this illustration. Real opening, midday and closing volatility is not uniform; these are not live quotes.</span>
</aside>

| K   | Initial price |  Delta | Down 0.15% after 10 min | Down 0.30% | Down 0.60% | Up 0.30% | Flat after 30 min |
| --- | ------------: | -----: | ----------------------: | ---------: | ---------: | -------: | ----------------: |
| 663 |        $6.031 | -0.665 |                  +10.5% |     +22.4% |     +47.8% |   -21.2% |             -2.2% |
| 659 |        $3.681 | -0.497 |                  +12.6% |     +27.7% |     +61.3% |   -25.7% |             -3.9% |
| 657 |        $2.761 | -0.411 |                  +13.8% |     +30.8% |     +69.4% |   -28.1% |             -5.1% |
| 654 |        $1.696 | -0.291 |                  +15.5% |     +35.7% |     +83.3% |   -31.9% |             -7.3% |
| 650 |        $0.790 | -0.161 |                  +17.8% |     +43.0% |    +105.6% |   -37.2% |            -11.0% |

A cheaper premium often turns the same dollar change into a larger percentage move. An adverse move, time decay and the spread can simultaneously occupy a larger fraction. **A larger percentage is not automatically a better risk–return trade-off.**

Next hold the underlying's destination at **650** and change only the arrival time. Returns are gross relative to the initial premium; dollar P/L per contract uses the multiplier 100:

| Arrival at 650 |            659 put |            654 put |
| -------------- | -----------------: | -----------------: |
| 10 min         | +165.2% / $+608.00 | +250.4% / $+424.68 |
| 120 min        | +156.6% / $+576.45 | +220.8% / $+374.45 |
| 240 min        | +148.3% / $+545.66 | +183.0% / $+310.36 |
| Close          | +144.5% / $+531.94 | +135.8% / $+230.38 |

These tables only illustrate how path, arrival time and strike interact; they do not establish which contract to choose. The original starting prices were $3.66 for 659P and $1.68 for 654P. Using an explicit 390 minutes and 1.4000% gives approximately $3.681 and $1.696. The appendix preserves the original numbers and the revision record identifies the difference, without silently presenting either as actual fills.

### 4.4 Contract, Target and Size Must Be Tested Together

| Question                   | A: Small-pullback hypothesis                                                                 | B: Fast-decline hypothesis                                                             |
| -------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| View                       | A modest pullback may occur                                                                  | A material decline may occur very quickly                                              |
| Original research scenario | 0.15%–0.30%, over several to several dozen minutes                                           | 0.3%–0.6% within 5 minutes                                                             |
| Candidate expression       | Slightly ITM/ATM, or a put spread                                                            | ATM/OTM, still comparing actual quotes                                                 |
| Possible outcome shape     | Frequent small outcomes; the loss tail needs measurement                                     | May rely on a few large outcomes, without assuming most trades must lose               |
| Exit question              | A small target may fit, but needs after-cost testing                                         | A small target may truncate upside or control drawdown; replay the full paths          |
| Sizing question            | Estimated risk and a shared budget, not a larger size merely because it is called a pullback | Stress jumps, total premium loss and estimation error; do not mechanically apply Kelly |
| Required test              | Conditional directional drift and net expectation after the signal                           | Whether conditional crash probability and the net option-outcome distribution improve  |

A verbal scenario mentioned “considering the 654 put with the underlying around 659,” approximately **0.76% OTM**. It is not an entry state independently reconstructed from that day's tick-level underlying quotes. It cannot establish a mismatch in my actual motive.

Stop orders can be crossed by gaps. For a simple purchased option kept as a long option, the premium is the principal bound on the contract loss, with fees added. Underlying positions formed by exercise at expiry, other positions and financing risk need separate management; a spread also requires handling assignment of its short leg. **Size is one important control, not the only reliable one**: liquidity, expiry handling, a shared risk budget and exit arrangements also matter.

## 5. The First Tests: Tail Clues, Not Proof of an Option Edge

**Sample and method.** The data are moomoo one-minute, unadjusted, regular-session QQQ and SPY bars: 253 complete sessions with two half-days excluded, observing minute-close paths only. Intervals use 2,000 percentile-bootstrap replications, generally by day and by event for trigger-event analyses. First-passage analysis explicitly resamples **250 whole effective sessions**, preserving dependence among intraday starting points. Dependence across adjacent sessions and multiple comparisons are not fully resolved.

### 5.1 Squared Variation, Jumps and the Open

| Interval | QQQ downside squared-variation share | 95% interval | SPY share | 95% interval |
| -------- | -----------------------------------: | ------------ | --------: | ------------ |
| 1 min    |                                0.500 | 0.490–0.510  |     0.497 | 0.486–0.508  |
| 5 min    |                                0.517 | 0.494–0.539  |     0.516 | 0.492–0.540  |
| 15 min   |                                0.531 | 0.494–0.568  |     0.523 | 0.481–0.563  |
| 30 min   |                                0.562 | 0.506–0.614  |     0.556 | 0.502–0.607  |

There is no clear downside squared-variation advantage at one minute. The weak in-sample difference at 30 minutes does not directly mean faster declines or net put profits.

- QQQ's average daily largest one-minute up move was **21.7bp**, versus an absolute down move of **20.5bp**. The interval for down minus up was approximately **−2.3 to −0.1bp**. This does not support “large declines are always stronger than large rises.”
- With intraday seasonality adjusted, QQQ had **261** detected jumps, 125 up and 136 down; SPY had **315**, 154 up and 161 down. A directional count difference was not clearly supported. Mean absolute up/down sizes were **23.4/18.7bp** for QQQ and **17.4/14.4bp** for SPY.
- QQQ's mean underlying returns 5, 15 and 30 minutes after a downward jump were **+1.6, +2.3 and +2.4bp**: small rebounds, not a retrospective rule to trade every jump in reverse.
- Without the seasonality adjustment, QQQ had **743** detections, **501** in the first half-hour. This suggests a time-of-day scale mismatch; it does not independently establish every detection as a false jump.
- QQQ was negative about **56% and 55%** of the time one and three minutes after the open, with medians of **−1.3 and −2.3bp**. Both mean intervals crossed zero. Average maximum pullback and upward excursion in the first half-hour were **33.5bp and 30.5bp**. That is not a sufficiently stable bias to establish a strategy on its own.

### 5.2 Pullbacks From Intraday Highs: No Confirmed Continuation Downward

The fixed trigger is the first drawdown from an intraday high made within the preceding 30 minutes that reaches “previous-session realized volatility × c,” occurring 5–330 minutes after the open. The “strong-market” version below only requires the price to exceed the open at the trigger; it does not use the future close to classify a rising day. The figures are **underlying excess returns** relative to the same-minute benchmark; a put buyer would want them negative.

| c    | Strong-market events | 5-min excess bp (95% interval) | 15 min           | 30 min           |
| ---- | -------------------: | ------------------------------ | ---------------- | ---------------- |
| 0.15 |                  196 | +2.9 (0.5, 5.4)                | +4.3 (0.2, 8.2)  | +3.4 (−2.8, 9.3) |
| 0.25 |                  166 | −1.5 (−3.7, 0.6)               | +0.3 (−3.8, 4.2) | −0.2 (−5.7, 5.3) |
| 0.40 |                   92 | +1.2 (−1.9, 4.3)               | +0.8 (−3.7, 5.0) | −0.5 (−6.9, 5.6) |

These fixed versions do not provide robust evidence of downward continuation. The rebound after the smallest pullback appeared in only one version; several versions and horizons were examined, so this is not a confirmed regularity. Nor can fixed triggers invalidate personal entry timing that has not been recorded.

The underlying return standard deviation after a trigger was about **17bp over five minutes** and **28bp over 15 minutes**. The original draft roughly mapped that day's 7%–23% option returns to a **6–20bp** QQQ move. That is only an order-of-magnitude estimate depending on Delta and the option price. Without contemporaneous Greeks, it cannot reconstruct the actual underlying path.

### 5.3 First-Passage Times: Slightly More Large Short-Horizon Downside Reaches

On each effective session, starting points occur every five minutes from 5 to 330 minutes after the open. Barriers are 0.1, 0.2 and 0.3 times the previous complete session's realized volatility, approximately **9, 19 and 28bp**. The total is **250 sessions and 16,500 starting points**. The following are one-sided reach probabilities, not mutually exclusive win rates for reaching the lower barrier first.

| Barrier    | Horizon | Downward reach | Upward reach | Down minus up, percentage points (day-bootstrap 95% interval) |
| ---------- | ------- | -------------: | -----------: | ------------------------------------------------------------- |
| About 9bp  | 5 min   |          22.0% |        21.4% | +0.6 (−0.3, 1.6)                                              |
| About 9bp  | 15 min  |          43.0% |        42.5% | +0.5 (−1.4, 2.4)                                              |
| About 19bp | 5 min   |           6.7% |         6.0% | +0.7 (0.2, 1.2)                                               |
| About 19bp | 15 min  |          20.8% |        19.7% | +1.0 (−0.3, 2.5)                                              |
| About 28bp | 5 min   |      **2.33%** |    **1.76%** | **+0.58 (0.27, 0.91)**                                        |
| About 28bp | 15 min  |          10.4% |         9.0% | +1.4 (0.4, 2.4)                                               |
| About 28bp | 30 min  |          19.8% |        17.8% | +2.0 (0.1, 3.9)                                               |

![Five-minute one-sided QQQ reach probabilities for three barriers: tail clues and statistical limits](/assets/img/trading-reflections/2026-11-30/first-passage-tails-en.png)

The unrounded probabilities for the large barrier over five minutes are **2.333333% and 1.757576%**, a difference of **0.575758 percentage points**. The original rounded display was 2.3%, 1.8% and a 0.6-point difference, calculated from the underlying values rather than subtraction of the displayed rounded values. Retaining another decimal makes that clearer.

For the two-sided question of which barrier is reached first, lower-first shares for the three barriers are approximately **51.1%, 51.5% and 52.4%**, with intervals all containing 50%. Mean lower-first versus upper-first arrival-time differences are approximately **0–2 minutes**, with intervals containing zero. Slightly more large, short-horizon one-sided negative-tail reaches is a different proposition from universally faster declines.

Restricting starting prices to above the open gives approximately **1.6% versus 1.1%** for the large barrier over five minutes. The research examined three barriers × three horizons × two conditions × two highly correlated underlyings, with overlapping windows. The same directional finding is not two independent confirmations and requires out-of-sample testing.

### 5.4 The Other Hypotheses and Numbers That Cannot Be Multiplied Directly

QQQ and SPY's contemporaneous one-minute return correlation was about **0.927**. Correlations at leads and lags of 1–3 minutes were within approximately **±0.007**. This has not shown a tradable lead, and there is no GOOGL data: **H3 has not been tested**.

**H2** requires comparing the IV paid, the future conditional distribution and costs, rather than selecting an underlying with a lower absolute IV. **H4** needs a specified signal, state, time and objective. A single volatility number does not justify a universal fixed take-profit level.

I retain the original tail-contribution calculation as an example of why the other scenarios must be included:

$$
\begin{aligned}
2.3\%\times40\%-1.8\%\times33\%&=+0.326\%\approx+0.33\%,\\
2.333333\%\times40\%-1.757576\%\times33\%&\approx+0.353333\%\approx+0.35\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">Inputs: rough frequencies for two tails multiplied by assumed option gains and losses.</span>
<span class="intuition-effect">Intuition: even if the downside tail occurs slightly more often, its frequency-weighted contribution can be small.</span>
<span class="intuition-limit">Limits: one-sided events can overlap, and returns and times are not matched outcomes of an actual strategy. Other paths, IV and costs are omitted; this is neither a full expectation nor proof of an edge.</span>
</aside>

The original approximately +0.35% requires the unrounded frequencies. The displayed 2.3% and 1.8% instead give about +0.33%. The original five-minute Theta estimates—approximately 0.8% in the morning and 4% in the final hour—are also rough and parameter-dependent. They cannot simply be appended to these two partial event contributions to prove that unconditional buying must gain or lose. That requires a replay of the same contract and start, all paths and executable quotes.

## 6. The Judgments I Am Prepared to Retain

- **Narrow H1.** Ordinary one-minute variation shows no clear downside advantage; larger short-horizon tails offer in-sample clues. That is not a universal speed law or a net put-return advantage.
- **Do not conflate convexity and tails.** A large decline can produce a large put gain, but Gamma does not rise indefinitely as a put becomes more ITM; it is often high near ATM. A tail payoff is not the same as maximum tail Gamma.
- **Reframe H2, leave H3 open and condition H4.** Whether IV is cheap depends on the price paid and what follows; an ETF lead over a constituent has not been tested; exits depend jointly on the signal, maturity, execution and objective.
- **Ten minutes is not free.** Shorter holding can reduce some time exposure while increasing turnover costs. The current evidence cannot establish that skew is unimportant.
- **The missing ingredient is a forward-looking record.** Whether the conditional distribution improves after entry needs my contemporaneous reasoning and quotes, not a story inferred from four winners. Size and profit targets belong in the same test; the largest trade's lower return ratio alone cannot establish a mistake.

## 7. From an Idea to an Executable Strategy

### 7.1 Fill In Six Fields First

| Field               | What needs to be explicit                                                 | What can currently be established                                                           |
| ------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Trade category      | Define pullback, fast decline, news and overnight separately              | Only retrospective candidate labels exist; actual motives were not fully recorded           |
| Entry conditions    | A programmable statement and its contemporaneous information requirements | The original draft proposes a direction, not a validated rule                               |
| Contract            | Expiry, strike, relative moneyness and liquidity                          | Contracts are known; matching them to the view requires the contemporaneous path and quotes |
| Size                | Per-trade budget, correlated exposure and account constraints             | Selected premiums are known; the complete account and ex-ante budget are not                |
| Exit                | Profit target, loss stop, time stop and expiry handling                   | 20%–30% is a candidate, not an established optimum or a rule uniformly followed that day    |
| Stopping conditions | Daily budget, consecutive losses and prohibited states                    | This material does not establish explicit rules that were already executed                  |

### 7.2 Which Data Would Determine Each Choice?

| Question                              | Data                                                              | Method                                                                         | Passing criterion                                                                                         |
| ------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| Is a decline more likely after entry? | Contemporaneous reasons and underlying/option paths               | Compare subsequent 1/5/10/30-minute outcomes with the same-state benchmark     | For a put, negative conditional underlying drift or positive net strategy return; do not reverse the sign |
| Which contract?                       | Complete logs, actual movement and elapsed time, option snapshots | Replay candidate strikes and expiries at the same entry                        | Repeatable improvement after costs, liquidity and risk constraints, not an ITM/OTM label                  |
| How much?                             | P/L distribution, account and shared exposures                    | General Kelly as a reference, with uncertainty, dependence and stress cases    | Do not mechanically use formula size with unstable parameters; 370 is not a pass                          |
| When to exit?                         | The full executable option-quote path after each entry            | Split training/validation by date or event; replay profit, loss and time rules | Out-of-sample net results and constrained utility, not mechanically maximizing approximate G              |
| Dynamic exit boundary?                | Signal, option, quotes and volatility state                       | Bayesian updating and dynamic programming                                      | Specify the model and terminal condition; interpret the boundary after validation                         |
| What is an IV change worth?           | Synchronized underlying and surface snapshots                     | Full Greek/repricing attribution and robust regression                         | A residual is not pure Vanna; control for Vega, Theta, cross terms and quote error                        |
| Do ETFs lead GOOGL?                   | Synchronized second-level quotes and trading times                | Test lags with executable bid/ask, costs and latency                           | Out-of-sample tradable net improvement, not merely significant correlation                                |
| Does selling cluster?                 | Jump detections and finer order data                              | A two-way Hawkes model with robust time-of-day controls                        | Self-excitation can be tested; stop-loss causality needs additional identification                        |

### 7.3 Sequence and Passing Conditions

1. **Define.** State categories, signals and invalidation conditions first. Do not turn retrospective profits into a rule that was never specified.
2. **Record.** Keep the entry reason, underlying price, IV, Greeks, bid/ask, subsequent path, actual exit and candidate exits not taken. The handoff says snapshots of 44 near-ATM QQQ contracts were started on the night of November 30 at ten-second intervals, awaiting the first trading session. That is the handoff's status; **this review has not restarted collection or independently verified its operation**.
3. **Test.** Compare time-separated out-of-sample observations, subtract spread and fees, and examine multiple comparisons, tails, parameter stability and shared risk.
4. **Simulate.** Execute fixed rules that passed the tests in simulation, without changing the definitions midstream. Compare executable outcomes with research expectations; return to revise the rules if they fail.
5. **Decide on capital.** Whether to use real money and how much are decisions I make outside this research. This review places no orders and does not turn a research draft into trading authorization.

If a step fails, record why and return to the preceding step instead of lowering the standard to pass.

### 7.4 Possible Directions, Retained as Choices to Test

- **Short holding:** it may reduce some time and overnight exposures while increasing turnover, spread costs and noise. Holding minutes alone cannot establish a net edge.
- **Small, slow pullbacks:** ATM, slightly ITM or a spread are candidate expressions to compare with OTM contracts under the same signal, not a pre-announced winner.
- **Fast, large declines:** if the strategy relies on a few large outcomes, a small profit target can truncate them. Full option paths must establish whether that is the case; “never exit at 20%” is not a law.
- **Separate logs:** record intraday direction, fast tails, news and overnight holdings separately, then assess whether they arise from different signals and risks.
- **Bound tolerable loss first:** unreliable parameters require room for estimation error. Surviving ten consecutive full-premium losses can be a hypothetical stress test, not a risk rule already configured in my account.

## Appendix A: Both Original BS Tables and the Recalculation Difference

These are the original illustrative numbers, not live quotes or fills. The original specifies S=659 and 1.4% remaining-session volatility without consistently specifying all remaining minutes and repricing times in the first table. Section 4.3 uses an explicit 390-minute initial horizon, reprices moves after ten minutes, and uses 30 minutes for the unchanged-price case. The original figures remain here for comparison.

| Original K | Price | Delta | Down 0.15% | Down 0.30% | Down 0.60% | Up 0.30% | Flat after 30 min |
| ---------- | ----- | ----- | ---------- | ---------- | ---------- | -------- | ----------------- |
| 663        | $6.01 | −0.67 | +11%       | +23%       | +48%       | −21%     | −2.2%             |
| 659        | $3.66 | −0.50 | +13%       | +28%       | +62%       | −26%     | −4.0%             |
| 657        | $2.74 | −0.41 | +14%       | +31%       | +70%       | −28%     | −5.2%             |
| 654        | $1.68 | −0.29 | +16%       | +36%       | +84%       | −32%     | −7.4%             |
| 650        | $0.78 | −0.16 | +18%       | +43%       | +107%      | −37%     | −11.2%            |

| Original arrival at 650 | 659 Put                   | 654 Put                   |
| ----------------------- | ------------------------- | ------------------------- |
| 10 min                  | +167%, +$609 per contract | +253%, +$425 per contract |
| 2 hours                 | +158%, +$577 per contract | +223%, +$374 per contract |
| 4 hours                 | +150%, +$547 per contract | +185%, +$309 per contract |
| Close                   | +146%, +$534 per contract | +139%, +$232 per contract |

Under the explicit parameters, starting prices differ by about $0.01–$0.02. Percentage returns for cheaper contracts are more sensitive to that starting value. For example, 654P reaching 650 after ten minutes gives approximately +250.4% and +$424.68 per contract, close to but not identical to the original +253% and +$425. Rounded numbers cannot be used to claim exact reproduction of the original model.

## Appendix B: Boundaries Between Records, Estimates and Empirical Evidence

- **These trades are not the complete account.** There are four closed winners from one day, with quantity revisions identified. The open position has no unrealized P/L estimate, and other holdings are not assumed. No strategy win rate or actual account return is estimated from them.
- **Original motives are not retrospective labels.** I have not invented entry reasons, a pre-existing risk budget, a news trigger or contemporaneous spot. “659 with 654” is a verbal scenario, not an independently verified spot at execution.
- **Underlying research is not an option backtest.** There is one year and one market phase, with 253 complete sessions and 250 effective first-passage sessions. Unadjusted minute closes can miss intraminute touches. Historical IV, option quotes, GOOGL, spreads, costs and executable fills are absent.
- **The statistics remain exploratory.** Several barriers, horizons, conditions and rules were examined. Highly correlated QQQ and SPY are not independent evidence. Windows overlap, day-bootstrap resampling does not resolve all cross-session dependence, and intraday seasonality uses the full sample. Narrow in-sample intervals do not confirm a live-trading edge.
- **Estimates remain estimates.** Ten-minute costs, five-minute Theta, mapping option returns to underlying basis points, and multiplying tail frequencies by returns are illustrations. They cannot be assembled into a full net strategy return.
- **The mathematics consists of conditional models.** Q and P remain distinct. Two-point Kelly, BS, CGMY, Hawkes and optimal stopping have separate assumptions. No optimal option boundary has been solved, no additional collection started and no trades executed here.

## References and Methods

These papers support methods and conditions, not an edge in the four trades.

- Lee, S. S. & Mykland, P. A. (2008), _Jumps in Financial Markets: A New Nonparametric Test and Jump Dynamics_, **Review of Financial Studies 21(6), 2535–2563**. [Journal article](https://doi.org/10.1093/rfs/hhm056).
- Boudt, K., Croux, C. & Laurent, S. (2011), _Robust Estimation of Intraweek Periodicity in Volatility and Jump Detection_, **Journal of Empirical Finance 18(2), 353–367**. [Journal article](https://doi.org/10.1016/j.jempfin.2010.11.005).
- Carr, P., Geman, H., Madan, D. & Yor, M. (2002), _The Fine Structure of Asset Returns: An Empirical Investigation_, **Journal of Business 75(2), 305–332**. [Publisher DOI](https://doi.org/10.1086/338705). The old NYU PDF address is unavailable and is not listed as readable full text.
- Kelly, J. L. (1956), _A New Interpretation of Information Rate_, **Bell System Technical Journal 35(4), 917–926**. [Original paper DOI](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x).
- Ekström, E. & Lu, B. (2011), _Optimal Selling of an Asset under Incomplete Information_, **International Journal of Stochastic Analysis, 2011**. [Original DOI](https://doi.org/10.1155/2011/543590).
- Rodosthenous, N. & Zhang, H., _Beating the Omega Clock: An Optimal Stopping Problem with Random Time-Horizon under Spectrally Negative Lévy Models_. [Authors' preprint](https://arxiv.org/abs/1706.03724).
- Rodosthenous, N. & Zhang, H., _When to Sell an Asset amid Anxiety about Drawdowns_. [Authors' preprint](https://arxiv.org/abs/2006.00282).

The underlying materials are the private November 30, 2026 research report, machine-readable results and original strategy draft. Data versions and the full revision record remain in the private review packet. **The author has approved this article for website publication. The X post will be reviewed separately.**

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

## 0. 为什么把执行和数学放在同一篇

11 月 30 日，这组图示交易中，我平掉了 **55 张合约，实现毛盈利 $1,078**；另有 **5 张 QQQ Put 留仓**。这个结果值得记录，但四笔盈利不能回答：我是否有稳定优势、该买哪张、该买多少、什么时候退出。

我想检验的是一个具体想法：在整体偏强的盘面里找短线回落，用临近到期的 Put 表达判断。下面把实际记录与数学框架连起来。**交易记录是已经发生的结果；策略分类是事后整理；数学和历史统计是待验证的解释。三者不互相替代。**

目的不是给四笔盈利补一个漂亮故事，而是把下一次的入场、合约、仓位、出场和停做条件写成能被检验的句子。盈亏分解回答“赚的是哪一项”，鞅基准回答“退出规则在什么假设下不能凭空创造收益”，凯利回答“有多少把握才能讨论仓位”，首达时间回答“跌得快到底是什么意思”。

本篇复盘日期为 **2026-11-30**。日内标的研究使用 **2025-11-20 至 2026-11-25 的 253 个完整常规交易日**，不含当日交易；首达分析因前一日波动等条件，实际为 **250 日、16,500 个起点**。没有历史期权报价，研究标记仍为 `execution_eligible=false`，意思是 **尚不能据此执行交易**。

## 1. 原始想法：四个假设，而不是四个结论

我的研究设想是：在整体上涨的日子里，找日内下跌波段，买当日到期（0DTE）的 Put，持有几分钟到几十分钟，把 **20%–30% 止盈**作为一个候选规则。这是需要检验的规则，不代表当天每笔都按它执行；当天还有 Call、次日到期合约和留仓。

- **H1：** 下跌是否比上涨更快，从而让短线 Put 更容易获利？
- **H2：** QQQ、GOOGL 这类相对低隐波标的，是否比高波动个股更适合这个做法？“低隐波”本身也需要同一时点、同一期限的数据确认。
- **H3：** SPY、QQQ 是否能提前提示 GOOGL 等大权重成分股的短线波段？
- **H4：** 能否从波动、信号和剩余时间推导出合适的退出规则，而不是凭经验固定止盈？

## 2. 当天的记录：先把可以核对的部分列清楚

以下只覆盖图示交易，**不是全账户、不是全年表现**。时间均为 **美国东部时间 ET**，按材料中的订单时间呈现，不声称是每笔实际撮合的独立时间戳。每张合约乘数为 **100**。

![11 月 30 日图示期权交易：逐笔时间、毛盈亏与两种资金口径](/assets/img/trading-reflections/2026-11-30/options-execution-two-bases-zh-v1.png)

_沿用已确认的品牌版交易图。全部数字均为图示交易口径，未扣佣金和费用；百分比不代表账户收益率。_

### 2.1 逐笔进出与留仓

| 合约                  | 买入：ET、张数与价格             | 卖出：ET、张数与价格                             | 已实现毛盈亏 |
| --------------------- | -------------------------------- | ------------------------------------------------ | -----------: |
| QQQ 11/30 654 Put     | 09:32:43 · 20 张 × $2.48         | 10:14:54 · 20 张 × $2.66                         |        +$360 |
| GOOGL 11/30 290 Put   | 11:35:34 · 20 张 × $1.27         | 11:45:36 · 20 张 × $1.46                         |        +$380 |
| NVDA 11/30 152.5 Call | 12:00:48 · 10 张 × **$0.582**    | 12:42:01 · 5 张 × $0.70；12:44:44 · 5 张 × $0.73 |        +$133 |
| QQQ 12/01 654 Put     | 13:03:02 · 5 张 × $2.19          | 13:04:33 · 5 张 × $2.60                          |        +$205 |
| **已平仓合计**        | **55 张；累计买入权利金 $9,177** | **卖出回款 $10,255**                             |  **+$1,078** |

NVDA 的开仓价保留三位小数：成本 $582，两批回款 $350 和 $365，所以毛盈利 $133。先把 $0.582 舍入成 $0.58，会改变结果。

**来源边界：** 第一笔 QQQ 和 GOOGL 的数量是我随后明确修订的 **20 张**；原截图显示 10 张。这里保留我的修订口径，不把 20 张描述成已被原始券商截图独立验证。其他仓位和未配对成交不纳入，也不强行算成亏损。

**留仓单：QQQ 12/01 654 Put。** 15:57:58 ET 买入 5 张，价格 $2.18，买入权利金 **$1,090**。状态保留 **Leave open**；材料中的 **Last $2.71** 是当时记录，未刷新行情。**不计算浮盈，也不计入本篇任何盈亏或收益率。**

### 2.2 持有时间和单笔结果

| 交易                  | 持有时间                               | 毛盈利／该笔买入权利金 | 买入权利金 |
| --------------------- | -------------------------------------- | ---------------------: | ---------: |
| QQQ 654P，当日到期    | 42 分 11 秒                            |                  +7.3% |     $4,960 |
| GOOGL 290P，当日到期  | 10 分 02 秒                            |                 +15.0% |     $2,540 |
| NVDA 152.5C，当日到期 | 首批 41 分 13 秒；最后一批 43 分 56 秒 |                 +22.9% |       $582 |
| QQQ 654P，次日到期    | 91 秒                                  |                 +18.7% |     $1,095 |

四笔都是盈利单，没有亏损样本；它们不能估计胜率、平均亏损或尾部风险。NVDA 是 Call，最后两笔 QQQ 是次日到期，不能把这组结果统称为一个 0DTE Put 策略的回测。

### 2.3 为什么保留两种资金口径

这四笔已平仓的持仓窗口依次发生。图示交易中，同时占用的买入成本峰值为 **$4,960**；已平仓累计买入权利金为 **$9,177**，包含资金重复周转，不含留仓的 $1,090。

$$
\frac{1{,}078}{4{,}960}\approx21.73\%,\qquad
\frac{1{,}078}{9{,}177}\approx11.75\%.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：同一笔已实现毛盈利 $1,078，分别除以图示峰值持仓成本和已平仓累计买入权利金。</span>
<span class="intuition-effect">直觉：第一项观察这组交易的峰值资金占用；第二项把重复周转过的每一笔买入权利金都放进分母。</span>
<span class="intuition-limit">边界：两项都不是账户收益率，$4,960 也不是全账户本金或完整账户峰值；尚未扣费用。</span>
</aside>

![同一毛盈利、两个分母：峰值持仓成本与累计买入权利金](/assets/img/trading-reflections/2026-11-30/capital-bases-explained-zh.png)

11.75% 是这四笔盈利交易的权利金加权结果，**不是未来策略“平均赢一笔”的估计值**。我保留两项，是为了让资金占用与累计周转各自说清楚。

### 2.4 事后分类：不能把解释写成真实入场动机

| 交易                              | 原稿想讨论的类别               | 目前记录能说明什么、还缺什么                                               |
| --------------------------------- | ------------------------------ | -------------------------------------------------------------------------- |
| QQQ 654P，当日到期，约 42 分钟    | 小幅、偏慢的开盘回落；方向交易 | 能确认时间和结果；是否确有该价格路径、当时是否这样判断，仍需当时行情和日志 |
| GOOGL 290P，当日到期，约 10 分钟  | 个股上涨后的回落；方向交易     | 没有逐时标的路径，不能仅凭 Put 盈利确认“此前大涨”或具体获利来源            |
| QQQ 654P，次日到期，91 秒         | 快速下跌；速度和幅度           | 持有时间很短，但价格、隐波和价差各贡献多少，还不能拆开                     |
| NVDA 152.5C，当日到期，约 43 分钟 | 新闻驱动的方向交易             | “新闻驱动”是待核实的分类，不是已记录的本人买入理由                         |
| QQQ 654P，次日到期，留仓          | 隔夜持有                       | 明确承受跨夜风险；不能与日内平仓单用同一种退出假设评估                     |

我会把这些当作 **事后待核对标签**，不据此断言当天混用了既定策略。最大的一笔 $4,960 收益率最低，最小的一笔 $582 收益率最高；这是观察，**不是仓位错误的证据**，因为事前风险、信号强弱和亏损分布都没有被记录完整。

## 3. 数学：每个公式要回答一个执行问题

### 3.1 一笔短线期权交易的盈亏从哪来

设 $$V$$ 为每股期权价值，$$S$$ 为标的价格，$$t$$ 为日历时间，隐波为 $$\sigma_{\rm imp}$$。局部展开为：

$$
dV\approx\Delta\,dS+\tfrac12\Gamma(dS)^2+\Theta\,dt+\mathcal V\,d\sigma_{\rm imp}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：标的怎么走、经过多久，以及隐含波动率怎样变化。</span>
<span class="intuition-effect">直觉：方向给 Delta 收益，弯曲的价格关系给 Gamma 收益，时间和隐波又会改变权利金。</span>
<span class="intuition-limit">边界：这是局部近似；交叉项、跳跃、报价变化和费用还没放全，不能直接当成实际盈亏归因。</span>
</aside>

普通香草期权的长仓 Gamma 为正。低利率、无股息的常见情形里长仓 Theta 通常为负，但 **长 Put 的 Theta 不在所有利率、股息和实值程度下都恒负**。

在 Black–Scholes、零利率和零股息、局部连续变动的简化下，固定隐波时的 PDE 关系允许把 Gamma 和 Theta 的这一部分合并：

$$
\tfrac12\Gamma S^2\bigl(\sigma_{\rm real}^2-\sigma_{\rm imp}^2\bigr)dt.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：实际发生的局部波动，与权利金已经定价的隐含波动。</span>
<span class="intuition-effect">直觉：买凸性像先付一笔波动预算；实际波动超过预算，这一项才可能补偿时间损耗。</span>
<span class="intuition-limit">边界：方向项仍然存在；跳跃要整体重定价。它不是任意未对冲 Put 的完整期望收益，也未扣交易成本。</span>
</aside>

因此我会分开记录方向、局部凸性与时间、隐波变化。以上是模型中的主要项，不是对所有真实市场影响的穷尽。

### 3.2 鞅基准：退出规则不能凭空制造什么

“公平定价”并不等于真实概率下没有漂移。这里先采用 **无中间支付的欧式期权，且其定价测度 $$\mathbb Q$$ 下折现价值为真鞅** 的基准；若再设零利率、无成本，则简化为原稿的鞅式：

$$
\mathbb E^{\mathbb Q}[V_t\mid\mathcal F_s]=V_s,\qquad s<t,
\qquad\mathbb E^{\mathbb Q}[V_\tau]=V_0\quad\text{（可选停时条件满足时）}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：零利率、无成本的定价基准，以及同一份当前信息。</span>
<span class="intuition-effect">直觉：在这个基准里，单换一个退出按钮，不会自动多出一笔平均收益。</span>
<span class="intuition-limit">边界：真实交易的概率是 P，不必等于 Q；有息情形要折现，手续费和买卖价差也不能省。</span>
</aside>

可选停时需要真鞅与相应的可积性条件，这里只在有界持有期、满足适用条件时使用。真实交易中的美式 ETF／个股期权另有提前行权权利，其折现价值一般是 Snell 包络／超鞅，不能直接套这个等式。上述结论只是该基准下的期望相等，不是“任何市场、任何信号下，退出规则都不能改变优势正负”。真实信号、风险溢价、可交易报价、时变机会和退出成本会让不同规则产生不同的真实期望。退出规则也会改变尾部、回撤、资金周转与效用。

### 3.3 盈亏平衡胜率与凯利仓位

设胜率为 $$p$$，$$q=1-p$$；赢时赚投入的 $$b$$ 倍，输时亏 $$a$$ 倍，两种结果均已采用同一费用口径。盈亏平衡胜率为：

$$
p^*=\frac{a}{a+b}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：赢一笔能赚多少，以及输一笔会亏多少。</span>
<span class="intuition-effect">直觉：小赚大亏需要很高的胜率，不能只数今天赢了几次。</span>
<span class="intuition-limit">边界：真实盈亏不是两个固定数；下面是二点模型的敏感性分析，不是已测出的策略胜率。</span>
</aside>

| 假设赢时收益 b | 假设输时亏损 a | 平衡胜率 |
| -------------- | -------------- | -------: |
| 11.75%         | 50%            |    81.0% |
| 11.75%         | 100%           |    89.5% |
| 25%            | 50%            |    66.7% |
| 25%            | 100%           |    80.0% |

第一行的 11.75% 只是借用当天四笔的加权结果作情景参数，不是总体平均盈利的统计估计。

账户中投入比例为 $$f$$ 时，二点模型的单笔期望对数增长为：

$$
g(f)=p\ln(1+fb)+q\ln(1-fa),\qquad
f^*=\frac{pb-qa}{ab}=\frac p a-\frac q b.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：胜率、盈亏幅度和每次拿出账户的多少。</span>
<span class="intuition-effect">直觉：同样一个交易优势，仓位太大也会让复利增长变差。</span>
<span class="intuition-limit">边界：这是两种固定结果、概率已知的精确内点解，须满足 1−fa&gt;0；仅做多时还要施加非负和风险预算等约束。</span>
</aside>

分子是 $$\mu=pb-qa$$。只有在零优势点，二阶矩与方差才恰好同为 $$ab$$；在接近零优势、小下注的展开中，才可联系“均值除以方差”：

$$
\mu=0\Longrightarrow\operatorname{Var}(R)=\mathbb E[R^2]=ab,
\qquad f^*\approx\frac{\mu}{\sigma_R^2},
\qquad G_N\approx N\frac{\mu^2}{2\sigma_R^2}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：扣费后的均值、波动，以及可比较期间内的交易次数 N。</span>
<span class="intuition-effect">直觉：复利目标同时关心每次能赚多少、结果多不稳定，以及机会能重复几次。</span>
<span class="intuition-limit">边界：后两项是小下注、近零优势、可重复且近似独立平稳的近似；不是所有出场规则的通用排名公式。</span>
</aside>

赚 20%、亏 30% 时，若胜率真是 65%，精确二点凯利为约 **41.7%**；若为 60%，则为零。这么大的敏感性，恰好说明不能把估计出来的胜率当作已知。100 笔、65% 胜率的二项标准误约 **4.77 个百分点**；“±5 个百分点”只是约一倍标准误，常用正态近似的 95% 区间约为 **±9.35 个百分点**，不是 ±5。

### 3.4 偏斜溢价对短线来回的影响

Put 的静态波动率偏斜，与下跌时隐波如何变动，是相关但不同的对象。买入、卖出时若期限、相对行权价、隐波曲面和流动性都近似相同，部分静态偏斜溢价可能在来回交易中抵消；**这只是局部估算**。曲面会移动、相对行权价会变，偏斜也可能变陡或变平，不能假定买入时多付的一定全部收回。

原稿的量级估计是：持有 10 分钟的 QQQ 平值 0DTE，Theta 约损耗权利金的 **2%–3%**，其中偏斜相关的额外部分约 **0.5%**，价差约 **0.4%–0.8%**，随机价格变动可能使期权变动 **±20%–35%**。我保留它们作为 **待期权快照复核的粗估**：没有指定入场时点、报价和波动模型，不能把 ±20%–35% 当成统计置信区间，也不能称它们为当天实际成本。

局部固定参数下，部分时间损耗可近似随小段持有时间变化；价差不是按分钟收费，隐波及方向损益也不普遍与时间成正比。因此“短拿能降低某些暴露”值得测，但“偏斜不是主要成本”尚未被这里的数据证明。

### 3.5 怎么量“跌比涨快”

先把收益的平方按方向拆开：

$$
RV=\sum_i r_i^2,\qquad
RS^-=\sum_i r_i^2\mathbf1\{r_i<0\},\qquad
D=\frac{RS^-}{RV}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：同一周期内所有正、负收益的平方。</span>
<span class="intuition-effect">直觉：D 高于一半，表示下跌贡献的平方波动更多。</span>
<span class="intuition-limit">边界：D=0.5 只表示这项贡献平衡，不等于整个分布对称，更不等于涨跌路径一样快。</span>
</aside>

跳跃采用 Lee–Mykland 类检验，并按 Boudt–Croux–Laurent 的思路修正日内波动形态。先保留原稿的原始收益双幂次形式：

$$
\widehat v_i^{\rm raw}=
\frac1{K-2}\sum_{j=i-K+2}^{i-1}|r_j||r_{j-1}|.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：相邻收益绝对值的乘积，窗口 K=270 根。</span>
<span class="intuition-effect">直觉：相邻乘积提供一个对孤立大跳较稳健的局部波动尺度。</span>
<span class="intuition-limit">边界：这项未乘 π/2，不直接等于真实方差；有日内形态时，实际脚本还要先标准化收益。</span>
</aside>

实际脚本先以稳健的分钟形态因子 $$f_i$$ 标准化收益，再计算局部乘积均值，避免把开盘天然较大的波动全判成新闻跳跃：

$$
x_i=\frac{r_i}{f_i},\qquad
\widehat v_i=\frac1{K-2}\sum_{j=i-K+2}^{i-1}|x_j||x_{j-1}|,
\qquad L_i=\frac{x_i}{\sqrt{\widehat v_i}}
=\frac{r_i}{f_i\sqrt{\widehat v_i}}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：当分钟的收益、该时段典型波动形态与此前局部尺度。</span>
<span class="intuition-effect">直觉：同样的价格变化，在午间可能异常，在开盘可能只是正常波动。</span>
<span class="intuition-limit">边界：f 归一化为均方 1；这次脚本用全样本估计形态，适合探索，不能冒充完全样本外的实时检测器。</span>
</aside>

记 $$c=\sqrt{2/\pi}$$，脚本的极值标准化为：

$$
C_n=\frac{\sqrt{2\ln n}}c-
\frac{\ln\pi+\ln\ln n}{2c\sqrt{2\ln n}},\quad
S_n=\frac1{c\sqrt{2\ln n}},\quad
\frac{\max_i|L_i|-C_n}{S_n}\ \Rightarrow\ G,
\quad \Pr(G\le z)=e^{-e^{-z}}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：一天 n=390 个检测位置，以及最大异常值的中心和尺度。</span>
<span class="intuition-effect">直觉：一天看很多次，自然会出现较大的最大值；阈值必须考虑这种多次观察。</span>
<span class="intuition-limit">边界：Gumbel 是适当标准化后的渐近基准，不是说原始最大 |L| 在有限样本中直接服从它。</span>
</aside>

1% 日内显著性对应的脚本统计量阈值约 **5.47**；乘以 $$c$$ 后，才是报告写的约 **4.36 倍局部标准差**（口头约 4.4）。未乘 $$\pi/2$$ 的双幂次尺度与这个常数配套，不能混用另一套标准化。高频噪声、分钟收盘采样和跨日拼接等实现选择仍会影响检测。

### 3.6 用 Lévy 过程表达不对称

CGMY 模型的 Lévy 密度为：

$$
\nu(x)=
\begin{cases}
C e^{-G|x|}|x|^{-1-Y},&x<0,\\
C e^{-Mx}x^{-1-Y},&x>0.
\end{cases}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：跳跃活跃度 C、小跳形状 Y，以及左右尾衰减 G、M。</span>
<span class="intuition-effect">直觉：左右尾可以分别变厚；在其余条件相同的模型里，G&lt;M 表示负跳尾衰减更慢。</span>
<span class="intuition-limit">边界：参数须满足 Lévy 测度条件，如 C&gt;0、G,M&gt;0、Y&lt;2；负尾较厚本身不等于实际“下跌更快”。</span>
</aside>

指数回火让大跳尾部比纯稳定过程薄，有效参数下可获得有限的多项式矩；但过程可存在，并不自动意味着所有需要的指数矩都存在。写价格和定价约束时，要标明使用哪个测度：

$$
S_t=S_0e^{X_t},\qquad
\mathbb E^{\mathbb Q}[e^{X_t}]=e^{(r-q)t}
\quad\text{（满足所需指数矩与漂移补偿时）}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：对数收益过程，以及定价中的利率 r、股息率 q。</span>
<span class="intuition-effect">直觉：用于给期权定价的跳跃模型，需要把漂移调到符合无套利约束。</span>
<span class="intuition-limit">边界：M&gt;1 是常用的充分条件；真实概率 P 的参数不能不经转换就拿来当作 Q 的期权定价参数。</span>
</aside>

纯 Lévy 过程的平稳独立增量抓不住波动聚集。时间变换保留为一种扩展：

$$
X_t\longmapsto X_{T(t)},\qquad
T(t)=\int_0^t a_u\,du,\qquad a_u\ge0.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：随日内时段与市场状态变化的非负活动速度 a。</span>
<span class="intuition-effect">直觉：高波动时让模型的“市场时钟”走快，安静时走慢。</span>
<span class="intuition-limit">边界：若目标是匹配方差，时钟速度对应方差尺度（形态振幅的平方），不是直接乘原始波动率；依赖结构和鞅条件要另检验。</span>
</aside>

### 3.7 把退出写成最优停止问题

令 $$t$$ 明确表示 **日历时间**，$$T$$ 为到期或强制平仓时刻；$$Z_t$$ 包含标的、波动、信号信念及必要的报价状态。用 $$U$$ 表示我对继续持有或卖出的决策价值，和市场期权价格 $$V$$ 分开。离散化的一步比较为：

$$
U(t,Z_t)=\max\left\{
V_t^{\rm bid}-c_{\rm sell},\quad
\mathbb E^{\mathbb P}\!\left[e^{-r\Delta t}U(t+\Delta t,Z_{t+\Delta t})
-c_{\rm hold}\mid\mathcal F_t\right]\right\},\qquad t<T.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：现在真正能卖到的价格，以及再等一会儿的可能结果和成本。</span>
<span class="intuition-effect">直觉：每一刻比较“现在兑现”与“继续等”；退出边界会跟时间和信号一起移动。</span>
<span class="intuition-limit">边界：这里必须用真实概率模型和清楚的终端结算规则；没有估出转移分布，就没有已解出的最优边界。</span>
</aside>

原稿“剩余时间 t，却写 t+dt”在这里改为日历时间，避免方向混淆。终端应写清是到期支付、实际结算，还是到期前强制卖出；三者并不总是相同。

Rodosthenous 与 Zhang 的 Omega 时钟结构值得借鉴：在不利状态增加状态依赖的折现代价，在特定谱负 Lévy、无限期限的标的出售模型中，止损或跟踪止损可能成为最优规则的一部分。它并未直接证明我的有限期限 0DTE Put 应该用哪条线。这里的信号、期权凸性、费用与报价状态需要另建模型，通常再数值求解；不能用论文标题替代求解。

### 3.8 每一段数学依赖什么，以及怎样补全

| 部分             | 核心假设                            | 现实中的缺口                           | 我会怎样补                           |
| ---------------- | ----------------------------------- | -------------------------------------- | ------------------------------------ |
| 3.1 局部盈亏分解 | 小幅连续变化、可微价格函数          | 跳跃、交叉项、到期附近非线性、报价摩擦 | 补全交叉项，跳跃时整体重定价         |
| 3.2 鞅基准       | 折现 Q 价格；简式另需零利率、无成本 | P≠Q，实际买 ask、卖 bid                | 在真实模型下比较可执行净回款         |
| 3.3 二点凯利     | 概率已知、固定二点结果、对数效用    | 参数误差、相关交易、连续盈亏分布与跳空 | 一般分布、风险约束和参数不确定性     |
| 3.5 不对称       | 固定周期统计能描述部分波动          | 路径次序与快慢尚未量出                 | 首达时间、双侧障碍与实际采样限制     |
| 3.6 Lévy         | 平稳独立增量                        | 波动聚集、日内季节性、跳跃成串         | 方差时钟、自激过程；重新检验定价约束 |
| 3.7 最优停止     | 转移分布和信号漂移已知              | 持有中会不断修正判断                   | 把信念和报价状态加入状态空间         |

**可执行价格和一般凯利。** 原稿的两个补充表达式都保留，但费用与测度要明确；以下 $$C_\tau$$ 为费用在入场时点的现值：

$$
\mathbb E^{\mathbb P}[e^{-r\tau}V_\tau^{\rm bid}]
-V_0^{\rm ask}-\mathbb E^{\mathbb P}[C_\tau],
\qquad
\max_{f\in\mathcal A}\mathbb E^{\mathbb P}[\ln(1+fR)].
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：买入卖价、退出买价、完整费用，以及真实盈亏分布。</span>
<span class="intuition-effect">直觉：能不能赚和该买多少，都应该根据实际能成交的净结果讨论。</span>
<span class="intuition-limit">边界：可行集 A 要限制破产、集中度和相关敞口；无成本零利率时才退回原稿的简式。</span>
</aside>

**交叉项与 Vanna。** 原稿的二阶扩展为：

$$
dV\approx\cdots+\operatorname{Vanna}\,dS\,d\sigma_{\rm imp}
+\tfrac12\operatorname{Volga}(d\sigma_{\rm imp})^2,
\qquad\operatorname{Vanna}=\frac{\partial\Delta}{\partial\sigma}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：价格和隐波同时变化，而不是分开各动一次。</span>
<span class="intuition-effect">直觉：同一份 Delta 敞口会随隐波改变，所以两种变化之间还有交叉影响。</span>
<span class="intuition-limit">边界：隐波上升先有一阶 Vega 收益；不能把所有额外涨幅都归给 Vanna，也不能称它只属于虚值 Put。</span>
</aside>

在同一 Black–Scholes 参数下，Call 和 Put 的 Vanna 相同：

$$
\operatorname{Vanna}
=-e^{-q\tau}\phi(d_1)\frac{d_2}{\sigma},
\qquad d_1=\frac{\ln(S/K)+(r-q+\tfrac12\sigma^2)\tau}{\sigma\sqrt\tau},
\qquad d_2=d_1-\sigma\sqrt\tau.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：相对行权价、期限、利率、股息和隐波。</span>
<span class="intuition-effect">直觉：Vanna 的符号由 d2 决定；价格与隐波负相关时，交叉项可能加分也可能减分。</span>
<span class="intuition-limit">边界：不能简化成“所有虚值 Put 为负、平值为零”。平值通常也不恰好为零；所有常规长香草期权在模型内都有正 Vega。</span>
</aside>

原稿用协方差表达交叉贡献的直觉仍保留；在系数局部固定、连续变动的近似下，忽略更高阶漂移乘积，可写成：

$$
\mathbb E[\operatorname{Vanna}\,dS\,d\sigma_{\rm imp}]
\approx\operatorname{Vanna}\,\operatorname{Cov}(dS,d\sigma_{\rm imp}).
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：标的和隐波在同一小段时间内共同变动的相关方向。</span>
<span class="intuition-effect">直觉：当协方差为负，Vanna 为负的状态可能获得正的局部交叉贡献。</span>
<span class="intuition-limit">边界：Vanna 的符号不是只靠 Put 或虚实值决定；这一项也不包括一阶 Vega 或跳跃重定价。</span>
</aside>

**需要多少样本。** 原稿的近似精度计算与增加检出功效后的计算分别为：

$$
n_{\rm precision}\approx\left(\frac{1.96\,\sigma_R}{\mu}\right)^2,
\qquad
n_{\rm power}\approx
\left(\frac{(z_{0.975}+z_{0.8})\sigma_R}{\mu}\right)^2.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：期望优势多大、单笔噪声多大，以及想要的精度和检出概率。</span>
<span class="intuition-effect">直觉：噪声远大于优势时，少量盈利单很难区分技巧和偶然。</span>
<span class="intuition-limit">边界：这是正态近似和独立样本规划，不是“到 370 笔就自动有效”；多重检验、厚尾和相关性会改变所需信息量。</span>
</aside>

沿用赚 20%、亏 30%、胜率 65% 的假设，均值为 2.5%。原稿把近零优势的 $$\sqrt{ab}\approx24.5\%$$ 用作标准差，得到约 **370 笔精度估计、750 笔（约 80% 功效）**。精确二点标准差其实为 **23.85%**，相应约为 **350、714 笔**。两套数字的差异来自方差近似，不是两条相互矛盾的硬门槛；持仓重叠、同日相关和非平稳还会降低有效样本量。

**“快慢”要看路径。** 用对数价格 $$Y$$ 定义双侧首达时间：

$$
\tau_\pm(x)=\inf\{u>0:\ \pm(Y_{t+u}-Y_t)\ge x\}.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：同一起点、等距离的上下障碍，以及逐步观察到的价格路径。</span>
<span class="intuition-effect">直觉：除了最终涨跌，还问先碰哪一边、多久碰到、短时间里是否碰到。</span>
<span class="intuition-limit">边界：只用分钟收盘会漏掉分钟内触碰；单侧到达概率不是互斥结果，不能直接当作一套止盈止损策略。</span>
</aside>

下行平方波动占比随周期增加，只能提示值得研究路径结构，不能单独证明下跌以连续几根完成。首达分析更接近原问题，但仍受采样限制。

**跳跃成串。** 原稿的 Hawkes 强度保留为待估模型：

$$
\lambda_t=\lambda_0+\sum_{t_i<t}\alpha e^{-\beta(t-t_i)},
\qquad\lambda_0>0,\ \alpha\ge0,\ \beta>0.
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：过去跳跃的时点及其对以后事件强度的影响。</span>
<span class="intuition-effect">直觉：一次跳跃后，短时间内再跳的概率可以上升，再慢慢回落。</span>
<span class="intuition-limit">边界：单变量平稳情形通常还需 α/β&lt;1；向下自激更强只是聚集相关证据，不能识别强平或止损连锁的因果机制。</span>
</aside>

向上和向下可以分别设强度、允许互相激励，但目前并未在这里完成估计。

**漂移未知时的退出。** 我可以把“信号有效”设为一个隐含状态，给定先验 $$\pi_0$$，根据观测的似然更新 $$\pi_t$$。在特定模型里，价格长期没有按预期走，可能降低信念，从而使时间止损成为最优规则的一部分；不是任何路径都会让信念单调下降。Ekström 与 Lu 的双漂移标的出售模型说明这类问题可以求边界，不等于我的期权版本已经得到相同结果。需要另行估计信号、波动和期权价值的联合转移。

## 4. 买哪张：合约要表达我真正有把握的判断

### 4.1 两种不对称，都有价格

| 观察对象       | 来源                                                | 不能忽略的代价与条件                                                               |
| -------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------- |
| 收益形状的凸性 | Put 越深入实值，Delta 绝对值通常越大；Call 也有凸性 | 权利金与时间价值。Gamma 和 Theta 抵消只适用于 3.1 的简化局部条件，不是所有完整交易 |
| 下行尾部的概率 | 标的真实路径与状态，见第 5 节                       | 下行保险可能已较贵；本轮只是弱的、样本内尾部证据，不是普遍定律                     |

“Put 突然涨得更猛”可能同时包含方向、凸性、Vega 和交叉项。买入机会需要比较 **条件真实分布、期权已隐含的价格以及成本**。下行尾部被低估是一种可能优势，不是唯一来源；方向漂移、隐波变化与退出执行也会影响期望。

### 4.2 实值、平值、虚值：我分别在承担什么

| 位置     | 价格构成               | 对短线判断的常见表达                                        | 时间损耗／权利金           |
| -------- | ---------------------- | ----------------------------------------------------------- | -------------------------- |
| 实值 ITM | 内在价值加时间价值     | 通常更偏方向，但仍有波动和到期风险                          | 常较低，非普遍保证         |
| 平值 ATM | 近似全为时间价值       | Delta、Gamma、Theta 都重要；标准 BS 下 Gamma 通常在附近较高 | 常居中，取决于参数         |
| 虚值 OTM | 全为时间价值，常较便宜 | 更依赖幅度、速度和曲面变化                                  | 常较高，价差占比也可能较大 |

“平值是一半方向、一半波动”只是原稿直觉，没有 50/50 的数学恒等式；“隐波上涨的好处只给虚值 Put”也不成立。实值不是现货空头的等价替身，虚值也不是只有急跌才能盈利。我要比较的是特定路径和实际报价下的完整结果。

### 4.3 示意重定价：同一个目标，不同到达时间

原稿两张 BS 表完整保留在附录 A；这里给出可以逐项复算的版本，避免“同写 1.4%”却使用不同时间口径。

假设 **S=659、初始剩余 390 分钟、整段剩余日标准差 1.4%、r=q=0、年化隐波不变**。下表前四种移动在 **10 分钟后**重定价，最后一列在 **30 分钟后**重定价。不含偏斜、隐波变化、价差、佣金或提前行权。价格采用欧式 BS 示例，不是当天美式 ETF／个股期权成交报价。

$$
w(u)=0.014\sqrt{\frac{390-u}{390}},\qquad
P(S,K,u)=K\Phi(-d_2)-S\Phi(-d_1),\quad
d_1=\frac{\ln(S/K)}{w(u)}+\frac{w(u)}2,\quad d_2=d_1-w(u).
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：相同的起点、合约、初始波动预算，以及经过的交易分钟 u。</span>
<span class="intuition-effect">直觉：同样跌到目标，来得早时通常还留有时间价值，来得晚时结果可能不同。</span>
<span class="intuition-limit">边界：把波动预算按时间平方根缩减只是这张示意表的假设；真实开盘、午间和收盘并不均匀，不能把它当成实时报价。</span>
</aside>

| K   | 起始价格 |  Delta | 10 分钟后跌 0.15% | 跌 0.30% | 跌 0.60% | 涨 0.30% | 30 分钟不动 |
| --- | -------: | -----: | ----------------: | -------: | -------: | -------: | ----------: |
| 663 |   $6.031 | -0.665 |            +10.5% |   +22.4% |   +47.8% |   -21.2% |       -2.2% |
| 659 |   $3.681 | -0.497 |            +12.6% |   +27.7% |   +61.3% |   -25.7% |       -3.9% |
| 657 |   $2.761 | -0.411 |            +13.8% |   +30.8% |   +69.4% |   -28.1% |       -5.1% |
| 654 |   $1.696 | -0.291 |            +15.5% |   +35.7% |   +83.3% |   -31.9% |       -7.3% |
| 650 |   $0.790 | -0.161 |            +17.8% |   +43.0% |  +105.6% |   -37.2% |      -11.0% |

价格越便宜，同一美元变化对应的百分比往往越大；同时小幅逆向、时间损耗和价差也可能占更大比例。**更大百分比不是自动更好的风险回报。**

接着固定标的到 **650**，只改变到达时间。收益均为相对起始权利金的毛结果，每张美元盈亏按乘数 100：

| 到达 650 的时间 |            659 put |            654 put |
| --------------- | -----------------: | -----------------: |
| 10 分钟         | +165.2% / $+608.00 | +250.4% / $+424.68 |
| 120 分钟        | +156.6% / $+576.45 | +220.8% / $+374.45 |
| 240 分钟        | +148.3% / $+545.66 | +183.0% / $+310.36 |
| 收盘            | +144.5% / $+531.94 | +135.8% / $+230.38 |

两张表只演示路径、到达时间和行权价如何共同改变结果，并未证明应选某一张。原稿 659P 起价 $3.66、654P $1.68；按明确的 390 分钟与 1.4000% 复算分别约 $3.681、$1.696。附录保留原数，修订记录标明差异，不把它们悄悄改成真实成交价。

### 4.4 合约、目标、仓位必须一起检验

| 问题           | A：小幅回落假设                                  | B：快速大跌假设                                |
| -------------- | ------------------------------------------------ | ---------------------------------------------- |
| 判断           | 可能回落一点                                     | 可能在很短时间明显下跌                         |
| 原稿研究情景   | 0.15%–0.30%，几分钟至几十分钟                    | 5 分钟内 0.3%–0.6%                             |
| 候选表达       | 略实值／平值，或 Put 价差组合                    | 平值／虚值；仍要比较报价                       |
| 可能的收益形状 | 频繁小结果，需测亏损尾部                         | 可能依赖少数大结果，但不能预先认定多数必亏     |
| 退出问题       | 小目标可能合适，但先扣费验证                     | 小目标可能截断上行，也可能控制回撤；要完整回放 |
| 仓位问题       | 由估计风险和共用预算决定，不因名字叫“回落”就放大 | 对跳跃、归零与估计误差做压力测试，不机械套凯利 |
| 需要验证       | 信号后方向漂移和净期望                           | 信号后急跌概率和期权净分布是否改善             |

口述里出现过“标的约 659 时考虑 654 Put”：该情景约为 **0.76% 虚值**，但不是从当天逐笔标的报价独立重建的入场状态。不能据此断定实际动机错配。

止损单可能被跳空穿过。对一笔单纯买入并维持长仓的期权，权利金是其合约损失的主要上限，另计费用；但到期行权形成的标的头寸、其他仓位与融资风险要另外管理，若使用价差组合还需处理短腿指派。**仓位是重要控制之一，不是唯一可靠的控制**：流动性、到期处理、共用风险预算和退出安排同样重要。

## 5. 第一轮检验：看到尾部线索，还没有证明期权优势

**样本与方法。** QQQ、SPY 的 moomoo 1 分钟、未复权、常规时段数据，253 个完整日，两个半日市剔除；只看分钟收盘路径。统计区间采用 2,000 次百分位 bootstrap，通常按日、触发事件分析按事件。首达分析明确按 **250 个有效交易日整日重采样**，保留日内起点相关性；相邻日相关和多重比较仍未彻底解决。

### 5.1 平方波动、跳跃和开盘

| 周期    | QQQ 下行平方波动占比 | 95% 区间    | SPY 占比 | 95% 区间    |
| ------- | -------------------: | ----------- | -------: | ----------- |
| 1 分钟  |                0.500 | 0.490–0.510 |    0.497 | 0.486–0.508 |
| 5 分钟  |                0.517 | 0.494–0.539 |    0.516 | 0.492–0.540 |
| 15 分钟 |                0.531 | 0.494–0.568 |    0.523 | 0.481–0.563 |
| 30 分钟 |                0.562 | 0.506–0.614 |    0.556 | 0.502–0.607 |

1 分钟没有明确的下行平方波动优势；30 分钟出现弱的样本内差异，不能直接翻译为更快下跌或净 Put 收益。

- QQQ 每日最大 1 分钟上行平均 **21.7bp**、下行绝对幅度 **20.5bp**；下减上差值区间约 **−2.3 至 −0.1bp**。这不支持“大跌总比大涨猛”。
- 日内形态修正后，QQQ 检出 **261** 次跳跃（向上 125、向下 136），SPY **315** 次（154、161）；上下次数差异未获明确支持。平均向上／向下绝对幅度分别为 QQQ **23.4／18.7bp**、SPY **17.4／14.4bp**。
- QQQ 下跳后 5、15、30 分钟的平均标的收益为 **+1.6、+2.3、+2.4bp**，表现为小幅回升，不能据此追认每次应反向交易。
- 不作形态修正会检出 QQQ **743** 次，其中 **501** 次在前半小时；这提示时段尺度错配，不能声称每次都已被独立确认是假跳跃。
- QQQ 开盘后 1、3 分钟为负的比例约 **56%、55%**，中位数 **−1.3、−2.3bp**，平均值区间都跨零。前半小时平均最大回落 **33.5bp**、上冲 **30.5bp**，并没有足以独立建立策略的稳定偏向。

### 5.2 从日内高点回落：没有确认继续跌

固定触发为：首次从过去 30 分钟内创出的日内高点回落达到“前一日实现波动 × c”，时间在开盘后 5–330 分钟；表中“偏强”版本只要求触发时高于开盘，不使用未来收盘定义上涨日。数值是相对同一分钟基准的 **标的超额收益**，买 Put 希望它偏负。

| c    | 偏强版本事件数 | 5 分钟超额 bp（95% 区间） | 15 分钟           | 30 分钟           |
| ---- | -------------: | ------------------------- | ----------------- | ----------------- |
| 0.15 |            196 | +2.9（0.5，5.4）          | +4.3（0.2，8.2）  | +3.4（−2.8，9.3） |
| 0.25 |            166 | −1.5（−3.7，0.6）         | +0.3（−3.8，4.2） | −0.2（−5.7，5.3） |
| 0.40 |             92 | +1.2（−1.9，4.3）         | +0.8（−3.7，5.0） | −0.5（−6.9，5.6） |

这些预先固定的版本没有给出稳健的下跌延续证据。最小回落后的反弹只有一个版本出现，研究看过多个版本和期限，不能当成已确认规律；也不能用这些固定触发器否定尚未记录的个人选时。

触发后 5 分钟标的收益标准差约 **17bp**、15 分钟约 **28bp**。原稿把当天 7%–23% 期权收益粗映射为 QQQ **6–20bp** 移动，只能作为依赖 Delta 和期权价格的量级估算；没有当时 Greeks，不能逆推出实际标的路径。

### 5.3 首达时间：较大的短时下行尾部略多

每个有效日从开盘后 5 到 330 分钟，每 5 分钟取起点；障碍为前一完整交易日实现波动的 0.1、0.2、0.3 倍，约 **9、19、28bp**。共 **250 日、16,500 个起点**。以下是单侧到达概率，不是先碰下沿的互斥胜率。

| 障碍    | 时限    |  向下到达 |  向上到达 | 下减上百分点（按日 95% 区间） |
| ------- | ------- | --------: | --------: | ----------------------------- |
| 约 9bp  | 5 分钟  |     22.0% |     21.4% | +0.6（−0.3，1.6）             |
| 约 9bp  | 15 分钟 |     43.0% |     42.5% | +0.5（−1.4，2.4）             |
| 约 19bp | 5 分钟  |      6.7% |      6.0% | +0.7（0.2，1.2）              |
| 约 19bp | 15 分钟 |     20.8% |     19.7% | +1.0（−0.3，2.5）             |
| 约 28bp | 5 分钟  | **2.33%** | **1.76%** | **+0.58（0.27，0.91）**       |
| 约 28bp | 15 分钟 |     10.4% |      9.0% | +1.4（0.4，2.4）              |
| 约 28bp | 30 分钟 |     19.8% |     17.8% | +2.0（0.1，3.9）              |

![QQQ 三档障碍的五分钟单侧到达概率：尾部线索与统计边界](/assets/img/trading-reflections/2026-11-30/first-passage-tails-zh.png)

大障碍 5 分钟的未舍入值为 **2.333333% 与 1.757576%**，差 **0.575758 个百分点**。原稿写 2.3%、1.8%、差 0.6，差值来自原始数而非显示值相减；这里多留一位使它更清楚。

换成“双侧先碰哪边”，三档下沿先达比例约 **51.1%、51.5%、52.4%**，区间都包含 50%；先达下沿与先达上沿的平均用时差约 **0–2 分钟**，区间包含零。较大短时单侧负尾略多，和“下跌普遍更快”是不同命题。

只选起点价格高于开盘时，大障碍 5 分钟约 **1.6% 对 1.1%**。研究看了 3 档障碍 × 3 个时限 × 2 个条件 × 2 个高度相关标的，起点窗口也重叠；方向一致不等于两次独立确认，需要样本外检验。

### 5.4 另外三个假设，以及不能直接相乘的数字

QQQ 与 SPY 1 分钟同期收益相关约 **0.927**，前后 1–3 分钟的相关均在约 **±0.007** 以内。这没有展示可交易的领先关系，也没有 GOOGL 数据，**H3 未被检验**。

**H2** 要比较的是付出的隐波、未来条件分布及费用，而不是挑一个绝对隐波更低的名字。**H4** 则需要一个明确的信号、状态、时间和目标函数；没有从单一波动率推出通用固定止盈的依据。

保留原稿的尾部量级算式，作为一个“为什么必须补齐其他情景”的例子：

$$
\begin{aligned}
2.3\%\times40\%-1.8\%\times33\%&=+0.326\%\approx+0.33\%,\\
2.333333\%\times40\%-1.757576\%\times33\%&\approx+0.353333\%\approx+0.35\%.
\end{aligned}
$$

<aside class="reflection-intuition" markdown="1">
<span class="intuition-input">输入：两种尾部的粗略频率，乘上假设的期权盈亏幅度。</span>
<span class="intuition-effect">直觉：即使下行尾部略多，把它乘上回报后也可能只是小量级。</span>
<span class="intuition-limit">边界：这些单侧事件可重叠，收益与时点也不是实际策略配对；忽略其他所有路径、隐波和成本，不能当成完整期望或证明优势。</span>
</aside>

原稿约 +0.35% 的量级只有用未舍入频率才对得上；用展示的 2.3% 与 1.8% 则约 +0.33%。原稿“同样 5 分钟 Theta，上午约 0.8%、最后一小时约 4%”同样只是参数依赖的粗估。它不能和上面这两个部分事件直接拼接，得出无条件买入必赚或必亏。需要同一合约、同一起点、全部路径和可执行报价的回放。

## 6. 我现在愿意保留的判断

- **H1 应收窄。** 普通 1 分钟波动没有明确下行优势；较大短时尾部有样本内线索。它不等于普遍的速度规律，更不等于 Put 的净收益优势。
- **凸性和尾部不能混称。** 大幅下行可能给 Put 大收益，但 Gamma 并不越深实值越大，常在平值附近较高；“尾部有回报”不是“尾部 Gamma 最大”。
- **H2 要改问法，H3 仍空白，H4 要带条件。** 隐波便宜与否取决于实际付价和之后发生什么；ETF 领先个股尚未测试；止盈必须和信号、期限、执行与目标函数一起定。
- **十分钟也不是免费。** 更短持仓可减少部分时间暴露，却可能增加周转成本；这里不能断言偏斜一定不重要。
- **最需要补的是前瞻记录。** 入场后的真实条件分布有没有改善，要靠本人当时理由和报价，而非四笔盈利倒推。仓位与止盈都要放进同一检验，不能只凭最大单收益率较低就定错。

## 7. 从想法到可执行的策略

### 7.1 先填满六个字段

| 项目     | 需要写清楚                       | 当前能确认的状态                               |
| -------- | -------------------------------- | ---------------------------------------------- |
| 交易类别 | 回落、急跌、新闻、隔夜分别定义   | 只有事后候选标签，真实逐笔动机未完整记录       |
| 入场条件 | 能由程序判断的句子；所需当时信息 | 原稿提出了方向，尚无已验证规则                 |
| 合约     | 到期、行权价、相对现价、流动性   | 逐笔合约已知，是否与判断配套尚需当时路径与报价 |
| 仓位     | 单笔预算、相关敞口、账户约束     | 图示权利金已知，完整账户及事前预算未知         |
| 出场     | 止盈、止损、时间止损、到期处理   | 20%–30% 是候选，未证明最优或当天统一执行       |
| 停做条件 | 当日预算、连续亏损、禁做状态     | 尚未在本材料中形成已执行的明确规则             |

### 7.2 每一项用什么数据来定

| 要回答的问题       | 数据                               | 方法                                           | 通过标准                                                 |
| ------------------ | ---------------------------------- | ---------------------------------------------- | -------------------------------------------------------- |
| 入场后是否更可能跌 | 当时理由、标的与期权路径           | 比较后续 1／5／10／30 分钟与同状态基准         | 对 Put，负的标的条件漂移或正的净策略收益；不能把符号写反 |
| 买哪张             | 完整日志、实际移动与用时、期权快照 | 同一入场重放候选行权价与到期日                 | 扣费、流动性及风险约束后有可重复改善，非凭实值虚值标签   |
| 买多少             | 盈亏分布、账户和共用敞口           | 一般凯利作参考，考虑不确定性、相关性与压力情景 | 参数不稳就不机械上公式仓位；370 不是通行证               |
| 什么时候走         | 每笔入场后的完整可执行期权报价     | 按日期／事件分训练验证，回放止盈止损与时间规则 | 样本外净收益和受约束效用，而非机械最大化近似 G           |
| 动态退出边界       | 信号、期权、报价、波动状态         | 贝叶斯更新与动态规划                           | 明确模型与终端条件，验证后再解释边界                     |
| 隐波变化值多少     | 同步标的和曲面快照                 | 完整 Greeks／重定价归因与稳健回归              | 残差不是纯 Vanna；控制 Vega、Theta、交叉项和报价误差     |
| ETF 是否领先 GOOGL | 同步秒级报价与交易时点             | 检验滞后并计入可执行 bid／ask、费用和延迟      | 样本外的可交易净改善，不是相关系数显著就够               |
| 卖盘是否成串       | 跳跃清单与更细订单数据             | 双向 Hawkes、稳健时段控制                      | 自激强弱可检验，止损因果需要额外识别                     |

### 7.3 顺序和每一步的通过条件

1. **定义。** 先写清类别、信号和失效条件；写不清的，不用事后盈利补成规则。
2. **记录。** 保存入场理由、标的、隐波、Greeks、bid／ask、后续路径、实际退出与未执行的候选退出。交接材料称 11 月 30 日夜已启动 QQQ 平值附近 44 张合约、每 10 秒一次的快照，等待首个交易时段；这是交接时的状态，**本篇没有重新启动采集或独立验证运行**。
3. **检验。** 用时间分隔的样本外数据比较，扣除价差和费用，检查多重比较、尾部、参数稳定性与共用风险。
4. **模拟。** 对通过的固定规则作模拟执行，不临场改口径；比较实际可执行结果与研究预期，失败时退回修正规则。
5. **资金决策。** 是否用真实资金、用多少，由我在研究之外另行决定；本篇不下单，也不把研究稿当成交易授权。

每一步不通过，就记录原因并回到前一步，不靠放宽标准让规则“过关”。

### 7.4 可以参考的方向：保留为待检验选择

- **短持有：** 可能减少部分时间和隔夜暴露，但周转、价差和噪声可能增加；不能只按持有分钟数推断净优势。
- **小幅慢回落：** 平值、略实值或价差组合是候选表达，需与虚值合约在同一信号下比较，不能先宣布哪种必胜。
- **快速大跌：** 若策略依赖少数大结果，小止盈可能截断收益；是否如此，必须用完整期权路径验证，不把“20% 必须不走”当定律。
- **分类记录：** 日内方向、快速尾部、新闻与隔夜分开记，再评估是否确实来自不同信号和风险来源。
- **先限制可承受损失：** 参数不可靠时，仓位需要为估计错误留余量。“连续十次全损仍可继续”可以是一项假设压力测试，不是我当前账户已经设定的风控。

## 附录 A：原稿 BS 两表原样保留与复算差异

以下是原稿的示意数，不是实时报价或成交价。原稿写 S=659、剩余日波动 1.4%，但没有把全部剩余分钟与第一表每种情景的重定价时刻统一列清。正文 4.3 改用明确的 390 分钟初始值，第一表移动均为 10 分钟后，平价为 30 分钟后。这里保留原数以便对照。

| 原稿 K | 价格  | Delta | 跌 0.15% | 跌 0.30% | 跌 0.60% | 涨 0.30% | 30 分钟不动 |
| ------ | ----- | ----- | -------- | -------- | -------- | -------- | ----------- |
| 663    | $6.01 | −0.67 | +11%     | +23%     | +48%     | −21%     | −2.2%       |
| 659    | $3.66 | −0.50 | +13%     | +28%     | +62%     | −26%     | −4.0%       |
| 657    | $2.74 | −0.41 | +14%     | +31%     | +70%     | −28%     | −5.2%       |
| 654    | $1.68 | −0.29 | +16%     | +36%     | +84%     | −32%     | −7.4%       |
| 650    | $0.78 | −0.16 | +18%     | +43%     | +107%    | −37%     | −11.2%      |

| 原稿到达 650 时间 | 659 Put           | 654 Put           |
| ----------------- | ----------------- | ----------------- |
| 10 分钟           | +167%，每张 +$609 | +253%，每张 +$425 |
| 2 小时            | +158%，每张 +$577 | +223%，每张 +$374 |
| 4 小时            | +150%，每张 +$547 | +185%，每张 +$309 |
| 收盘              | +146%，每张 +$534 | +139%，每张 +$232 |

明确参数后，起价差约 $0.01–$0.02；便宜合约的百分比对起价更敏感。比如 654P 10 分钟到 650，复算约 +250.4%、每张 +$424.68，与原稿 +253%、+$425 接近但不完全相同。不能靠舍入后的数反过来声称精确重现了原模型。

## 附录 B：数据、估算和实证边界

- **交易不是完整账户。** 一天四笔已平仓且全盈利；数量修订来源已注明。留仓不估浮盈，其他仓位不作假设；没有据此估胜率或实际账户收益。
- **原始动机不是事后标签。** 没有补造真实入场理由、既定风险预算、新闻触发或当时标的价；“659 配 654”是口述情景，不是成交时现价的独立核对。
- **标的研究不是期权回测。** 一年、一个市场阶段、253 完整日；首达有效 250 日。只用未复权分钟收盘，可能漏掉分钟内障碍触碰；无历史隐波、期权报价、GOOGL、价差、费用或可执行成交。
- **统计仍是探索。** 多个障碍、时限、条件和规则；高度相关的 QQQ／SPY不是两份独立证据。日内窗口重叠，按日 bootstrap 不解决全部跨日依赖；日内形态用全样本估计。样本内较窄的区间不是实盘优势确认。
- **估算不升级成事实。** 10 分钟成本量级、5 分钟 Theta、期权收益映射到标的 bp 和尾部频率乘回报均为示意；不能拼成完整净策略收益。
- **数学是条件模型。** Q/P 不混用；二点凯利、BS、CGMY、Hawkes 与最优停止各有假设。没有完成期权最优边界求解，没有新增采集或执行交易。

## 参考与方法来源

文献支持的是方法和条件，不证明这四笔交易有优势。

- Lee, S. S. & Mykland, P. A. (2008), _Jumps in Financial Markets: A New Nonparametric Test and Jump Dynamics_, **Review of Financial Studies 21(6), 2535–2563**。[期刊原文入口](https://doi.org/10.1093/rfs/hhm056)。
- Boudt, K., Croux, C. & Laurent, S. (2011), _Robust Estimation of Intraweek Periodicity in Volatility and Jump Detection_, **Journal of Empirical Finance 18(2), 353–367**。[期刊原文入口](https://doi.org/10.1016/j.jempfin.2010.11.005)。
- Carr, P., Geman, H., Madan, D. & Yor, M. (2002), _The Fine Structure of Asset Returns: An Empirical Investigation_, **Journal of Business 75(2), 305–332**。[出版方 DOI](https://doi.org/10.1086/338705)。旧 NYU PDF 地址不可用，不把它列成可读全文。
- Kelly, J. L. (1956), _A New Interpretation of Information Rate_, **Bell System Technical Journal 35(4), 917–926**。[原始论文 DOI](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x)。
- Ekström, E. & Lu, B. (2011), _Optimal Selling of an Asset under Incomplete Information_, **International Journal of Stochastic Analysis, 2011**。[原文 DOI](https://doi.org/10.1155/2011/543590)。
- Rodosthenous, N. & Zhang, H., _Beating the Omega Clock: An Optimal Stopping Problem with Random Time-Horizon under Spectrally Negative Lévy Models_。[作者预印本](https://arxiv.org/abs/1706.03724)。
- Rodosthenous, N. & Zhang, H., _When to Sell an Asset amid Anxiety about Drawdowns_。[作者预印本](https://arxiv.org/abs/2006.00282)。

基础研究材料为 2026-11-30 的私有研究报告、机器结果与原策略稿；其数据版本和完整修订记录保留在私有审阅包。**本篇已获作者确认公开；X 图文另行审阅确认。**

</div>
