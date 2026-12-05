"""Run the reference engine over local 5-minute CSVs for several reward multiples.

Research arithmetic only: stops and targets are assumed to fill at their set
prices (gaps fill at the open), prices are forward-adjusted, positions may be
held overnight, and a position still open at the end of the data is dropped.
Position sizing is applied afterwards by account(): one account per symbol,
compounded trade by trade, fractional shares allowed, no leverage.
Usage: python -B run_backtests.py [data_dir]
"""

import csv
from datetime import datetime, timezone
from pathlib import Path
import sys

from strategy_reference import Bar, StrategyConfig, _Engine

REWARDS = (1.5, 2.0, 3.0, 5.0)
COSTS = ((1.0, 1.0), (0.0, 0.0))  # (commission_bps, slippage_bps) per fill
# Position sizing: (key, percent of the account risked per trade).  None means
# every trade buys POSITION_CAP percent of the account, whatever the stop distance.
SIZINGS = (("risk0.25", 0.25), ("risk0.5", 0.5), ("risk1", 1.0), ("fixed", None))
POSITION_CAP = 100.0  # largest position, percent of the account (100 = no leverage)


class LongOnlyEngine(_Engine):
    def _observe_close(self, *args, **kwargs):
        super()._observe_close(*args, **kwargs)
        if self.pending is not None and self.pending.direction == -1:
            self.pending = None


