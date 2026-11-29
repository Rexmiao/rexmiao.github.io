---
title: "Kelly Sizing: A Ceiling, Not a Target"
title_zh: 凯利公式：仓位的上限，不是目标
date: "2026-11-29"
description: The Kelly criterion from compounding wealth to the optimal fraction, with every symbol defined and full derivations one click away, and why estimation error, drawdowns, option payoffs, and correlation argue for sizing well below it.
description_zh: 从资金复利到最优仓位比例：正文给出凯利公式的结论并说明每个符号，完整推导可展开查看；并说明估计误差、回撤、期权损益和相关性为什么要求实际仓位明显低于它。
published: true
---

<div class="reflection-body" data-lang="en" lang="en" markdown="1">

## The Question Kelly Answers

A trading idea answers whether to take a position. Sizing answers how much of the account to put behind it. The Kelly criterion addresses only the second question: given an estimated edge, what fraction of capital per bet makes the account grow fastest over many repetitions?

It comes from J. L. Kelly Jr., ["A New Interpretation of Information Rate"](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x), _Bell System Technical Journal_ 35(4), 917–926, 1956. Kelly, working on information theory, showed that a gambler acting on a noisy private signal can grow capital at most at a rate equal to the information rate of that signal. [Edward O. Thorp](https://en.wikipedia.org/wiki/Edward_O._Thorp) later applied the idea to blackjack and then to investing.

> **About Thorp:** an American mathematician who used Kelly sizing for card counting in his 1962 book _Beat the Dealer_, and later applied the same reasoning to securities markets and fund management. His survey, ["The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market"](<https://doi.org/10.1016/S1872-0978(06)01009-X>) (_Handbook of Asset and Liability Management_, 2006, pp. 385–428), is a practical companion to Kelly's original paper.

Each step below states the formula and what it means. The full derivation sits in a collapsed section under each step for anyone who wants the proof. Every number is a hypothetical illustration, not a measured win rate or a trading result.

## The Symbols

| Symbol   | Name                | Meaning                                                                                                                                               |
| -------- | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| $$p$$    | Win probability     | Chance that one bet wins                                                                                                                              |
| $$q$$    | Loss probability    | $$q=1-p$$                                                                                                                                             |
| $$b$$    | Odds                | For each $1 staked, a win nets $$b$$ dollars of profit, excluding the stake; e.g. with $$b=2$$ a win returns the $1 stake plus $2 profit, $3 in total |
| $$a$$    | Loss fraction       | Share of the stake lost on a loss; $$a=1$$ loses the whole stake, $$a=0.5$$ means a stop limits the loss to half                                      |
| $$b/a$$  | Payoff ratio        | Gain on a win ÷ loss on a loss; equals the odds $$b$$ only when $$a=1$$                                                                               |
| $$f$$    | Fraction of capital | Share of the current account staked on each bet; any value                                                                                            |
| $$f^*$$  | **Kelly fraction**  | The particular $$f$$ that makes $$G(f)$$ largest; the star marks the optimum                                                                          |
| $$W_n$$  | Wealth              | Account value after $$n$$ bets; $$W_0$$ is the starting value                                                                                         |
| $$n$$    | Number of bets      | Total bets placed                                                                                                                                     |
| $$S$$    | Wins                | Number of winning bets, from "success"                                                                                                                |
| $$F$$    | Losses              | Number of losing bets, from "failure"; $$F=n-S$$                                                                                                      |
| $$G(f)$$ | Growth rate         | Average log growth of the account per bet                                                                                                             |
| $$c$$    | Multiple of Kelly   | Stake as a multiple of the Kelly fraction, $$f=c\,f^*$$; $$c=0.5$$ is half Kelly                                                                      |

The odds and the payoff ratio measure different things:

- **Odds** = net gain on a win ÷ **amount staked**
- **Payoff ratio** = net gain on a win ÷ **amount lost on a loss**

They differ only in the denominator, and they coincide in one special case. "Win nets" in the table is net profit, excluding the returned stake: a win actually returns the $1 stake plus $2 profit, $3 in total. (Some betting odds include the stake and would quote this as 3.0; in this note $$b$$ always means the net profit, 2.)

| Hypothetical case                        | Stake | Win nets | Loss costs | Odds | Payoff ratio |
| ---------------------------------------- | ----: | -------: | ---------: | ---: | -----------: |
| A loss costs the whole stake             |    $1 |       $2 |         $1 |    2 |            2 |
| A stop limits the loss to half the stake |    $1 |       $2 |      $0.50 |    2 |            4 |

In the first case, the amount lost equals the amount staked, so both denominators are $1 and the two numbers are the same. A long option held to expiry is like this: the most it can lose is the whole premium. In the second case they separate: the loss fraction is $$a=0.5$$, so the payoff ratio is $$b/a=2/0.5=4$$.

This matters in practice. Traders usually quote the payoff ratio as average gain ÷ average loss, which is $$b/a$$. This note derives two formulas; here are the results up front:

$$
\underbrace{f^*=p-\frac{q}{b}}_{\text{basic: }a=1\text{, a loss costs the stake}}
\qquad\qquad
\underbrace{f^*=\frac{p}{a}-\frac{q}{b}}_{\text{general: }a<1\text{, with a stop}}
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — first ask how much a loss costs, then pick the formula**

<span class="intuition-input">If a loss costs everything committed</span>, as with a long option held to expiry, use the basic formula on the left; the odds $$b$$ then equal the payoff ratio and can be entered directly. <span class="intuition-effect">If a loss costs only part of the stake</span>, as with a stock trade under a stop, use the general formula on the right and enter the odds $$b$$ and the loss fraction $$a$$ separately. <span class="intuition-limit">Entering the payoff ratio $$b/a$$ as $$b$$ in the basic formula gives the wrong size.</span> Setting $$a=1$$ turns the right-hand formula into the left.

</aside>

## Step 1: How Wealth Compounds

Steps 1 to 3 use the basic case $$a=1$$: a loss costs the whole amount staked. Staking a fraction $$f$$ of the current account, a win multiplies the account by $$1+bf$$ (the 1 is the account kept, $$bf$$ the profit as a share of it) and a loss multiplies it by $$1-f$$. After $$n$$ bets with $$S$$ wins and $$F$$ losses, in any order:

$$
W_n=W_0\,(1+bf)^{S}\,(1-f)^{F}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — gains and losses multiply, they do not add**

Each bet <span class="intuition-input">multiplies the account by a factor</span>. In a hypothetical case with $$b=1$$ and $$f=10\%$$, one win and one loss give $$1.1\times0.9=0.99$$: <span class="intuition-limit">a 1% loss even though wins and losses were equal in number</span>. Larger stakes make this drag worse: at $$f=50\%$$, one win and one loss give $$1.5\times0.5=0.75$$. <span class="intuition-effect">Sizing is about controlling this multiplicative drag.</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show a worked example</summary>

Start with $100, stake 10% of the current account each time, at odds $$b=1$$.

| Sequence         | Path                              |      End |
| ---------------- | --------------------------------- | -------: |
| Win, then loss   | $100 → $110 → $110 × 0.9          |      $99 |
| Loss, then win   | $100 → $90 → $90 × 1.1            |      $99 |
| 6 wins, 4 losses | $$100\times1.1^{6}\times0.9^{4}$$ | ≈$116.23 |

The order does not matter because each bet multiplies the account, and multiplication can be done in any order. Winning two more bets than it lost leaves the account up only about 16%.

</details>

## Step 2: Maximize the Log, Not the Average

The quantity to maximize is the average log growth per bet over many bets:

$$
G(f)=p\ln(1+bf)+q\ln(1-f).
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — the growth rate of a typical path**

<span class="intuition-input">The log of the account</span> grows by $$\ln(1+bf)$$ on each win and changes by $$\ln(1-f)$$, a negative number, on each loss. <span class="intuition-effect">$$G(f)$$ is the average of the two, weighted by how often each happens.</span> Over $$n$$ bets the account grows roughly like $$W_0e^{nG(f)}$$. If $$G(f)>0$$ the typical account grows; if $$G(f)<0$$ it shrinks, <span class="intuition-limit">even when each bet has a positive expected profit</span>.

</aside>

Why not maximize expected wealth instead? Its formula is

$$
\mathbb E[W_n]=W_0\bigl(1+(pb-q)f\bigr)^{n}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — the average can grow while almost everyone goes broke**

$$\mathbb E[W_n]$$ is the expected (average) wealth after $$n$$ bets. With a positive edge, <span class="intuition-input">it keeps rising as $$f$$ grows</span>, so it recommends staking everything. In a hypothetical bet with $$p=55\%$$ and $$b=1$$, staking 100% ten times gives expected wealth of $$1.1^{10}\approx2.59$$ times the start. <span class="intuition-limit">Yet the account survives only if all ten bets win, with probability $$0.55^{10}\approx0.25\%$$.</span> In the other 99.75% of cases it is zero. <span class="intuition-effect">Maximizing $$G(f)$$ targets the typical path instead.</span>

</aside>

The formula is correct. What fails is using it as the goal: it averages over every possible path, but one account travels only one path. When the same account is reinvested bet after bet and can be ruined, the quantity to maximize is the typical growth $$G(f)$$, not the average across paths.

<details class="reflection-derivation" markdown="1">
<summary>Show the derivations</summary>

**Where $$G(f)$$ comes from.** Because wealth is a product, taking logarithms turns it into a sum. Dividing by $$n$$ gives the average growth per bet, and over many bets the win share $$S/n$$ approaches $$p$$, by the law of large numbers:

$$
\frac{1}{n}\ln\frac{W_n}{W_0}
=\frac{S}{n}\ln(1+bf)+\frac{F}{n}\ln(1-f)
\;\xrightarrow[n\to\infty]{}\;
p\ln(1+bf)+q\ln(1-f).
$$

**Where $$\mathbb E[W_n]$$ comes from.** Each bet multiplies the account by a random factor $$X$$, equal to $$1+bf$$ with probability $$p$$ and $$1-f$$ with probability $$q$$. Take its average using $$p+q=1$$; then, because the bets are independent, the expectation of a product equals the product of the expectations:

$$
\begin{aligned}
\mathbb E[X]&=p(1+bf)+q(1-f)=(p+q)+(pb-q)f=1+(pb-q)f,\\
\mathbb E[W_n]&=W_0\,\mathbb E[X_1]\,\mathbb E[X_2]\cdots\mathbb E[X_n]=W_0\bigl(1+(pb-q)f\bigr)^{n}.
\end{aligned}
$$

**A check with two bets**, starting at $100 with $$p=55\%$$, $$b=1$$ and $$f=10\%$$: the formula gives $$100\times1.01^2=102.01$$, and listing all four outcomes gives the same.

| Outcome    | Probability | Account | Probability × account |
| ---------- | ----------: | ------: | --------------------: |
| Win, win   |      0.3025 |    $121 |               36.6025 |
| Win, loss  |      0.2475 |     $99 |               24.5025 |
| Loss, win  |      0.2475 |     $99 |               24.5025 |
| Loss, loss |      0.2025 |     $81 |               16.4025 |
| **Total**  |           1 |         |            **102.01** |

</details>

## Step 3: The Kelly Fraction

The Kelly fraction is the stake at the top of the growth curve:

$$
f^*=\frac{pb-q}{b}=p-\frac{q}{b}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — edge divided by odds**

The numerator <span class="intuition-input">$$pb-q$$ is the edge</span>: the expected net gain per $1 staked. <span class="intuition-effect">Dividing by the odds $$b$$ turns that edge into a fraction of capital.</span> At the Kelly fraction, adding a little more stake gains on wins exactly as much as it costs on losses; below it, adding stake helps, and above it, adding stake hurts. <span class="intuition-limit">A zero or negative result means no bet.</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

Set the derivative of $$G$$ to zero and solve. The third line uses $$p+q=1$$:

$$
\begin{aligned}
G'(f)&=\frac{pb}{1+bf}-\frac{q}{1-f}=0\\
pb(1-f)&=q(1+bf)\\
pb-q&=f\,(pb+qb)=f\,b\\
f^*&=\frac{pb-q}{b}=p-\frac{q}{b}.
\end{aligned}
$$

In the first line, $$pb/(1+bf)$$ is the extra growth from a slightly larger stake when the bet wins, weighted by $$p$$; $$q/(1-f)$$ is the extra damage when it loses, weighted by $$q$$. For the hypothetical 55%, 1:1 bet, adding one percentage point of stake changes the log growth as follows:

| Stake change | Extra gain on wins (× 55%) | Extra damage on losses (× 45%) | Net                |
| ------------ | -------------------------: | -----------------------------: | ------------------ |
| 5% → 6%      |                     +0.52% |                         −0.48% | Gain larger: add   |
| 10% → 11%    |                     +0.50% |                         −0.50% | Even: the optimum  |
| 15% → 16%    |                     +0.48% |                         −0.53% | Damage larger: cut |

As the stake grows, the gain from each extra point shrinks because $$1+bf$$ in the denominator grows, while the damage rises because $$1-f$$ shrinks toward an account wiped out. The derivative is the slope of a hill: uphill at 5%, downhill at 15%, flat at the top, 10%. The second derivative $$G''(f)=-\frac{pb^2}{(1+bf)^2}-\frac{q}{(1-f)^2}$$ is always negative, so this is a maximum and growth falls on both sides of it.

</details>

The worked examples (groups A–D, collapsed below) show:

- At even odds, the Kelly fraction is simply $$p-q$$: each extra point of win rate adds two points of stake.
- Higher odds raise the stake, but more slowly than the edge, because the stake is the edge divided by the odds.
- Bets with the same edge call for smaller stakes when the win rate is lower, because they lose more often and losing streaks are longer.
- With odds below 1, which is common in practice, the win rate must exceed a break-even level of $$1/(1+b)$$, or $$a/(a+b)$$ with a stop. At odds of 0.3, a 75% win rate sounds high but still loses money; break-even is about 77%.
- A zero or negative result means no bet.

<details class="reflection-derivation" markdown="1">
<summary>Show the worked examples (groups A–D)</summary>

Four groups of hypothetical inputs; the first three each change one thing at a time.

**A. Same odds ($$b=1$$), rising win rate:**

| Win rate $$p$$ | Odds $$b$$ | Edge $$pb-q$$ | Kelly $$f^*$$ |
| -------------: | ---------: | ------------: | ------------: |
|            50% |          1 |             0 |            0% |
|            55% |          1 |          0.10 |           10% |
|            60% |          1 |          0.20 |           20% |
|            70% |          1 |          0.40 |           40% |
|            80% |          1 |          0.60 |           60% |
|           100% |          1 |          1.00 |          100% |

**B. Same win rate (50%), rising odds:**

| Win rate $$p$$ | Odds $$b$$ | Edge $$pb-q$$ | Kelly $$f^*$$ |
| -------------: | ---------: | ------------: | ------------: |
|            50% |          1 |             0 |            0% |
|            50% |          2 |          0.50 |           25% |
|            50% |          3 |          1.00 |         33.3% |

A coin flip has no edge at even odds, but becomes worth betting when a win pays more than a loss costs. The stake rises more slowly than the edge, because it is the edge divided by the odds.

**C. Same edge (0.20), different combinations:**

| Win rate $$p$$ | Odds $$b$$ | Edge $$pb-q$$ | Kelly $$f^*$$ |
| -------------: | ---------: | ------------: | ------------: |
|            60% |          1 |          0.20 |           20% |
|            40% |          2 |          0.20 |           10% |
|            30% |          3 |          0.20 |          6.7% |

The three bets have the same expected gain per $1, yet the lower-win-rate, higher-odds versions call for smaller stakes. They lose more often, so losing streaks are longer.

**D. Odds below 1: win small, lose big**

In practice, odds of 1 are already generous. Many trades gain only a small fraction of the amount committed on a win but can lose all of it, such as selling an option spread for a small credit. Then $$b<1$$, and an edge requires a win rate above the break-even level $$1/(1+b)$$, where the edge is zero.

| Win rate $$p$$ | Odds $$b$$ | Break-even win rate $$1/(1+b)$$ | Edge $$pb-q$$ | Kelly $$f^*$$ | Verdict                  |
| -------------: | ---------: | ------------------------------: | ------------: | ------------: | ------------------------ |
|            60% |        0.5 |                           66.7% |         −0.10 |          −20% | Below break-even, no bet |
|          66.7% |        0.5 |                           66.7% |             0 |            0% | Break-even, no bet       |
|            70% |        0.5 |                           66.7% |          0.05 |           10% | Edge                     |
|            75% |        0.5 |                           66.7% |         0.125 |           25% | Edge                     |
|            75% |        0.3 |                           76.9% |        −0.025 |         −8.3% | Below break-even, no bet |
|          76.9% |        0.3 |                           76.9% |             0 |            0% | Break-even, no bet       |
|            80% |        0.3 |                           76.9% |          0.04 |         13.3% | Edge                     |
|            85% |        0.3 |                           76.9% |         0.105 |           35% | Edge                     |

A negative Kelly result mathematically means taking the other side of the bet; in practice it means not taking this trade, a stake of zero. At exactly break-even the edge is zero, so the trade is not worth its risk either.

Overestimating the win rate by a few points erases the edge, so low-odds trades are especially sensitive to estimation error.

**Where the break-even win rate comes from.** Break-even means the average gain equals the average loss: $$pb=q$$, so the edge is zero. Substituting $$q=1-p$$ gives $$pb+p=1$$, so $$p(1+b)=1$$ and $$p=1/(1+b)$$. At odds of 0.5, a win earns half what a loss costs, so it takes two wins per loss to break even: a win rate of 2/3. With a stop, a loss costs $$a$$ per $1, so the condition becomes $$pb=qa$$, and the same steps give $$p=a/(a+b)$$.

</details>

**Stock trades: small gains, but also small losses**

In stock trading a 20% gain is a good outcome, but a stop usually keeps a loss from costing the whole stake. Then $$b$$ and $$a$$ have to be read together with the general formula. Suppose a win gains 20% ($$b=0.2$$), the stop loses 10% ($$a=0.1$$), and the win rate is 40%: $$f^*=0.4/0.1-0.6/0.2$$ $$=4-3=100\%$$. The odds are only 0.2, but the payoff ratio $$b/a=2$$ still gives an edge: the break-even win rate is $$0.1/(0.1+0.2)\approx33.3\%$$, below 40%. The 100% is capital committed; only $$100\%\times0.1=10\%$$ of capital is actually at risk. Low odds alone do not rule a trade out; what matters is the gain relative to the loss.

The formula has no built-in cap: at a 100% win rate it says to stake everything, whatever the odds, because a bet that can never lose carries no ruin risk. A rule such as "never more than 60% even with a perfect win rate" is not part of Kelly's result; it is a practical limit added on top. The 60% figure is simply full Kelly for an 80% win rate at even odds (group A in the worked examples above).

### Generalization: Losing Only Part of the Stake

With a stop-loss, a losing bet may cost only a fraction $$a$$ of the amount committed, while a win still gains $$b$$ times it. A loss then multiplies the account by $$1-af$$, and the Kelly fraction becomes

$$
f^*=\frac{pb-qa}{ab}=\frac{p}{a}-\frac{q}{b}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — the committed amount is not the amount at risk**

<span class="intuition-input">With $$a=1$$</span>, a loss costs the whole stake and the result returns to $$f^*=p-q/b$$. Here the payoff ratio is $$b/a$$. In a hypothetical case with a 50% win rate, $$b=1$$, and a stop that limits losses to half the stake, $$a=0.5$$, the Kelly fraction is $$0.5/0.5-0.5/1=50\%$$ of capital committed. <span class="intuition-limit">But only $$50\%\times0.5=25\%$$ of capital is actually at risk.</span> <span class="intuition-effect">When $$a<1$$, the Kelly fraction and the maximum loss are different numbers.</span> The stop is also assumed to fill at its level; a gap through it makes $$a$$ larger than planned.

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

Replace the loss term $$\ln(1-f)$$ with $$\ln(1-af)$$ and repeat the steps of Step 3:

$$
\begin{aligned}
G(f)&=p\ln(1+bf)+q\ln(1-af)\\
G'(f)&=\frac{pb}{1+bf}-\frac{qa}{1-af}=0\\
pb(1-af)&=qa(1+bf)\\
pb-qa&=ab\,f\\
f^*&=\frac{pb-qa}{ab}=\frac{p}{a}-\frac{q}{b}.
\end{aligned}
$$

The fourth line uses $$p+q=1$$, as in Step 3.

</details>

## Step 4: How Fast the Best Fraction Grows

At even odds, $$b=1$$, the maximum growth rate and the number of bets needed to double the account, $$n_{\times2}$$, are

$$
G(f^*)=\ln 2+p\ln p+q\ln q,
\qquad
n_{\times2}\approx\frac{\ln 2}{G(f)}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — a small edge grows slowly**

The first expression is <span class="intuition-input">$$\ln 2$$ minus the entropy of a coin with win probability $$p$$</span>: the less random the outcome, the faster capital can grow. This is the link to Kelly's information-theory paper. The second gives <span class="intuition-effect">the number of bets needed to double the account</span> at any stake $$f$$. In the hypothetical 55%, 1:1 case, $$G(f^*)\approx0.50\%$$ per bet, so doubling takes about 138 bets; at half Kelly it takes about 185. <span class="intuition-limit">A 10% edge per bet still compounds into only half a percent of typical growth per bet.</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

At even odds the Kelly fraction is $$f^*=p-q$$. Using $$p+q=1$$, $$1+f^*=(p+q)+p-q$$ $$=2p$$ and $$1-f^*=(p+q)-p+q$$ $$=2q$$. Substitute into $$G$$ and split each log with $$\ln(xy)=\ln x+\ln y$$. For the doubling time, the account grows like $$W_0e^{nG}$$, so set $$e^{nG}=2$$ and take logs:

$$
\begin{aligned}
G(f^*)&=p\ln(2p)+q\ln(2q)=(p+q)\ln2+p\ln p+q\ln q=\ln 2+p\ln p+q\ln q,\\
e^{\,n_{\times2}G(f)}&=2
\;\Longrightarrow\;
n_{\times2}\approx\frac{\ln 2}{G(f)}.
\end{aligned}
$$

Two extreme cases check the first formula. At $$p=50\%$$, $$G=\ln2+2\times0.5\ln0.5=0$$: no edge, no growth. At $$p=100\%$$, both $$p\ln p$$ and $$q\ln q$$ are zero (the second as a limit), so $$G=\ln2$$: the account doubles every bet, because it stakes everything and always wins. The doubling time is approximate because $$W_0e^{nG}$$ describes the typical path; a particular run can be faster or slower.

</details>

## Step 5: Why Full Kelly Is Too Much

Staking a multiple $$c$$ of the Kelly fraction keeps approximately this share of the maximum growth:

$$
G(c\,f^*)\approx c\,(2-c)\,G(f^*).
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — the growth curve is a hill**

The top of the hill is Kelly, $$c=1$$. <span class="intuition-effect">Half Kelly, $$c=0.5$$, keeps about 75% of the maximum growth</span>; $$c=1.5$$ also keeps about 75% but with more risk; <span class="intuition-limit">$$c=2$$ brings growth to about zero</span>. The formula needs no knowledge of $$p$$ or $$b$$: <span class="intuition-input">the multiple of Kelly alone</span> tells what share of the maximum growth remains.

</aside>

"Two times Kelly" means staking twice the Kelly fraction. For the hypothetical 55%, 1:1 bet, full Kelly is 10%, half Kelly 5%, and two times Kelly 20%. The growth curve is roughly a symmetric hill: zero growth at a zero stake, a peak at Kelly, and back to about zero near twice Kelly. Over-betting and under-betting by the same proportion cost about the same growth, but over-betting carries far more risk, so the safer side is below Kelly.

In short: **with a negative edge, any stake loses; with a positive edge, too large a stake loses too.** "Long run" means many repetitions; over a short stretch, luck can go either way.

<details class="reflection-derivation" markdown="1">
<summary>Show the stake and outcome tables</summary>

Exact values for the hypothetical 55%, 1:1 bet; the exact zero of the growth curve falls at about 19.9%:

| Stake | Multiple of Kelly | Growth per bet | Bets to double |
| ----: | ----------------: | -------------: | -------------: |
|  2.5% |              0.25 |         0.219% |           ≈317 |
|    5% |              0.50 |         0.375% |           ≈185 |
|   10% |              1.00 |         0.501% |           ≈138 |
|   15% |              1.50 |         0.374% |           ≈186 |
|   20% |              2.00 |        −0.014% |          never |

The sign of the edge and the size of the stake together decide the long-run result:

| Edge     | Stake                           | Long-run result                           |
| -------- | ------------------------------- | ----------------------------------------- |
| Negative | Any stake above zero            | Shrinks; the larger the stake, the faster |
| Positive | Between zero and about 2× Kelly | Grows; fastest at Kelly                   |
| Positive | About 2× Kelly                  | Roughly flat                              |
| Positive | Above about 2× Kelly            | Shrinks despite the edge                  |

</details>

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

**A parabola for $$G$$.** For small $$u$$, $$\ln(1+u)\approx u-u^2/2$$; for example $$\ln1.1=0.0953$$ against $$0.1-0.005=0.095$$, and $$\ln0.9=-0.1054$$ against $$-0.1-0.005=-0.105$$. Apply it to the win term with $$u=bf$$ and to the loss term with $$u=-f$$, and collect the $$f$$ and $$f^2$$ terms. Write $$k=pb-q$$ for the edge and $$V=pb^2+q$$ for the coefficient of the squared term.

**The top of the parabola.** Its slope $$k-Vf$$ is zero at $$f^*\approx k/V$$. Substituting back gives the height $$k^2/(2V)$$.

**A multiple of Kelly.** Substitute $$f=ck/V$$ and factor out $$k^2/(2V)$$, which is the height $$G(f^*)$$:

$$
\begin{aligned}
G(f)&\approx p\Bigl(bf-\frac{b^2f^2}{2}\Bigr)+q\Bigl(-f-\frac{f^2}{2}\Bigr)=k\,f-\frac{V}{2}\,f^2,\\
G(f^*)&\approx k\,\frac{k}{V}-\frac{V}{2}\Bigl(\frac{k}{V}\Bigr)^2=\frac{k^2}{V}-\frac{k^2}{2V}=\frac{k^2}{2V},\\
G(c\,f^*)&\approx k\,\frac{ck}{V}-\frac{V}{2}\Bigl(\frac{ck}{V}\Bigr)^2=\frac{k^2}{2V}\,(2c-c^2)=c\,(2-c)\,G(f^*).
\end{aligned}
$$

**A numerical check.** For the 55%, 1:1 bet, the Kelly fraction is $$f^*=p-q/b$$ $$=0.55-0.45/1=10\%$$, and $$k=0.1$$, $$V=0.55+0.45=1$$, so the parabola is $$G\approx0.1f-f^2/2$$. Plugging in the Kelly fraction $$f^*=10\%$$ gives $$0.01-0.005=0.5\%$$. Comparing the approximation with the exact $$G$$:

| Stake | Approximation $$0.1f-f^2/2$$ | Exact $$G(f)$$ |
| ----: | ---------------------------: | -------------: |
|    5% |                       0.375% |         0.375% |
|   10% |                       0.500% |         0.501% |
|   20% |                            0 |        −0.014% |

The error grows with the stake but stays small across the range people actually use.

**Why a negative edge always loses.** $$G(0)=0$$, the slope of $$G$$ at zero equals the edge $$pb-q$$, and $$G''<0$$ everywhere, so $$G$$ curves downward. With $$pb-q<0$$, the curve starts at zero and only goes down, so every positive stake has $$G(f)<0$$.

</details>

## Step 6: Estimation Error

The inputs $$p$$ and $$b$$ are estimates. Suppose the hypothetical bet's true win rate is 52% rather than 55%. The correct Kelly size is then 4%, and staking 10% is 2.5 times Kelly:

$$
G(10\%\mid p=52\%)=0.52\ln1.1+0.48\ln0.9\approx-0.10\%.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — a three-point mistake flips the sign**

The <span class="intuition-input">same 10% stake</span> that grew at 0.50% per bet under the assumed 55% win rate <span class="intuition-limit">shrinks the typical account by about 0.10% per bet</span> when the true rate is 52%. The edge is still positive, $$0.52-0.48=0.04$$, yet the account tends to shrink. <span class="intuition-effect">Sizing below Kelly leaves room for this kind of error.</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show the calculation step by step</summary>

1. **The true Kelly fraction.** At even odds, $$f^*=p-q$$ $$=0.52-0.48=4\%$$.
2. **How many times Kelly.** $$10\%\div4\%=2.5$$: what looks like full Kelly is actually 2.5 times Kelly.
3. **Substitute into the growth rate.** With $$p=0.52$$, $$q=0.48$$, $$b=1$$, $$f=0.1$$: $$G=0.52\ln1.1+0.48\ln0.9$$. Using $$\ln1.1\approx0.09531$$ and $$\ln0.9\approx-0.10536$$, the win term is $$0.52\times0.09531$$ $$\approx+0.04956$$ and the loss term is $$0.48\times(-0.10536)$$ $$\approx-0.05057$$. Their sum is about $$-0.00101$$, or $$-0.10\%$$ per bet.
4. **Compare with the assumed 55%.** The same stake gives $$0.55\times0.09531$$ $$-0.45\times0.10536$$ $$\approx0.05242-0.04741$$ $$\approx+0.50\%$$.

| Win rate      | Kelly fraction | 10% as a multiple of Kelly | Growth per bet |
| ------------- | -------------: | -------------------------: | -------------: |
| 55% (assumed) |            10% |                         1× |         +0.50% |
| 52% (true)    |             4% |                       2.5× |     **−0.10%** |

The edge is still positive, but 2.5 times Kelly is past the roughly two-times line in Step 5, where a positive edge with too large a stake loses. A cross-check with Step 5: $$c(2-c)=2.5\times(-0.5)$$ $$=-1.25$$, and the maximum growth at a 52% win rate is $$\ln2+0.52\ln0.52$$ $$+0.48\ln0.48\approx0.08\%$$, so the approximation gives $$-1.25\times0.08\%\approx-0.10\%$$, matching the direct result.

</details>

## Step 7: Drawdowns

Even with correct inputs, Kelly paths are rough. Let $$W_t$$ be the account value at time $$t$$ and $$x$$ a fraction between 0 and 1, such as 0.5 for losing half. In the continuous approximation, staking $$c$$ times Kelly with $$0<c<2$$, the probability that the account ever falls to $$x$$ times its starting value is

$$
\Pr\Bigl(\min_t W_t\le x\,W_0\Bigr)=x^{\,2/c-1}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — half Kelly cuts drawdown risk sharply**

$$\min_t W_t$$ is the lowest the account ever reaches. At <span class="intuition-input">full Kelly, $$c=1$$</span>, the exponent is 1, so the probability simply equals $$x$$, whatever the edge: a 50% chance of ever halving the account and a 30% chance of ever falling to 30% of the start. At <span class="intuition-effect">half Kelly the exponent is 3</span>: about 12.5% and 2.7%. At a quarter Kelly the exponent is 7: about 0.8% and 0.02%. <span class="intuition-limit">This assumes smooth, continuously rebalanced returns; gaps and fat tails make real drawdowns worse.</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>Show the drawdown table</summary>

| Stake         | Ever down 50% | Ever down 70% |
| ------------- | ------------: | ------------: |
| Full Kelly    |           50% |           30% |
| Half Kelly    |         12.5% |          2.7% |
| Quarter Kelly |          0.8% |         0.02% |

</details>

As $$c$$ approaches 2, the exponent $$2/c-1$$ approaches 0 and $$x^{2/c-1}$$ approaches 1 for every $$x$$. From $$c=2$$ upward, the probability is 1: any drawdown, however deep, eventually happens. This matches Step 5, where growth stops being positive at about two times Kelly.

Half Kelly gives up about a quarter of the growth rate and removes most of the deep-drawdown risk. That is why I treat Kelly as a ceiling and plan to size at half of it or less.

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

**Set-up.** Use the continuous model of Step 8: the risky asset has expected return $$\mu$$ and volatility $$\sigma$$, the risk-free rate is $$r$$, and returns are measured in excess of $$r$$. The log of the account, $$Y_t=\ln(W_t/W_0)$$, starts at 0 and moves like a random walk with a steady upward drift $$\nu$$, its long-run growth rate per unit time, and a volatility $$s$$. For a stake $$f$$, $$\nu=f(\mu-r)-f^2\sigma^2/2$$ and $$s=f\sigma$$.

**A classical result.** For such a walk with $$\nu>0$$, the probability of ever falling a distance $$y>0$$ below the start is $$e^{-2\nu y/s^2}$$.

**From "falls to $$x$$ times" to a log distance.** The account at $$x W_0$$ means $$Y_t=\ln x$$, which is negative for $$x<1$$, so the distance below the start is $$y=-\ln x$$; for example $$-\ln0.5\approx0.693$$. Substituting and using $$e^{\lambda\ln x}=x^{\lambda}$$:

$$
e^{-2\nu y/s^2}=e^{(2\nu/s^2)\ln x}=x^{\,2\nu/s^2}.
$$

**The exponent at $$c$$ times Kelly.** Write $$\kappa =(\mu-r)^2/\sigma^2$$ and $$f=c(\mu-r)/\sigma^2$$. Then $$\nu=\kappa (c-c^2/2)$$ $$=\tfrac{\kappa }{2}c(2-c)$$ and $$s^2=f^2\sigma^2=\kappa c^2$$, so $$2\nu/s^2=(2c-c^2)/c^2$$ $$=2/c-1$$. $$\kappa $$ cancels, which is why the result depends only on the multiple of Kelly and not on the size of the edge. At full Kelly the exponent is 1; for example, with a 6% excess return and 20% volatility, $$f=150\%$$, $$\nu=4.5\%$$, $$s=30\%$$ and $$2\nu/s^2=0.09/0.09=1$$.

**Why the probability is 1 from $$c=2$$.** The drift $$\nu=\tfrac{\kappa }{2}c(2-c)$$ is zero at $$c=2$$ and negative above it, the same $$c(2-c)$$ factor as in Step 5. A walk with no drift revisits every level, and one with negative drift heads down without limit, so every level below the start is eventually reached. For $$c>2$$ the formula $$x^{2/c-1}$$ would exceed 1, which shows it no longer applies there.

</details>

## Step 8: Continuous Returns

For a position with expected return $$\mu$$, volatility $$\sigma$$, and a risk-free rate $$r$$, holding a fraction $$f$$ in the risky asset, the approximate log growth rate $$g(f)$$ and the Kelly fraction are

$$
g(f)=r+f(\mu-r)-\frac{\sigma^2}{2}f^2,
\qquad
f^*=\frac{\mu-r}{\sigma^2}.
$$

<aside class="reflection-intuition" markdown="1">

**Intuition — volatility is penalized by its square**

Exposure earns <span class="intuition-input">the excess return $$\mu-r$$</span> but pays <span class="intuition-limit">a volatility drag of $$\sigma^2f^2/2$$</span>. In a hypothetical case with a 6% excess return and 20% volatility, $$f^*=0.06/0.04=150\%$$, meaning leverage. Doubling volatility to 40% cuts it to 37.5%. <span class="intuition-effect">A small change in volatility moves the answer a lot, and a small error in the expected return moves it even more.</span>

</aside>

Expected returns are especially hard to estimate. A one-point error in $$\mu-r$$ in that example changes the suggested size by 25 percentage points. This is another reason to treat the formula as a ceiling.

<details class="reflection-derivation" markdown="1">
<summary>Show the derivation</summary>

$$g(f)$$ is a parabola in $$f$$, so its maximum is where its slope is zero:

$$
g'(f)=(\mu-r)-\sigma^2 f=0
\;\Longrightarrow\;
f^*=\frac{\mu-r}{\sigma^2}.
$$

The $$-\sigma^2f^2/2$$ term is the volatility drag: with returns that swing up and down, the log of wealth grows more slowly than the average return, by half the variance of the position. The approximation assumes returns close to normal and leverage that can be adjusted continuously.

</details>

## Options and Correlated Positions

A long option has a known maximum loss, the premium, but a skewed payoff, and the probability of a large payoff on a short-dated option is especially hard to estimate. In practice I start from a loss budget: decide the most of the account I am willing to lose if the premium goes to zero, then count contracts from it.

$$
N=\left\lfloor\frac{L\,W}{P\,m}\right\rfloor.
$$

Here $$N$$ is the number of contracts, $$W$$ is account value, $$L$$ is the loss budget as a fraction of $$W$$, $$P$$ is the premium per share, $$m$$ is the contract multiplier, and $$\lfloor\cdot\rfloor$$ rounds down.

<aside class="reflection-intuition" markdown="1">

**Intuition — size the loss first, then count contracts**

<span class="intuition-input">Account value times the loss budget</span> sets the dollars at risk; <span class="intuition-effect">dividing by the premium per contract</span> gives the number of contracts. In a hypothetical account of $100,000 with a 1% budget and a $2.50 premium on a 100-share contract, $$N=\lfloor 1{,}000/250\rfloor=4$$ contracts. <span class="intuition-limit">The budget caps the loss if the option expires worthless; it says nothing about whether the trade has an edge.</span> If a Kelly estimate exists, it should be a ceiling on $$L$$, not a reason to raise it.

</aside>

Correlation also has to be counted. A put on QQQ and a put on SPY are not two independent bets; they are close to one bet expressed twice. Sizing each one at its own Kelly fraction roughly doubles the real exposure. With several assets, the formula becomes a vector equation, $$f^*=\Sigma^{-1}(\mu-r\mathbf 1)$$: $$f^*$$ is the vector of position sizes, $$\mu$$ the vector of expected returns, $$\mathbf 1$$ a vector of ones, $$\Sigma$$ the covariance matrix and $$\Sigma^{-1}$$ its inverse, and small errors in $$\Sigma$$ can produce large, unstable positions. Combining correlated positions into one budget is the simpler and more robust habit.

## Takeaways: How Kelly Helps a Trade

The derivations matter less than what they change in practice. These are the points I take from them.

1. **Sizing is a separate decision from direction.** A good idea sized badly can still damage the account. Kelly turns sizing into an explicit calculation instead of a feeling.
2. **No estimated edge, no position.** Kelly forces me to write down a win rate $$p$$, odds $$b$$ and loss fraction $$a$$. If the edge $$pb-qa$$ is zero or negative, the size is zero, however convincing the story.
3. **Kelly is a ceiling, not a target.** The inputs are estimates, and over-betting costs far more than under-betting. Past about two times Kelly a real edge still shrinks the account, and a few points of overconfidence in the win rate are enough to get there. Half Kelly keeps about three-quarters of the growth while cutting the chance of ever halving the account from 50% to about 12.5%.
4. **Know how a loss behaves.** A position that can lose everything committed, like a long option, uses the basic formula. One with a stop uses the general formula, and the amount committed is not the amount at risk.
5. **Count correlated positions as one bet.** QQQ and SPY puts share most of their risk, so they share one budget.
6. **A low payoff ratio needs a high, reliable win rate.** When a win earns less than a loss costs, $$b/a<1$$, the break-even win rate $$a/(a+b)$$ is above 50%, the margin between an edge and a loss is thin, and estimation error matters most. Low odds with a tight stop can still have a comfortable edge, as the stock example shows.

How I would use it on a trade. The example uses the hypothetical stock trade above, a $100,000 account $$W$$, and a loss budget $$L=5\%$$ of the account per trade idea:

1. **Estimate the inputs from recorded trades**, and note how many trades they rest on.
   - Formula: $$p=S/n$$; $$b$$ = average gain ÷ amount committed; $$a$$ = average loss ÷ amount committed.
   - Example: 40 wins in 100 trades gives $$p=40\%$$; an average gain of 20% gives $$b=0.2$$; a 10% stop gives $$a=0.1$$.
2. **Check the edge**, and stop if it is not positive.
   - Formula: edge $$=pb-qa>0$$, equivalently $$p>a/(a+b)$$.
   - Example: $$0.4\times0.2-0.6\times0.1$$ $$=0.02>0$$; the break-even win rate is $$0.1/0.3=33.3\%$$, below 40%.
3. **Compute the Kelly fraction.**
   - Formula: $$f^*=p/a-q/b$$.
   - Example: $$0.4/0.1-0.6/0.2$$ $$=100\%$$ of the account committed.
4. **Take half Kelly or less.**
   - Formula: $$f=c\,f^*$$, with $$c\le0.5$$.
   - Example: $$0.5\times100\%=50\%$$, or $50,000 committed.
5. **Convert to money at risk** and compare it with the loss budget.
   - Formula: risk $$=a\,f\le L$$; in dollars, $$a\,f\,W$$.
   - Example: $$0.1\times50\%=5\%$$, or $5,000, within $$L=5\%$$.
6. **Add the risk of correlated positions already held**; if the total exceeds the budget, cut the new position.
   - Formula: $$\sum_i a_i f_i\le L$$, where $$a_i f_i$$ is each position's risk as a share of the account and the sum runs over positions that share the same risk, such as index puts. New $$f=(L-\text{existing risk})/a$$.
   - Example: with 2% of correlated risk already held, the total would be 7%, above 5%, so the new position may risk only 3%: $$f=3\%/0.1=30\%$$.
7. **Recheck as new trades are recorded**; recompute, and cut size if the estimates deteriorate.
   - Formula: repeat steps 1–6 with the updated $$p$$, $$b$$ and $$a$$.
   - Example: if $$p$$ falls to 33%, the edge is $$0.33\times0.2-0.67\times0.1$$ $$\approx-0.001<0$$, so no new position.
     Kelly does not create an edge or tell me which trades to take. Its value is discipline: it makes the size depend on an explicit estimate, and it shows how quickly overconfidence in that estimate turns into damage.

</div>

<div class="reflection-body" data-lang="zh" lang="zh-CN" markdown="1" hidden>

## 凯利公式回答的是什么问题

交易想法决定"做不做"，仓位决定"下多少"。凯利公式只回答第二个问题：给定一个估计的优势，每笔投入总资金的多大比例，能让账户在多次重复后增长最快？

它出自 J. L. Kelly Jr. 1956 年的论文[《A New Interpretation of Information Rate》](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x)，发表于《贝尔系统技术期刊》（_Bell System Technical Journal_）第 35 卷第 4 期，第 917–926 页。Kelly 当时研究信息论，证明一个根据带噪声内幕信号下注的赌徒，资金能达到的最大增长率正好等于这个信号的信息率。后来 [Edward O. Thorp（爱德华·索普）](https://zh.wikipedia.org/wiki/%E7%88%B1%E5%BE%B7%E5%8D%8E%C2%B7%E7%B4%A2%E6%99%AE)把它用到 21 点，再用到投资上。

> **关于索普：** 美国数学家。他在 1962 年的著作《击败庄家》（_Beat the Dealer_）里，把凯利仓位用于 21 点算牌，后来又把同样的思路用到证券市场和基金管理上。他的综述[《The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market》](<https://doi.org/10.1016/S1872-0978(06)01009-X>)（_Handbook of Asset and Liability Management_，2006 年，第 385–428 页）是 Kelly 原始论文的实用补充。

下面每一步先给出公式和它的含义，完整推导放在每步下方的折叠区块里，想看证明的读者可以点开。所有数字都是假设举例，不是实测胜率，也不是交易结果。

## 符号

| 符号     | 名称         | 含义                                                                                                      |
| -------- | ------------ | --------------------------------------------------------------------------------------------------------- |
| $$p$$    | 胜率         | 一笔下注赢的概率                                                                                          |
| $$q$$    | 败率         | $$q=1-p$$                                                                                                 |
| $$b$$    | 赔率         | 每下注 1 美元，赢时净赚 $$b$$ 美元（不含本金）。例如 $$b=2$$：赢时拿回本金 1 美元加利润 2 美元，共 3 美元 |
| $$a$$    | 亏损比例     | 输时亏掉下注额的比例。$$a=1$$：输就亏光这笔本金；$$a=0.5$$：止损只亏一半                                  |
| $$b/a$$  | 盈亏比       | 赢时赚的 ÷ 输时亏的；只有 $$a=1$$ 时才等于赔率 $$b$$                                                      |
| $$f$$    | 资金比例     | 每笔投入当前账户的比例，可以是任意值                                                                      |
| $$f^*$$  | **凯利仓位** | 让 $$G(f)$$ 最大的那一个 $$f$$；星号表示"最优值"                                                          |
| $$W_n$$  | 资金         | 下注 $$n$$ 次后的账户金额；$$W_0$$ 是起始金额                                                             |
| $$n$$    | 下注次数     | 一共下注多少次                                                                                            |
| $$S$$    | 赢的次数     | 取自英文 Success                                                                                          |
| $$F$$    | 输的次数     | 取自英文 Failure；$$F=n-S$$                                                                               |
| $$G(f)$$ | 增长率       | 账户每笔的平均对数增长                                                                                    |
| $$c$$    | 凯利倍数     | 仓位是凯利仓位的几倍，$$f=c\,f^*$$；$$c=0.5$$ 即半凯利                                                    |

赔率和盈亏比衡量的东西不一样：

- **赔率** = 赢时净赚的钱 ÷ **下注的钱**
- **盈亏比** = 赢时净赚的钱 ÷ **输时亏的钱**

两者只是分母不同，只在一种特殊情况下相等。下表的"赢时净赚"都是净利润，不含拿回的本金：赢时实际拿回的是本金 1 美元加利润 2 美元，共 3 美元。（有些博彩赔率把本金也算进去，写成 3.0；本文的 $$b$$ 一律指净利润，即 2。）

| 假设情形             |   下注 | 赢时净赚 | 输时亏损 | 赔率 | 盈亏比 |
| -------------------- | -----: | -------: | -------: | ---: | -----: |
| 输就亏光这笔本金     | 1 美元 |   2 美元 |   1 美元 |    2 |      2 |
| 止损只亏下注额的一半 | 1 美元 |   2 美元 | 0.5 美元 |    2 |      4 |

第一种情形，输时亏的正好是下注的全部，两个分母都是 1 美元，所以是同一个数。买期权放到到期，就是这种情况：最多亏掉全部权利金。第二种情形两者就分开了：这里亏损比例 $$a=0.5$$，盈亏比是 $$b/a=2/0.5=4$$。

这一点在实战中很要紧。交易里常说的盈亏比，一般指平均赚的钱 ÷ 平均亏的钱，也就是 $$b/a$$。本文会推导两个公式，先把结论放在这里：

$$
\underbrace{f^*=p-\frac{q}{b}}_{\text{基本公式：}a=1\text{，输就亏光}}
\qquad\qquad
\underbrace{f^*=\frac{p}{a}-\frac{q}{b}}_{\text{推广公式：}a<1\text{，有止损}}
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：先判断输的时候亏多少，再选公式**

<span class="intuition-input">输了会亏光投入的钱</span>，比如买期权放到到期，用左边的基本公式；这时赔率 $$b$$ 就等于盈亏比，可以直接填。<span class="intuition-effect">输了只亏一部分</span>，比如带止损的股票交易，用右边的推广公式，分别填赔率 $$b$$ 和亏损比例 $$a$$。<span class="intuition-limit">如果把盈亏比 $$b/a$$ 直接当成 $$b$$ 填进基本公式，算出的仓位会出错。</span>令 $$a=1$$，右边就变回左边。

</aside>

## 第一步：资金怎么复利

第一步到第三步先看基本情形 $$a=1$$：输就亏光投入的钱。每次投入当前账户的 $$f$$，赢一次账户乘以 $$1+bf$$（"1"是保住的账户，"$$bf$$"是赚到的比例），输一次账户乘以 $$1-f$$。下注 $$n$$ 次，其中赢 $$S$$ 次、输 $$F$$ 次，不论先后顺序：

$$
W_n=W_0\,(1+bf)^{S}\,(1-f)^{F}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：盈亏是相乘的，不是相加的**

每一笔都<span class="intuition-input">把账户乘上一个系数</span>。假设 $$b=1$$、$$f=10\%$$，赢一次再输一次是 $$1.1\times0.9=0.99$$：<span class="intuition-limit">输赢次数一样，账户却少了 1%</span>。仓位越大，这个损耗越严重：$$f=50\%$$ 时，一赢一输是 $$1.5\times0.5=0.75$$。<span class="intuition-effect">仓位管理，管的就是这种相乘带来的损耗。</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：算一个例子</summary>

起始 100 美元，每次投入当前账户的 10%，赔率 $$b=1$$。

| 顺序             | 过程                              |           结果 |
| ---------------- | --------------------------------- | -------------: |
| 先赢后输         | 100 → 110 → 110 × 0.9             |        99 美元 |
| 先输后赢         | 100 → 90 → 90 × 1.1               |        99 美元 |
| 赢 6 次、输 4 次 | $$100\times1.1^{6}\times0.9^{4}$$ | 约 116.23 美元 |

先后顺序不影响结果，因为每一笔都是乘一个系数，乘法可以交换顺序。赢的次数比输的多 2 次，账户却只涨了约 16%。

</details>

## 第二步：最大化对数，而不是平均值

要最大化的，是下注很多次时每笔的平均对数增长：

$$
G(f)=p\ln(1+bf)+q\ln(1-f).
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：典型路径的增长速度**

<span class="intuition-input">账户的对数</span>每赢一次增加 $$\ln(1+bf)$$，每输一次变化 $$\ln(1-f)$$（这是负数）。<span class="intuition-effect">$$G(f)$$ 就是两者按出现频率加权的平均。</span>下注 $$n$$ 次后，账户大约按 $$W_0e^{nG(f)}$$ 增长。$$G(f)>0$$，典型账户会增长；$$G(f)<0$$，典型账户会缩水，<span class="intuition-limit">哪怕每一笔的期望利润都是正的</span>。

</aside>

为什么不直接最大化期望资金？它的公式是

$$
\mathbb E[W_n]=W_0\bigl(1+(pb-q)f\bigr)^{n}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：平均值在涨，几乎所有人却输光了**

$$\mathbb E[W_n]$$ 是下注 $$n$$ 次后资金的期望值（平均值）。只要有正优势，<span class="intuition-input">它就随 $$f$$ 增大一直上升</span>，等于建议全部押上。假设 $$p=55\%$$、$$b=1$$，每次押 100%、连押十次，期望资金是起始的 $$1.1^{10}\approx2.59$$ 倍。<span class="intuition-limit">但只有十次全赢账户才活下来，概率是 $$0.55^{10}\approx0.25\%$$</span>；其余 99.75% 的情况都归零。<span class="intuition-effect">最大化 $$G(f)$$，瞄准的是典型路径。</span>

</aside>

公式本身没有错，错的是拿它当目标：它是所有可能路径的平均，可是一个账户只会走其中一条路径。同一个账户反复下注、滚动复利、又可能破产时，该最大化的是典型增长 $$G(f)$$，而不是各条路径的平均值。

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

**$$G(f)$$ 是怎么来的。** 资金是连乘，取对数就变成相加；再除以 $$n$$，就是每笔的平均增长。下注次数足够多时，赢的比例 $$S/n$$ 会趋近 $$p$$（大数定律）：

$$
\frac{1}{n}\ln\frac{W_n}{W_0}
=\frac{S}{n}\ln(1+bf)+\frac{F}{n}\ln(1-f)
\;\xrightarrow[n\to\infty]{}\;
p\ln(1+bf)+q\ln(1-f).
$$

**$$\mathbb E[W_n]$$ 是怎么来的。** 每一笔都把账户乘以一个随机系数 $$X$$：概率 $$p$$ 时为 $$1+bf$$，概率 $$q$$ 时为 $$1-f$$。先用 $$p+q=1$$ 算它的平均值；再因为各笔相互独立，乘积的期望等于期望的乘积：

$$
\begin{aligned}
\mathbb E[X]&=p(1+bf)+q(1-f)=(p+q)+(pb-q)f=1+(pb-q)f,\\
\mathbb E[W_n]&=W_0\,\mathbb E[X_1]\,\mathbb E[X_2]\cdots\mathbb E[X_n]=W_0\bigl(1+(pb-q)f\bigr)^{n}.
\end{aligned}
$$

**用两笔下注验算：** 起始 100 美元，$$p=55\%$$、$$b=1$$、$$f=10\%$$。公式给出 $$100\times1.01^2=102.01$$，把四种结果逐一列出来也是一样：

| 结果     |   概率 |     账户 | 概率 × 账户 |
| -------- | -----: | -------: | ----------: |
| 赢赢     | 0.3025 | 121 美元 |     36.6025 |
| 赢输     | 0.2475 |  99 美元 |     24.5025 |
| 输赢     | 0.2475 |  99 美元 |     24.5025 |
| 输输     | 0.2025 |  81 美元 |     16.4025 |
| **合计** |      1 |          |  **102.01** |

</details>

## 第三步：凯利仓位

凯利仓位就是增长曲线最高点对应的仓位：

$$
f^*=\frac{pb-q}{b}=p-\frac{q}{b}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：优势除以赔率**

分子 <span class="intuition-input">$$pb-q$$ 是优势</span>：每下注 1 美元的期望净收益。<span class="intuition-effect">除以赔率 $$b$$，把优势换算成资金比例。</span>在凯利仓位上，再多下一点，赢时多得的和输时多亏的正好打平；低于它，加仓有利；高于它，加仓有害。<span class="intuition-limit">算出零或负数，就不该下。</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

令 $$G$$ 的导数为零并求解，第三行用到 $$p+q=1$$：

$$
\begin{aligned}
G'(f)&=\frac{pb}{1+bf}-\frac{q}{1-f}=0\\
pb(1-f)&=q(1+bf)\\
pb-q&=f\,(pb+qb)=f\,b\\
f^*&=\frac{pb-q}{b}=p-\frac{q}{b}.
\end{aligned}
$$

第一行里，$$pb/(1+bf)$$ 是仓位多加一点、赢的时候多得的增长，乘以赢的概率 $$p$$；$$q/(1-f)$$ 是输的时候多受的伤害，乘以输的概率 $$q$$。以假设的 55%、1:1 下注为例，仓位再加 1 个百分点，对数增长的变化如下：

| 仓位变化  | 赢时多得（× 55%） | 输时多亏（× 45%） | 净效果           |
| --------- | ----------------: | ----------------: | ---------------- |
| 5% → 6%   |            +0.52% |            −0.48% | 好处更大，继续加 |
| 10% → 11% |            +0.50% |            −0.50% | 打平，这里最优   |
| 15% → 16% |            +0.48% |            −0.53% | 伤害更大，应该减 |

仓位越大，分母 $$1+bf$$ 越大，多加一点的好处越小；分母 $$1-f$$ 越小，账户越接近被打光，多亏一点越要命。导数就是山坡的坡度：5% 还在上坡，15% 已经下坡，10% 坡度为零，就是山顶。二阶导数 $$G''(f)=-\frac{pb^2}{(1+bf)^2}-\frac{q}{(1-f)^2}$$ 永远为负，所以这是最大值，偏离它往哪边走增长都会下降。

</details>

下面折叠的 A–D 四组算例说明：

- 赔率 1:1 时，凯利仓位就是 $$p-q$$：胜率每提高 1 个百分点，仓位提高 2 个百分点。
- 赔率越高，仓位越大，但比优势涨得慢，因为仓位是优势除以赔率。
- 优势相同的下注，胜率越低，建议仓位越小：输得更频繁，连亏会更长。
- 赔率低于 1（实战里很常见）时，胜率必须超过打平线 $$1/(1+b)$$，有止损时是 $$a/(a+b)$$。赔率 0.3 时，胜率 75% 看起来很高，其实还在亏钱，要到约 77% 才打平。
- 算出零或负数，就不该下。

<details class="reflection-derivation" markdown="1">
<summary>展开：A–D 四组算例</summary>

下面四组假设数据，前三组每组只改变一个量。

**A. 赔率不变（$$b=1$$），胜率逐步提高：**

| 胜率 $$p$$ | 赔率 $$b$$ | 优势 $$pb-q$$ | 凯利 $$f^*$$ |
| ---------: | ---------: | ------------: | -----------: |
|        50% |          1 |             0 |           0% |
|        55% |          1 |          0.10 |          10% |
|        60% |          1 |          0.20 |          20% |
|        70% |          1 |          0.40 |          40% |
|        80% |          1 |          0.60 |          60% |
|       100% |          1 |          1.00 |         100% |

**B. 胜率不变（50%），赔率逐步提高：**

| 胜率 $$p$$ | 赔率 $$b$$ | 优势 $$pb-q$$ | 凯利 $$f^*$$ |
| ---------: | ---------: | ------------: | -----------: |
|        50% |          1 |             0 |           0% |
|        50% |          2 |          0.50 |          25% |
|        50% |          3 |          1.00 |        33.3% |

抛硬币在 1:1 赔率下没有优势；赢时赚得比输时亏得多，才值得下。仓位比优势涨得慢，因为它是优势除以赔率。

**C. 优势不变（0.20），胜率和赔率换着组合：**

| 胜率 $$p$$ | 赔率 $$b$$ | 优势 $$pb-q$$ | 凯利 $$f^*$$ |
| ---------: | ---------: | ------------: | -----------: |
|        60% |          1 |          0.20 |          20% |
|        40% |          2 |          0.20 |          10% |
|        30% |          3 |          0.20 |         6.7% |

三种下注每 1 美元的期望收益一样，但胜率低、赔率高的组合，建议仓位更小：它们输得更频繁，连亏会更长。

**D. 赔率低于 1：赚得少、亏得多**

实战里赔率达到 1 已经不低了。很多交易赢时只赚投入额的一小部分，输时却可能亏光，比如卖出价差期权收一点权利金。这时 $$b<1$$，要有优势，胜率必须超过打平线 $$1/(1+b)$$，在打平线上优势为零。

| 胜率 $$p$$ | 赔率 $$b$$ | 不亏的最低胜率 $$1/(1+b)$$ | 优势 $$pb-q$$ | 凯利 $$f^*$$ | 结论           |
| ---------: | ---------: | -------------------------: | ------------: | -----------: | -------------- |
|        60% |        0.5 |                      66.7% |         −0.10 |         −20% | 低于打平，不下 |
|      66.7% |        0.5 |                      66.7% |             0 |           0% | 正好打平，不下 |
|        70% |        0.5 |                      66.7% |          0.05 |          10% | 有优势         |
|        75% |        0.5 |                      66.7% |         0.125 |          25% | 有优势         |
|        75% |        0.3 |                      76.9% |        −0.025 |        −8.3% | 低于打平，不下 |
|      76.9% |        0.3 |                      76.9% |             0 |           0% | 正好打平，不下 |
|        80% |        0.3 |                      76.9% |          0.04 |        13.3% | 有优势         |
|        85% |        0.3 |                      76.9% |         0.105 |          35% | 有优势         |

凯利算出负数，数学上意味着应该站到对手那一边下注；实战里就是这笔不做，仓位为零。正好打平时优势为零，同样不值得承担风险。

胜率估高几个百分点，优势就没了，所以低赔率的交易对胜率的估计误差特别敏感。

**打平胜率是怎么来的。** 打平就是平均每次赚的等于平均每次亏的：$$pb=q$$，也就是优势为零。把 $$q=1-p$$ 代进去，$$pb+p=1$$，即 $$p(1+b)=1$$，所以 $$p=1/(1+b)$$。赔率 0.5 时，赢一次只赚输一次亏的一半，要赢 2 次才抵 1 次亏，胜率就是 2/3。有止损时，每下注 1 美元输了亏 $$a$$，打平条件变成 $$pb=qa$$，同样的步骤得到 $$p=a/(a+b)$$。

</details>

**股票交易：赚得少，但亏得也少**

股票交易里"赚 20% 就不错了"，但通常也会设止损，输时不会亏光。这时要把 $$b$$ 和 $$a$$ 一起看，用推广公式。假设赢时赚 20%（$$b=0.2$$）、止损亏 10%（$$a=0.1$$），胜率 40%，代入得 $$f^*=0.4/0.1-0.6/0.2$$ $$=4-3=100\%$$。赔率只有 0.2，但盈亏比 $$b/a=2$$，仍然有优势：打平胜率是 $$0.1/(0.1+0.2)\approx33.3\%$$，低于 40%。这里 100% 是投入的资金，真正冒风险的只有 $$100\%\times0.1=10\%$$。所以单看赔率低不代表不能做，关键是赚的和亏的相比是多少。

公式本身没有内置上限：胜率 100% 时，不论赔率多少，它都说全部押上，因为永远不会输的下注没有破产风险。"即使胜率 100% 也不超过 60%"这类规则不是凯利的结论，而是在它之上额外加的实战限制。60% 这个数，只是胜率 80%、赔率 1:1 时的满凯利仓位（见上面算例的 A 组）。

### 推广：输时只亏一部分本金

如果设了止损，输一笔可能只亏投入金额的 $$a$$ 倍，赢时仍赚投入金额的 $$b$$ 倍。这时输一次账户乘以 $$1-af$$，凯利仓位变成

$$
f^*=\frac{pb-qa}{ab}=\frac{p}{a}-\frac{q}{b}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：投入的钱不等于冒风险的钱**

<span class="intuition-input">$$a=1$$ 时</span>，输就亏光这笔本金，结果回到 $$f^*=p-q/b$$。这里的盈亏比是 $$b/a$$。假设胜率 50%、$$b=1$$，止损把亏损限制在投入额的一半，即 $$a=0.5$$，凯利仓位是 $$0.5/0.5-0.5/1=50\%$$，指投入的资金。<span class="intuition-limit">但真正冒风险的只有 $$50\%\times0.5=25\%$$。</span><span class="intuition-effect">$$a<1$$ 时，凯利仓位和最多亏多少是两个不同的数。</span>这里还假设止损能按设定价成交；跳空穿过止损，实际的 $$a$$ 会比计划更大。

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

把输的那一项 $$\ln(1-f)$$ 换成 $$\ln(1-af)$$，重复第三步的步骤：

$$
\begin{aligned}
G(f)&=p\ln(1+bf)+q\ln(1-af)\\
G'(f)&=\frac{pb}{1+bf}-\frac{qa}{1-af}=0\\
pb(1-af)&=qa(1+bf)\\
pb-qa&=ab\,f\\
f^*&=\frac{pb-qa}{ab}=\frac{p}{a}-\frac{q}{b}.
\end{aligned}
$$

第四行和第三步一样用到 $$p+q=1$$。

</details>

## 第四步：最优仓位增长有多快

赔率 1:1 时，最大增长率，以及账户翻倍需要的笔数 $$n_{\times2}$$ 分别是

$$
G(f^*)=\ln 2+p\ln p+q\ln q,
\qquad
n_{\times2}\approx\frac{\ln 2}{G(f)}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：小优势增长得很慢**

第一个式子是 <span class="intuition-input">$$\ln 2$$ 减去一枚胜率为 $$p$$ 的硬币的熵</span>：结果越不随机，资金能增长得越快。这就是它和 Kelly 那篇信息论论文的联系。第二个式子给出任何仓位 $$f$$ 下<span class="intuition-effect">账户翻倍大约需要多少笔</span>。在假设的 55%、1:1 例子里，$$G(f^*)\approx0.50\%$$ 每笔，翻倍约需 138 笔；半凯利约需 185 笔。<span class="intuition-limit">每笔 10% 的优势，复利下来只有每笔约 0.5% 的典型增长。</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

赔率 1:1 时，凯利仓位 $$f^*=p-q$$。利用 $$p+q=1$$：$$1+f^*=(p+q)+p-q$$ $$=2p$$，$$1-f^*=(p+q)-p+q$$ $$=2q$$。代进 $$G$$，再用 $$\ln(xy)=\ln x+\ln y$$ 拆开。翻倍时间则来自账户按 $$W_0e^{nG}$$ 增长：令 $$e^{nG}=2$$，两边取对数：

$$
\begin{aligned}
G(f^*)&=p\ln(2p)+q\ln(2q)=(p+q)\ln2+p\ln p+q\ln q=\ln 2+p\ln p+q\ln q,\\
e^{\,n_{\times2}G(f)}&=2
\;\Longrightarrow\;
n_{\times2}\approx\frac{\ln 2}{G(f)}.
\end{aligned}
$$

用两个极端情况检验第一个公式。胜率 50% 时，$$G=\ln2+2\times0.5\ln0.5=0$$：没有优势，就不增长。胜率 100% 时，$$p\ln p$$ 和 $$q\ln q$$ 都是 0（后者取极限），$$G=\ln2$$：每笔都翻倍，因为全押且每次都赢。翻倍时间用"约等于"，是因为 $$W_0e^{nG}$$ 描述的是典型路径，实际某一次可能快一些，也可能慢一些。

</details>

## 第五步：为什么满凯利太多

仓位下到凯利仓位的 $$c$$ 倍，增长大约剩下最大值的这么多：

$$
G(c\,f^*)\approx c\,(2-c)\,G(f^*).
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：增长曲线是一座山**

山顶就是凯利仓位，$$c=1$$。<span class="intuition-effect">半凯利 $$c=0.5$$ 保留约 75% 的最大增长</span>；$$c=1.5$$ 同样约 75%，但风险更大；<span class="intuition-limit">$$c=2$$ 时增长约为零</span>。这个公式不用知道 $$p$$ 和 $$b$$ 具体是多少：<span class="intuition-input">只要知道下的是凯利的几倍</span>，就知道增长剩最大值的几成。

</aside>

"两倍凯利"就是仓位下到凯利仓位的 2 倍。以假设的 55%、1:1 下注为例，满凯利是 10%，半凯利是 5%，两倍凯利是 20%。增长曲线大致是一座对称的山：仓位为 0 时增长为 0，凯利仓位是山顶，到 2 倍凯利附近又回到约 0。按同样比例下多了和下少了，损失的增长差不多，但下多了的风险大得多，所以安全的一边在凯利值以下。

一句话：**优势为负，下多少都亏；优势为正，下太多也会亏**。这里的"长期"指下注次数足够多；短期内，运气往哪边走都有可能。

<details class="reflection-derivation" markdown="1">
<summary>展开：仓位与长期结果对照表</summary>

假设的 55%、1:1 下注的精确数值，增长曲线精确的零点约在 19.9%：

| 仓位 | 凯利倍数 | 每笔增长 | 翻倍所需笔数 |
| ---: | -------: | -------: | -----------: |
| 2.5% |     0.25 |   0.219% |       约 317 |
|   5% |     0.50 |   0.375% |       约 185 |
|  10% |     1.00 |   0.501% |       约 138 |
|  15% |     1.50 |   0.374% |       约 186 |
|  20% |     2.00 |  −0.014% |     永远不会 |

优势的正负和仓位的大小，共同决定长期结果：

| 优势 | 仓位                | 长期结果                 |
| ---- | ------------------- | ------------------------ |
| 为负 | 任何大于 0 的仓位   | 缩水；仓位越大，亏得越快 |
| 为正 | 0 到约 2 倍凯利之间 | 增长；凯利仓位增长最快   |
| 为正 | 约 2 倍凯利         | 大致不增不减             |
| 为正 | 超过约 2 倍凯利     | 尽管有优势，仍然缩水     |

</details>

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

**把 $$G$$ 近似成抛物线。** $$u$$ 很小时，$$\ln(1+u)\approx u-u^2/2$$。例如 $$\ln1.1=0.0953$$，近似值 $$0.1-0.005=0.095$$；$$\ln0.9=-0.1054$$，近似值 $$-0.1-0.005=-0.105$$。把它分别套到赢的一项（$$u=bf$$）和输的一项（$$u=-f$$），再按 $$f$$ 和 $$f^2$$ 整理。记优势 $$k=pb-q$$，以及平方项的系数 $$V=pb^2+q$$。

**抛物线的山顶。** 斜率 $$k-Vf$$ 在 $$f^*\approx k/V$$ 处为零，代回去得到山顶高度 $$k^2/(2V)$$。

**换成凯利的 $$c$$ 倍。** 代入 $$f=ck/V$$，再提出公因子 $$k^2/(2V)$$，它正是山顶高度 $$G(f^*)$$：

$$
\begin{aligned}
G(f)&\approx p\Bigl(bf-\frac{b^2f^2}{2}\Bigr)+q\Bigl(-f-\frac{f^2}{2}\Bigr)=k\,f-\frac{V}{2}\,f^2,\\
G(f^*)&\approx k\,\frac{k}{V}-\frac{V}{2}\Bigl(\frac{k}{V}\Bigr)^2=\frac{k^2}{V}-\frac{k^2}{2V}=\frac{k^2}{2V},\\
G(c\,f^*)&\approx k\,\frac{ck}{V}-\frac{V}{2}\Bigl(\frac{ck}{V}\Bigr)^2=\frac{k^2}{2V}\,(2c-c^2)=c\,(2-c)\,G(f^*).
\end{aligned}
$$

**数值验算。** 55%、1:1 的下注，凯利仓位 $$f^*=p-q/b$$ $$=0.55-0.45/1=10\%$$；$$k=0.1$$，$$V=0.55+0.45=1$$，抛物线是 $$G\approx0.1f-f^2/2$$。代入凯利仓位 $$f^*=10\%$$，得 $$0.01-0.005=0.5\%$$。近似值和精确值对比：

| 仓位 | 近似 $$0.1f-f^2/2$$ | 精确 $$G(f)$$ |
| ---: | ------------------: | ------------: |
|   5% |              0.375% |        0.375% |
|  10% |              0.500% |        0.501% |
|  20% |                   0 |       −0.014% |

仓位越大，误差越大，但在实际常用的仓位范围内误差很小。

**为什么优势为负一定亏。** $$G(0)=0$$，$$G$$ 在 0 处的斜率就是优势 $$pb-q$$，而 $$G''<0$$ 处处成立，曲线一直向下弯。$$pb-q<0$$ 时，曲线从 0 出发就只会往下走，所以任何正仓位都有 $$G(f)<0$$。

</details>

## 第六步：估计误差

$$p$$ 和 $$b$$ 都是估出来的。假设上面那个下注的真实胜率是 52% 而不是 55%，正确的凯利仓位就是 4%，按 10% 下注等于 2.5 倍凯利：

$$
G(10\%\mid p=52\%)=0.52\ln1.1+0.48\ln0.9\approx-0.10\%.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：差三个百分点，符号就翻了**

<span class="intuition-input">同样 10% 的仓位</span>，在假设的 55% 胜率下每笔增长 0.50%；真实胜率是 52% 时，<span class="intuition-limit">典型账户每笔反而缩水约 0.10%</span>。优势仍然是正的，$$0.52-0.48=0.04$$，账户却倾向于越做越少。<span class="intuition-effect">仓位低于凯利值，就是给这种误差留余地。</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：逐步计算过程</summary>

1. **真实的凯利仓位。** 赔率 1:1 时，$$f^*=p-q$$ $$=0.52-0.48=4\%$$。
2. **是几倍凯利。** $$10\%\div4\%=2.5$$：以为下的是满凯利，实际已经是 2.5 倍凯利。
3. **代进增长率公式。** 代入 $$p=0.52$$、$$q=0.48$$、$$b=1$$、$$f=0.1$$：$$G=0.52\ln1.1+0.48\ln0.9$$。用 $$\ln1.1\approx0.09531$$、$$\ln0.9\approx-0.10536$$，赢的那项是 $$0.52\times0.09531$$ $$\approx+0.04956$$，输的那项是 $$0.48\times(-0.10536)$$ $$\approx-0.05057$$，相加约 $$-0.00101$$，即每笔约 $$-0.10\%$$。
4. **和以为的 55% 对比。** 同样的仓位：$$0.55\times0.09531$$ $$-0.45\times0.10536$$ $$\approx0.05242-0.04741$$ $$\approx+0.50\%$$。

| 胜率          | 凯利仓位 | 10% 是几倍凯利 |   每笔增长 |
| ------------- | -------: | -------------: | ---------: |
| 55%（以为的） |      10% |           1 倍 |     +0.50% |
| 52%（真实的） |       4% |         2.5 倍 | **−0.10%** |

优势仍然为正，但 2.5 倍凯利已经超过第五步说的约 2 倍界线，属于"优势为正，下太多也会亏"。用第五步的公式交叉检验：$$c(2-c)=2.5\times(-0.5)$$ $$=-1.25$$，胜率 52% 时的最大增长 $$\ln2+0.52\ln0.52$$ $$+0.48\ln0.48\approx0.08\%$$，近似得 $$-1.25\times0.08\%\approx-0.10\%$$，和直接算的结果一致。

</details>

## 第七步：回撤

即使参数估得准，凯利的路径也很颠簸。记 $$W_t$$ 为时刻 $$t$$ 的账户金额，$$x$$ 为 0 到 1 之间的比例，比如 0.5 表示亏掉一半。在连续时间的近似下，按 $$c$$ 倍凯利下注（$$0<c<2$$），账户曾经跌到起始金额 $$x$$ 倍的概率是

$$
\Pr\Bigl(\min_t W_t\le x\,W_0\Bigr)=x^{\,2/c-1}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：半凯利大幅降低回撤风险**

$$\min_t W_t$$ 是账户曾经到达的最低点。<span class="intuition-input">满凯利 $$c=1$$</span> 时指数是 1，概率就等于 $$x$$ 本身，和优势大小无关：账户曾经腰斩的概率是 50%，曾经跌到起始 30% 的概率是 30%。<span class="intuition-effect">半凯利时指数是 3</span>：分别约 12.5% 和 2.7%。1/4 凯利时指数是 7：分别约 0.8% 和 0.02%。<span class="intuition-limit">这假设收益平滑、连续调仓；跳空和肥尾会让真实回撤更糟。</span>

</aside>

<details class="reflection-derivation" markdown="1">
<summary>展开：回撤概率表</summary>

| 仓位     | 曾经回撤 50% | 曾经回撤 70% |
| -------- | -----------: | -----------: |
| 满凯利   |          50% |          30% |
| 半凯利   |        12.5% |         2.7% |
| 1/4 凯利 |         0.8% |        0.02% |

</details>

$$c$$ 逼近 2 时，指数 $$2/c-1$$ 逼近 0，不论 $$x$$ 是多少，$$x^{2/c-1}$$ 都逼近 1。从 $$c=2$$ 开始，概率就是 1：任何深度的回撤迟早都会发生。这和第五步一致：仓位到约 2 倍凯利，增长就不再为正。

半凯利放弃约四分之一的增长率，却去掉了大部分深度回撤的风险。所以我把凯利值当成上限，计划只用它的一半或更低。

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

**设定。** 用第八步的连续模型：标的预期收益为 $$\mu$$、波动率为 $$\sigma$$，无风险利率为 $$r$$，收益按超过 $$r$$ 的部分计算。账户的对数 $$Y_t=\ln(W_t/W_0)$$ 从 0 出发，像一条随机游走：有稳定向上的漂移 $$\nu$$（每单位时间的长期增长率），以及波动率 $$s$$。仓位为 $$f$$ 时，$$\nu=f(\mu-r)-f^2\sigma^2/2$$，$$s=f\sigma$$。

**一个经典结论。** 对 $$\nu>0$$ 的这种随机游走，曾经跌到起点下方距离 $$y>0$$ 处的概率是 $$e^{-2\nu y/s^2}$$。

**把"跌到 $$x$$ 倍"换成对数距离。** 账户到 $$xW_0$$，就是 $$Y_t=\ln x$$；$$x<1$$ 时它是负数，所以离起点的距离是 $$y=-\ln x$$，例如 $$-\ln0.5\approx0.693$$。代进去，再用 $$e^{\lambda\ln x}=x^{\lambda}$$：

$$
e^{-2\nu y/s^2}=e^{(2\nu/s^2)\ln x}=x^{\,2\nu/s^2}.
$$

**$$c$$ 倍凯利时的指数。** 记 $$\kappa =(\mu-r)^2/\sigma^2$$，仓位 $$f=c(\mu-r)/\sigma^2$$。则 $$\nu=\kappa (c-c^2/2)$$ $$=\tfrac{\kappa }{2}c(2-c)$$，$$s^2=f^2\sigma^2=\kappa c^2$$，所以 $$2\nu/s^2=(2c-c^2)/c^2$$ $$=2/c-1$$。$$\kappa $$ 被约掉，这就是结果只看凯利倍数、和优势大小无关的原因。满凯利时指数是 1；例如超额收益 6%、波动率 20% 时，$$f=150\%$$，$$\nu=4.5\%$$，$$s=30\%$$，$$2\nu/s^2=0.09/0.09=1$$。

**为什么从 $$c=2$$ 起概率是 1。** 漂移 $$\nu=\tfrac{\kappa }{2}c(2-c)$$ 在 $$c=2$$ 时为零，超过 2 就为负，这和第五步是同一个 $$c(2-c)$$ 因子。没有漂移的随机游走会反复经过每一个水平，漂移为负的则一路往下，所以起点下方的任何水平迟早都会碰到。$$c>2$$ 时公式 $$x^{2/c-1}$$ 会大于 1，说明它在那里已经不适用。

</details>

## 第八步：连续收益

对一个预期收益为 $$\mu$$、波动率为 $$\sigma$$ 的标的，无风险利率为 $$r$$，把资金的 $$f$$ 放在这个标的上，近似的对数增长率 $$g(f)$$ 和凯利仓位分别是

$$
g(f)=r+f(\mu-r)-\frac{\sigma^2}{2}f^2,
\qquad
f^*=\frac{\mu-r}{\sigma^2}.
$$

<aside class="reflection-intuition" markdown="1">

**直观理解：波动按平方来惩罚**

敞口赚到<span class="intuition-input">超额收益 $$\mu-r$$</span>，但要付出<span class="intuition-limit">$$\sigma^2f^2/2$$ 的波动损耗</span>。假设超额收益 6%、波动率 20%，$$f^*=0.06/0.04=150\%$$，也就是要加杠杆；波动率翻倍到 40%，就降到 37.5%。<span class="intuition-effect">波动率稍有变化，答案就变很多；预期收益估错一点，变得更多。</span>

</aside>

预期收益尤其难估。在上面的例子里，$$\mu-r$$ 估错 1 个百分点，建议仓位就变动 25 个百分点。这也是要把公式当上限的原因。

<details class="reflection-derivation" markdown="1">
<summary>展开：推导过程</summary>

$$g(f)$$ 是关于 $$f$$ 的抛物线，最大值在斜率为零处：

$$
g'(f)=(\mu-r)-\sigma^2 f=0
\;\Longrightarrow\;
f^*=\frac{\mu-r}{\sigma^2}.
$$

$$-\sigma^2f^2/2$$ 这一项就是波动损耗：收益上下波动时，财富的对数增长比平均收益慢，慢的幅度是仓位方差的一半。这个近似假设收益接近正态分布、杠杆可以连续调整。

</details>

## 期权与相关仓位

买入期权的最大亏损是已知的，就是权利金，但损益分布很偏，而短期期权大幅盈利的概率尤其难估。实战里我改为先定亏损预算：权利金全部归零时，我最多愿意亏掉账户的百分之几，再据此倒推张数。

$$
N=\left\lfloor\frac{L\,W}{P\,m}\right\rfloor.
$$

其中 $$N$$ 是合约张数，$$W$$ 是账户金额，$$L$$ 是亏损预算占 $$W$$ 的比例，$$P$$ 是每股权利金，$$m$$ 是合约乘数，$$\lfloor\cdot\rfloor$$ 表示向下取整。

<aside class="reflection-intuition" markdown="1">

**直观理解：先定亏多少，再数买几张**

<span class="intuition-input">账户金额乘以亏损预算</span>得到愿意承担的金额，<span class="intuition-effect">除以每张合约的权利金</span>就是张数。假设账户 100,000 美元、预算 1%、权利金 2.50 美元、每张 100 股，$$N=\lfloor 1{,}000/250\rfloor=4$$ 张。<span class="intuition-limit">预算只限制期权归零时的亏损，并不说明这笔交易有没有优势。</span>如果有凯利估计，它应当是 $$L$$ 的上限，而不是把 $$L$$ 调高的理由。

</aside>

相关性也必须算进去。QQQ 的 Put 和 SPY 的 Put 不是两笔独立的下注，更接近同一笔下注做了两次。各自按自己的凯利比例下，真实敞口大约翻倍。多个资产时，凯利公式变成向量形式 $$f^*=\Sigma^{-1}(\mu-r\mathbf 1)$$：$$f^*$$ 是各资产仓位组成的向量，$$\mu$$ 是各资产预期收益组成的向量，$$\mathbf 1$$ 是全为 1 的向量，$$\Sigma$$ 是协方差矩阵，$$\Sigma^{-1}$$ 是它的逆矩阵；$$\Sigma$$ 的小误差就可能算出很大、很不稳定的仓位。把相关仓位合进同一个预算，是更简单、也更稳健的习惯。

## 总结：凯利公式怎么帮助交易

推导本身没有它在实战中改变的东西重要。这是我从中得到的几点。

1. **仓位和方向是两个独立的决定。** 想法再好，仓位下错了，账户照样会受伤。凯利把仓位从凭感觉变成一个明确的计算。
2. **估计不出优势，就不建仓。** 凯利逼我写下胜率 $$p$$、赔率 $$b$$ 和亏损比例 $$a$$。如果优势 $$pb-qa$$ 为零或负数，仓位就是零，不管故事听起来多有说服力。
3. **凯利是上限，不是目标。** 输入都是估计值，下多了的代价远大于下少了。超过约 2 倍凯利，真实的优势也会让账户缩水，而胜率高估几个百分点就足以走到那一步。半凯利保留约四分之三的增长，同时把账户曾经腰斩的概率从 50% 降到约 12.5%。
4. **先弄清输的时候亏多少。** 可能亏光投入的仓位，比如买期权，用基本公式；带止损的用推广公式，而且投入的钱不等于冒风险的钱。
5. **相关仓位算作同一笔下注。** QQQ 和 SPY 的 Put 风险大部分重叠，应该共用一个预算。
6. **盈亏比低，就需要又高又可靠的胜率。** 赢时赚的少于输时亏的，即 $$b/a<1$$ 时，打平胜率 $$a/(a+b)$$ 超过 50%，有优势和亏钱之间的余地很窄，估计误差影响最大。赔率低但止损紧，仍然可能有充足的优势，正如上面的股票例子。

用在一笔交易上，我会这样做。例子沿用上面股票交易的假设数字，账户 $$W$$ 为 100,000 美元，每个交易想法的亏损预算 $$L=5\%$$：

1. **用记录的交易估计输入值**，并写下基于多少笔交易。
   - 公式：$$p=S/n$$；$$b$$ = 平均盈利 ÷ 投入金额；$$a$$ = 平均亏损 ÷ 投入金额。
   - 例子：100 笔里赢 40 笔，$$p=40\%$$；平均赚 20%，$$b=0.2$$；止损 10%，$$a=0.1$$。
2. **检查优势**，不为正就停。
   - 公式：优势 $$=pb-qa>0$$，等价于 $$p>a/(a+b)$$。
   - 例子：$$0.4\times0.2-0.6\times0.1$$ $$=0.02>0$$；打平胜率 $$0.1/0.3=33.3\%$$，低于 40%。
3. **算凯利仓位。**
   - 公式：$$f^*=p/a-q/b$$。
   - 例子：$$0.4/0.1-0.6/0.2$$ $$=100\%$$，指投入资金占账户的比例。
4. **取半凯利或更低。**
   - 公式：$$f=c\,f^*$$，$$c\le0.5$$。
   - 例子：$$0.5\times100\%=50\%$$，即投入 50,000 美元。
5. **换算成冒风险的金额**，和亏损预算比较。
   - 公式：风险 $$=a\,f\le L$$；换成金额是 $$a\,f\,W$$。
   - 例子：$$0.1\times50\%=5\%$$，即 5,000 美元，在 $$L=5\%$$ 以内。
6. **加上已有相关仓位的风险**；合计超过预算，就削减新仓位。
   - 公式：$$\sum_i a_i f_i\le L$$，其中 $$a_i f_i$$ 是每个仓位冒的风险占账户的比例，求和范围是风险重叠的仓位，比如多个指数 Put。新仓位 $$f=(L-\text{已有风险})/a$$。
   - 例子：已有相关风险 2%，合计会是 7%，超过 5%，所以新仓位只能冒 3% 的风险：$$f=3\%/0.1=30\%$$。
7. **新交易记录增加后重新检查**；估计变差就重算并减仓。
   - 公式：用更新后的 $$p$$、$$b$$、$$a$$ 重复第 1–6 步。
   - 例子：若 $$p$$ 降到 33%，优势 $$0.33\times0.2-0.67\times0.1$$ $$\approx-0.001<0$$，不开新仓。

凯利公式不会创造优势，也不告诉我该做哪笔交易。它的价值在于纪律：让仓位取决于一个明确写下来的估计，并且让我看清，对这个估计过度自信会多快变成损失。

</div>
