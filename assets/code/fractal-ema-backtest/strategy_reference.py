"""Standard-library reference backtest for three-bar fractals and EMA pullbacks.

This is a research reference, not a moomoo order script or a profitability claim.
Pass completed, chronologically ordered OHLC bars.  The default EMAs are
20/50/100, seeded with the first close, and setups require at least 100 bars.

Explicit interpretations of the video's informal rules:
* Long trend: EMA20 > EMA50 > EMA100; short trend is the reverse.  No extra
  slope or "rainbow separation" threshold is invented.
* A long pullback starts only when the PREVIOUS bar's low was strictly above
  its EMA20 and the CURRENT low touches/passes its EMA20.  Short setups mirror
  this with highs.  Thus consecutive touching wicks remain one pullback.
* A new touch after an entire bar outside EMA20 starts a new pullback episode.
* During a long episode, any low < its contemporaneous EMA50 makes it deep;
  shorts use high > EMA50.  Exact EMA50 touches remain shallow.  A close <=
  EMA100 cancels a long episode; shorts use close >= EMA100.  Loss of the
  required EMA ordering also cancels it.
* The first qualifying three-bar bottom/top has its center at t-1 and is known
  only after t closes.  Both high and low fractals on one center are skipped
  without consuming the episode; wait for its first unambiguous fractal.
* The order is filled at the NEXT supplied bar's open, with adverse slippage.
  The signal-close EMA50 (shallow) or EMA100 (deep), plus/minus stop_buffer,
  supplies a fixed stop.  Nonpositive entry risk is rejected, not repaired.
* Stop and target are frozen at entry.  Target distance is reward_multiple
  times initial risk (default 5), using the actual slipped entry.  Keep this
  setting synchronized with the indicator's separate reward parameter.
  At most one position is
  open, with no pyramiding, queued setups during a position, or reversal on
  an exit bar.  Opposite fractals and subsequent EMA100 crosses do not exit.
* Orders already open at a bar's start are checked for open-price gaps first.
  Otherwise, if OHLC touches both stop and target, the stop wins.  This is a
  conservative ambiguity convention, not an inferred intrabar price path.

Session selection is the caller's responsibility.  No exchange calendar,
overnight restriction, or end-of-data liquidation is assumed.  To flatten at
a KNOWN session end, mark the corresponding Bar(session_end=True) and set
flatten_at_session_end=True.  This models an execution at that bar's close;
the schedule must be known in advance.  It is not a test of a particular
broker's market-on-close order capability.  EMA history is not reset daily.

Only closed trades are returned.  A position still open at the end of the
input remains unliquidated and is therefore absent from the returned list.
Prices and P&L use the supplied instrument's quote currency, quantity defaults
to one unit, and no portfolio leverage, borrow fees, funding, dividends,
corporate actions, tick rounding, or liquidity constraints are modeled.
commission_bps is charged on each fill's notional; slippage_bps is adverse on
both entry and exit.  Both default to zero and should be set for research.

Timestamps identify bars.  signal_timestamp/pivot_timestamp identify their
respective bars, rather than claiming that a pivot was known at its own
timestamp.  entry_timestamp identifies the following bar's open.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Iterable, Literal


@dataclass(frozen=True)
class Bar:
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    session_end: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.timestamp, datetime):
            raise ValueError("Bar.timestamp must be a datetime")
        values = (self.open, self.high, self.low, self.close)
        if not all(isfinite(value) and value > 0 for value in values):
            raise ValueError("OHLC prices must be finite and positive")
        if self.low > min(self.open, self.close) or self.high < max(self.open, self.close):
            raise ValueError("OHLC open/close must lie within low/high")
        if self.low > self.high:
            raise ValueError("Bar.low must be <= Bar.high")


@dataclass(frozen=True)
class StrategyConfig:
    stop_buffer: float = 0.0  # Absolute price units, not percent or bps.
    reward_multiple: float = 5.0
    quantity: float = 1.0
    commission_bps: float = 0.0
    slippage_bps: float = 0.0
    warmup_bars: int = 100
    flatten_at_session_end: bool = False

    def __post_init__(self) -> None:
        for name in ("stop_buffer", "commission_bps", "slippage_bps"):
            value = getattr(self, name)
            if not isfinite(value) or value < 0:
                raise ValueError(f"{name} must be finite and nonnegative")
        if self.slippage_bps >= 10_000:
            raise ValueError("slippage_bps must be < 10000")
        for name in ("reward_multiple", "quantity"):
            value = getattr(self, name)
            if not isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be finite and positive")
        if isinstance(self.warmup_bars, bool) or not isinstance(self.warmup_bars, int):
            raise ValueError("warmup_bars must be an integer")
        if self.warmup_bars < 100:
            raise ValueError("warmup_bars must be at least 100")


@dataclass(frozen=True)
class Trade:
    side: Literal["long", "short"]
    setup_timestamp: datetime
    pivot_timestamp: datetime
    signal_timestamp: datetime
    entry_timestamp: datetime
    exit_timestamp: datetime
    entry_price: float
    exit_price: float
    stop_price: float
    target_price: float
    initial_risk_per_unit: float
    quantity: float
    deep_pullback: bool
    exit_reason: Literal["stop", "target", "session_end"]
    gross_pnl: float
    commission: float
    net_pnl: float
    net_r_multiple: float
    bars_held: int


@dataclass
class _EMA:
    period: int
    value: float | None = None

    def update(self, close: float) -> float:
        alpha = 2.0 / (self.period + 1.0)
        self.value = close if self.value is None else alpha * close + (1.0 - alpha) * self.value
        return self.value


@dataclass
class _Pullback:
    direction: int
    start_index: int
    start_timestamp: datetime
    deep: bool = False


@dataclass(frozen=True)
class _PendingEntry:
    direction: int
    setup_timestamp: datetime
    pivot_timestamp: datetime
    signal_timestamp: datetime
    stop: float
    deep: bool


@dataclass(frozen=True)
class _Position:
    order: _PendingEntry
    entry_timestamp: datetime
    entry_index: int
    entry: float
    stop: float
    target: float
    risk: float


class _Engine:
    def __init__(self, config: StrategyConfig) -> None:
        self.config = config
        self.emas = (_EMA(20), _EMA(50), _EMA(100))
        self.recent: deque[Bar] = deque(maxlen=2)
        self.previous_fast: float | None = None
        self.previous_timestamp: datetime | None = None
        self.watch: _Pullback | None = None
        self.pending: _PendingEntry | None = None
        self.position: _Position | None = None
        self.trades: list[Trade] = []

    def _entry_fill(self, price: float, direction: int) -> float:
        return price * (1.0 + direction * self.config.slippage_bps / 10_000.0)

    def _exit_fill(self, price: float, direction: int) -> float:
        return price * (1.0 - direction * self.config.slippage_bps / 10_000.0)

    def _fill_pending(self, bar: Bar, index: int) -> None:
        order = self.pending
        self.pending = None  # Consumed even if an opening gap makes it invalid.
        if order is None:
            return
        entry = self._entry_fill(bar.open, order.direction)
        risk = order.direction * (entry - order.stop)
        target = entry + order.direction * self.config.reward_multiple * risk
        if not all(isfinite(x) for x in (entry, risk, target)):
            return
        if risk <= 0 or order.stop <= 0 or target <= 0:
            return
        self.position = _Position(order, bar.timestamp, index, entry, order.stop, target, risk)

    def _close_position(self, bar: Bar, index: int, reference_price: float,
                        reason: Literal["stop", "target", "session_end"]) -> None:
        position = self.position
        if position is None:
            return
        direction = position.order.direction
        exit_price = self._exit_fill(reference_price, direction)
        quantity = self.config.quantity
        gross = direction * (exit_price - position.entry) * quantity
        commission = (position.entry + exit_price) * quantity * self.config.commission_bps / 10_000.0
        net = gross - commission
        self.trades.append(Trade(
            side="long" if direction == 1 else "short",
            setup_timestamp=position.order.setup_timestamp,
            pivot_timestamp=position.order.pivot_timestamp,
            signal_timestamp=position.order.signal_timestamp,
            entry_timestamp=position.entry_timestamp,
            exit_timestamp=bar.timestamp,
            entry_price=position.entry,
            exit_price=exit_price,
            stop_price=position.stop,
            target_price=position.target,
            initial_risk_per_unit=position.risk,
            quantity=quantity,
            deep_pullback=position.order.deep,
            exit_reason=reason,
            gross_pnl=gross,
            commission=commission,
            net_pnl=net,
            net_r_multiple=net / (position.risk * quantity),
            bars_held=index - position.entry_index + 1,
        ))
        self.position = None

    def _check_exits(self, bar: Bar, index: int) -> None:
        position = self.position
        if position is None:
            return
        if position.order.direction == 1:
            if bar.open <= position.stop:
                self._close_position(bar, index, bar.open, "stop")
            elif bar.open >= position.target:
                self._close_position(bar, index, bar.open, "target")
            elif bar.low <= position.stop:
                self._close_position(bar, index, position.stop, "stop")
            elif bar.high >= position.target:
                self._close_position(bar, index, position.target, "target")
        else:
            if bar.open >= position.stop:
                self._close_position(bar, index, bar.open, "stop")
            elif bar.open <= position.target:
                self._close_position(bar, index, bar.open, "target")
            elif bar.high >= position.stop:
                self._close_position(bar, index, position.stop, "stop")
            elif bar.low <= position.target:
                self._close_position(bar, index, position.target, "target")

    def _observe_close(self, bar: Bar, index: int, fast: float, medium: float,
                       slow: float, allow_setups: bool) -> None:
        if not allow_setups:
            self.watch = None
            return
        direction = 1 if fast > medium > slow else -1 if fast < medium < slow else 0
        if direction == 0 or (direction == 1 and bar.close <= slow) or (direction == -1 and bar.close >= slow):
            self.watch = None
            return
        if self.watch is not None and self.watch.direction != direction:
            self.watch = None

        previous = self.recent[-1] if self.recent else None
        if previous is None or self.previous_fast is None:
            return
        new_touch = (
            previous.low > self.previous_fast and bar.low <= fast
            if direction == 1 else
            previous.high < self.previous_fast and bar.high >= fast
        )
        if new_touch:
            self.watch = _Pullback(direction, index, bar.timestamp)
        watch = self.watch
        if watch is None:
            return
        watch.deep = watch.deep or (bar.low < medium if direction == 1 else bar.high > medium)
        if len(self.recent) < 2 or index - 1 < watch.start_index:
            return
        left, center = self.recent
        top = center.high > left.high and center.high > bar.high
        bottom = center.low < left.low and center.low < bar.low
        desired = bottom if direction == 1 else top
        if not desired:
            return

        if top and bottom:
            return
        self.watch = None  # This episode's first unambiguous signal is consumed.
        stop_ema = slow if watch.deep else medium
        stop = stop_ema - direction * self.config.stop_buffer
        # Reject this candidate now; a later gap must not repair an invalid
        # signal-close stop.  Opening-fill risk is checked independently.
        if stop <= 0 or direction * (bar.close - stop) <= 0:
            return
        self.pending = _PendingEntry(
            direction, watch.start_timestamp, center.timestamp,
            bar.timestamp, stop, watch.deep,
        )

    def add_bar(self, bar: Bar, index: int) -> None:
        if not isinstance(bar, Bar):
            raise TypeError("backtest expects Bar instances")
        if self.previous_timestamp is not None:
            try:
                ordered = bar.timestamp > self.previous_timestamp
            except TypeError as exc:
                raise ValueError("Bar timestamps must use consistent timezone awareness") from exc
            if not ordered:
                raise ValueError("Bar timestamps must be strictly increasing")

        # No signal from this bar's eventual close can affect its opening fill.
        blocked_this_bar = self.position is not None or self.pending is not None
        self._fill_pending(bar, index)
        self._check_exits(bar, index)
        known_session_end = self.config.flatten_at_session_end and bar.session_end
        if known_session_end:
            self._close_position(bar, index, bar.close, "session_end")
            self.pending = None

        fast, medium, slow = (item.update(bar.close) for item in self.emas)
        allow_setups = (
            index + 1 >= self.config.warmup_bars
            and not blocked_this_bar
            and self.position is None
            and not known_session_end
        )
        self._observe_close(bar, index, fast, medium, slow, allow_setups)
        self.previous_fast = fast
        self.previous_timestamp = bar.timestamp
        self.recent.append(bar)


def backtest(bars: Iterable[Bar], config: StrategyConfig | None = None) -> list[Trade]:
    """Return completed trades; do not synthesize a close for the final bar.

    The iterable is consumed once and no account or market-data connection is
    made.  Supply session-filtered bars and realistic costs explicitly.
    """
    engine = _Engine(config if config is not None else StrategyConfig())
    for index, bar in enumerate(bars):
        engine.add_bar(bar, index)
    return engine.trades