def load(path):
    with open(path, encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    bars = []
    for i, row in enumerate(rows):
        stamp = datetime.fromtimestamp(int(row["time_key_ms"]) / 1000, tz=timezone.utc)
        last = i + 1 == len(rows) or rows[i + 1]["date"] != row["date"]
        o, h, l, c = (float(row[k]) for k in ("open", "high", "low", "close"))
        # Adjusted quotes can be off by rounding; keep OHLC internally consistent.
        bars.append(Bar(stamp, o, max(h, o, c), min(l, o, c), c, last))
    return bars, sorted({row["date"] for row in rows})


def run(bars, reward, long_only, commission, slippage):
    config = StrategyConfig(reward_multiple=reward, commission_bps=commission, slippage_bps=slippage)
    engine = (LongOnlyEngine if long_only else _Engine)(config)
    for index, item in enumerate(bars):
        engine.add_bar(item, index)
    return engine.trades


def summarize(trades):
    count = len(trades)
    if count == 0:
        return dict(trades=0, win_rate=0.0, avg_r=0.0, total_r=0.0, max_dd_r=0.0,
                    total_pct=0.0, max_dd_pct=0.0, targets=0, stops=0)
    results = [t.net_r_multiple for t in trades]
    percents = [100.0 * t.net_pnl / (t.entry_price * t.quantity) for t in trades]

    def drawdown(values):
        peak = total = worst = 0.0
        for value in values:
            total += value
            peak = max(peak, total)
            worst = max(worst, peak - total)
        return worst

    return dict(
        trades=count, win_rate=100.0 * sum(r > 0 for r in results) / count,
        avg_r=sum(results) / count, total_r=sum(results), max_dd_r=drawdown(results),
        total_pct=sum(percents), max_dd_pct=drawdown(percents),
        targets=sum(t.exit_reason == "target" for t in trades),
        stops=sum(t.exit_reason == "stop" for t in trades))


def account(trades, risk_pct, cap_pct=POSITION_CAP):
    """Compound one account through the trades in order.

    With risk_pct, position value = account * risk_pct / stop distance (as a
    share of the entry price), limited to cap_pct of the account.  Returns the
    account return, the largest peak-to-trough fall, the average position size,
    the share of trades limited by the cap, and the return after each trade.
    """
    equity = peak = 1.0
    worst = weights = 0.0
    capped, curve = 0, []
    for trade in trades:
        weight = cap_pct / 100.0
        if risk_pct is not None:
            wanted = risk_pct / 100.0 / (trade.initial_risk_per_unit / trade.entry_price)
            if wanted < weight:
                weight = wanted
            else:
                capped += 1
        equity *= 1.0 + weight * trade.net_pnl / (trade.entry_price * trade.quantity)
        peak = max(peak, equity)
        worst = max(worst, 1.0 - equity / peak)
        weights += weight
        curve.append(100.0 * (equity - 1.0))
    count = len(trades)
    return dict(ret=100.0 * (equity - 1.0), dd=100.0 * worst,
                pos=100.0 * weights / count if count else 0.0,
                cap=100.0 * capped / count if count else 0.0, curve=curve)


def daily_marks(bars, trades):
    """For each trade: [stop distance %, day, return %, day, return %, ...].

    One (day index, return on the position's entry value) pair per trading day
    the trade was open: the gross return at that day's last bar while it is still
    open, and the net return after costs on the day it closed.
    """
    index = {bar.timestamp: i for i, bar in enumerate(bars)}
    day_of, day = [], 0
    for bar in bars:
        day_of.append(day)
        day += bar.session_end
    rows = []
    for trade in trades:
        sign = 1.0 if trade.side == "long" else -1.0
        first, last = index[trade.entry_timestamp], index[trade.exit_timestamp]
        row = [100.0 * trade.initial_risk_per_unit / trade.entry_price]
        for i in range(first, last):
            if bars[i].session_end:
                row += [day_of[i], 100.0 * sign * (bars[i].close / trade.entry_price - 1.0)]
        row += [day_of[last], 100.0 * trade.net_pnl / (trade.entry_price * trade.quantity)]
        rows.append(row)
    return rows


def account_daily(marks, days, position_pct, risk_pct=None):
    """Daily account value (start = 1) for a chosen position size, and its statistics.

    position_pct is the share of the account put into each trade.  With risk_pct
    it becomes the upper limit, and the position is sized so a stop-out loses
    risk_pct of the account.  Above 100 means borrowing; interest and margin
    calls are not modelled.  Annualised with 252 days and a zero risk-free rate.
    """
    values, equity = [None] * days, 1.0
    for row in marks:
        weight = position_pct / 100.0
        if risk_pct is not None:
            weight = min(weight, risk_pct / row[0])
        base = equity
        for k in range(1, len(row), 2):
            equity = max(0.0, base * (1.0 + weight * row[k + 1] / 100.0))
            values[row[k]] = equity
    previous = 1.0
    for day in range(days):
        previous = values[day] = previous if values[day] is None else values[day]
    returns = [values[0] - 1.0] + [values[d] / values[d - 1] - 1.0 if values[d - 1] else 0.0
                                   for d in range(1, days)]
    peak = worst = 0.0
    for value in [1.0] + values:
        peak = max(peak, value)
        worst = max(worst, 1.0 - value / peak)
    mean = sum(returns) / days
    volatility = (252 * sum((r - mean) ** 2 for r in returns) / (days - 1)) ** 0.5
    downside = (252 * sum(min(r, 0.0) ** 2 for r in returns) / days) ** 0.5
    annual = values[-1] ** (252.0 / days) - 1.0
    ratio = lambda bottom: annual / bottom if bottom > 0 else None
    return dict(values=values, ret=100.0 * (values[-1] - 1.0), dd=100.0 * worst,
                vol=100.0 * volatility, sharpe=ratio(volatility), sortino=ratio(downside),
                calmar=ratio(worst))


def best_position(marks, days, limit=400):
    """The fixed position size (whole percent, 0..limit) with the highest final
    account value.  It is fitted to the same trades it is scored on."""
    def final(position):
        equity = 1.0
        for row in marks:
            equity = max(0.0, equity * (1.0 + position / 100.0 * row[-1] / 100.0))
        return equity
    return max(range(limit + 1), key=final)


def main(data_dir):
    records = []
    for path in sorted(Path(data_dir).glob("*_5m.csv")):
        symbol = path.name.replace("_5m.csv", "").replace("_", ".")
        bars, dates = load(path)
        print(f"\n{symbol}: {len(bars)} bars, {len(dates)} days, {dates[0]}..{dates[-1]}")
        for commission, slippage in COSTS:
            for long_only in (True, False):
                for reward in REWARDS:
                    trades = run(bars, reward, long_only, commission, slippage)
                    stats = summarize(trades)
                    for key, risk_pct in SIZINGS:
                        sized = account(trades, risk_pct)
                        stats.update({f"{key}_return_pct": sized["ret"], f"{key}_max_dd_pct": sized["dd"],
                                      f"{key}_avg_position_pct": sized["pos"],
                                      f"{key}_capped_pct": sized["cap"]})
                    record = dict(symbol=symbol, side="long" if long_only else "long+short",
                                  cost_bps_per_fill=commission + slippage, reward=reward, **stats)
                    records.append(record)
                    print("  cost {cost_bps_per_fill:.0f}bp {side:10s} R={reward:<3} n={trades:<3} "
                          "win={win_rate:5.1f}% avgR={avg_r:+.3f} totalR={total_r:+7.2f} "
                          "maxDD={max_dd_r:5.2f}R  sum%={total_pct:+7.2f} DD%={max_dd_pct:5.2f} "
                          "T/S={targets}/{stops}".format(**record))
                    print("      account %: " + "  ".join(
                        "{}={:+.1f} dd={:.1f} pos={:.0f} cap={:.0f}".format(
                            key, record[key + "_return_pct"], record[key + "_max_dd_pct"],
                            record[key + "_avg_position_pct"], record[key + "_capped_pct"])
                        for key, _ in SIZINGS))
    if records:
        out = Path(data_dir).parent / "backtest_results.csv"
        with open(out, "w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        print("\nsaved", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("data"))
