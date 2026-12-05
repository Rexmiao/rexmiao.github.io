"""Run the reference engine over local 5-minute CSVs for several reward multiples.

Research arithmetic only: stops and targets are assumed to fill at their set
prices (gaps fill at the open), prices are forward-adjusted, positions may be
held overnight, and a position still open at the end of the data is dropped.
Usage: python -B run_backtests.py [data_dir]
"""

import csv
from datetime import datetime, timezone
from pathlib import Path
import sys

from strategy_reference import Bar, StrategyConfig, _Engine

REWARDS = (1.5, 2.0, 3.0, 5.0)
COSTS = ((1.0, 1.0), (0.0, 0.0))  # (commission_bps, slippage_bps) per fill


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


def main(data_dir):
    records = []
    for path in sorted(Path(data_dir).glob("*_5m.csv")):
        symbol = path.name.replace("_5m.csv", "").replace("_", ".")
        bars, dates = load(path)
        print(f"\n{symbol}: {len(bars)} bars, {len(dates)} days, {dates[0]}..{dates[-1]}")
        for commission, slippage in COSTS:
            for long_only in (True, False):
                for reward in REWARDS:
                    stats = summarize(run(bars, reward, long_only, commission, slippage))
                    record = dict(symbol=symbol, side="long" if long_only else "long+short",
                                  cost_bps_per_fill=commission + slippage, reward=reward, **stats)
                    records.append(record)
                    print("  cost {cost_bps_per_fill:.0f}bp {side:10s} R={reward:<3} n={trades:<3} "
                          "win={win_rate:5.1f}% avgR={avg_r:+.3f} totalR={total_r:+7.2f} "
                          "maxDD={max_dd_r:5.2f}R  sum%={total_pct:+7.2f} DD%={max_dd_pct:5.2f} "
                          "T/S={targets}/{stops}".format(**record))
    if records:
        out = Path(data_dir).parent / "backtest_results.csv"
        with open(out, "w", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        print("\nsaved", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("data"))
