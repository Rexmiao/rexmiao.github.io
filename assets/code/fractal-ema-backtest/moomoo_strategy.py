# 富途牛牛 / moomoo 桌面端「量化 → 新建策略 → 代码策略」，整段粘贴替换模板。
# 接口依据官方《量化使用手册》（2026-12-05 核对）：
# https://openapi.moomoo.com/moomoo-api-doc/file/mm-quant-help.html?lang=zh-cn
#
# 规则：三根K线分型 + EMA20/50/100 回调；分型确认（K线收盘）后下一根K线市价入场；
# 信号时保存固定止损 S；成交后读取实际成交均价 E，
# 止盈 = E ± 盈亏比 × |E − S|；S 与止盈冻结，不随均线移动。
#
# 运行设置：运行标的选一只股票/ETF；触发方式选「每根K线运行一次」且周期与下方
# “K线周期分钟”一致，或选「每Tick运行一次」（盘中止损止盈更及时）。
# 止损止盈由本策略在每次触发时检查后发市价单，不是挂在交易所的委托；
# 策略停止、断网或电脑休眠时不会自动平仓。
class Strategy(StrategyBase):

    def initialize(self):
        declare_strategy_type(AlgoStrategyType.SECURITY)
        self.trigger_symbols()
        self.custom_indicator()
        self.global_variables()

    def trigger_symbols(self):
        self.运行标的1 = declare_trig_symbol()

    def global_variables(self):
        # 以下 11 项显示在运行设置里，可直接修改；代码其他位置不得再给它们赋值。
        self.盈亏比 = show_variable(5.0, GlobalType.FLOAT)        # 2 表示 1:2，支持 2.5；非正值按 5
        self.止损缓冲 = show_variable(0.0, GlobalType.FLOAT)      # 绝对价格单位，不是百分比
        self.仓位模式 = show_variable(0, GlobalType.INT)          # 0 固定股数；1 固定金额；2 固定风险
        self.每笔数量 = show_variable(1, GlobalType.INT)          # 模式 0 的股数
        self.每笔风险比例 = show_variable(0.25, GlobalType.FLOAT)  # 模式 2：打到止损时亏账户资产净值的百分之几
        self.单笔仓位上限 = show_variable(100.0, GlobalType.FLOAT)  # 模式 1、2：单笔买入金额占资产净值的百分比上限
        self.K线周期分钟 = show_variable(5, GlobalType.INT)       # 1/3/5/10/15/30/60
        self.仅盘中时段 = show_variable(True, GlobalType.BOOL)    # 美股K线与均线只用盘中数据
        self.允许做空 = show_variable(False, GlobalType.BOOL)
        self.美股收盘前平仓分钟 = show_variable(0, GlobalType.INT)  # 0 = 不做日内强平
        self.已收盘K线位置 = show_variable(0, GlobalType.INT)     # 0 自动识别；1 或 2 强制指定

        # 内部状态。state：0 空仓，1 入场单待成交，2 持仓，3 平仓单待成交
        self.state = 0
        self.direction = 0
        self.stop = 0.0
        self.reward = 0.0
        self.entry = 0.0
        self.risk = 0.0
        self.target = 0.0
        self.entry_oid = ""
        self.exit_oid = ""
        self.exit_reason = ""
        self.skip_bar_check = False
        self.trade_log = []
        # K线滚动识别
        self.closed_sel = 0
        self.prev_b1 = None
        self.prev_b2 = None
        self.last_fp = None
        self.closed_bar = None
        self.matches = 0
        self.is_us = None

    def custom_indicator(self):
        # 与指标编辑器里的 IND4 同一套信号逻辑，去掉了圆点回画和参考止盈。
        script = '''
from fbasic import *
from fquote import *
from fta import *
from ftool import *
from fplot import *

indicator("WF3EMA", "三根分型EMA信号", True)

stop_buffer = input_parameter("stop_buffer", 0.0)
if stop_buffer < 0:
    stop_buffer = 0.0


def as_bool(x):
    return replace_na(x, 0) > 0


def both(a, b):
    return as_bool(iff(a, b, False))


def seen(cond):
    numeric = iff(cond, 1, 0)
    return numeric.sum(0) > 0


def age(cond):
    return replace_na(bars_last(cond), 1000000000)


if __name__ == "__main__":
    c = close()
    h = high()
    l = low()

    ema20 = ema(c, 20)
    ema50 = ema(c, 50)
    ema100 = ema(c, 100)

    up_sig = both(high(1) > high(2), high(1) > h)
    down_sig = both(low(1) < low(2), low(1) < l)

    ready = bars_count(c) >= 100
    bull = both(ema20 > ema50, ema50 > ema100)
    bear = both(ema20 < ema50, ema50 < ema100)
    valid_long = both(ready, both(bull, c > ema100))
    valid_short = both(ready, both(bear, c < ema100))

    start_long = both(valid_long, both(ref(l, 1) > ref(ema20, 1), l <= ema20))
    start_short = both(valid_short, both(ref(h, 1) < ref(ema20, 1), h >= ema20))
    long_age = age(start_long)
    short_age = age(start_short)

    long_active = both(seen(start_long), both(valid_long, long_age < age(valid_long == False)))
    short_active = both(seen(start_short), both(valid_short, short_age < age(valid_short == False)))

    long_candidate = both(down_sig, both(up_sig == False, both(long_active, both(as_bool(ref(long_active, 1)), long_age >= 1))))
    short_candidate = both(up_sig, both(down_sig == False, both(short_active, both(as_bool(ref(short_active, 1)), short_age >= 1))))

    previous_long = as_bool(ref(long_candidate, 1))
    previous_short = as_bool(ref(short_candidate, 1))
    first_long = as_bool(iff(seen(previous_long), age(previous_long) >= long_age, True))
    first_short = as_bool(iff(seen(previous_short), age(previous_short) >= short_age, True))

    deep_long_event = l < ema50
    deep_short_event = h > ema50
    deep_long = both(seen(deep_long_event), age(deep_long_event) <= long_age)
    deep_short = both(seen(deep_short_event), age(deep_short_event) <= short_age)
    long_stop = iff(deep_long, ema100, ema50) - stop_buffer
    short_stop = iff(deep_short, ema100, ema50) + stop_buffer

    long_signal = both(long_candidate, both(first_long, both(long_stop > 0, c > long_stop)))
    short_signal = both(short_candidate, both(first_short, c < short_stop))

    long_out = iff(long_signal, 1, 0)
    short_out = iff(short_signal, 1, 0)
    long_stop_out = iff(long_signal, long_stop, 0)
    short_stop_out = iff(short_signal, short_stop, 0)

    plot("LongSignal", long_out, Color.green, Line.line, 1)
    plot("ShortSignal", short_out, Color.red, Line.line, 1)
    plot("LongStop", long_stop_out, Color.green, Line.line, 1)
    plot("ShortStop", short_stop_out, Color.red, Line.line, 1)

    output_parameter(
        LongSignal=long_out,
        ShortSignal=short_out,
        LongStop=long_stop_out,
        ShortStop=short_stop_out
    )
'''
        self.register_indicator_Python(indicator_name='WF3EMA', script=script)

    # ---------- 小工具 ----------
    def _log(self, text):
        print("[分型EMA] " + str(text))

    def _num(self, value):
        try:
            return float(value)
        except Exception:
            return float("nan")

    def _positive(self, value):
        return value == value and value > 0

    def _bar_type(self):
        minutes = int(self.K线周期分钟)
        if minutes == 1:
            return BarType.K_1M
        if minutes == 3:
            return BarType.K_3M
        if minutes == 10:
            return BarType.K_10M
        if minutes == 15:
            return BarType.K_15M
        if minutes == 30:
            return BarType.K_30M
        if minutes == 60:
            return BarType.K_60M
        return BarType.K_5M

    def _session(self):
        if self.仅盘中时段:
            return THType.RTH
        return THType.ALL

    def _reward(self):
        value = self._num(self.盈亏比)
        if not self._positive(value):
            return 5.0
        return value

    def _buffer(self):
        value = self._num(self.止损缓冲)
        if not self._positive(value):
            return 0.0
        return value

    def _bar(self, select):
        sym = self.运行标的1
        bt = self._bar_type()
        st = self._session()
        return (
            self._num(bar_open(symbol=sym, bar_type=bt, select=select, session_type=st)),
            self._num(bar_high(symbol=sym, bar_type=bt, select=select, session_type=st)),
            self._num(bar_low(symbol=sym, bar_type=bt, select=select, session_type=st)),
            self._num(bar_close(symbol=sym, bar_type=bt, select=select, session_type=st)),
        )

    def _valid_bar(self, bar):
        for value in bar:
            if not self._positive(value):
                return False
        return True

    def _indicator(self, name):
        value = get_Python_indicator(
            indicator_name='WF3EMA', variable_name=name, symbol=self.运行标的1,
            params={"stop_buffer": self._buffer()}, bar_type=self._bar_type(),
            select=self.closed_sel, session_type=self._session())
        return self._num(value)

    def _quantity(self, direction, stop, price):
        # 模式 0：固定股数。模式 1：买入金额 = 资产净值 × 单笔仓位上限%。
        # 模式 2：股数 = 资产净值 × 每笔风险比例% ÷ 每股风险（当前价到止损的距离），
        # 且买入金额不超过模式 1 的金额。止损很近时算出的股数会很大，所以必须有上限。
        # 股数按下单前的当前价估算，实际成交价不同会让实际风险略有出入。
        mode = int(self.仓位模式)
        if mode != 1 and mode != 2:
            return int(self.每笔数量)
        if not self._positive(price):
            self._log("取不到当前价，无法计算仓位，跳过")
            return 0
        # 美股按美元资产净值计算，其他市场按港元。
        currency = Currency.USD if self._us() else Currency.HKD
        equity = self._num(net_asset(currency=currency))
        if not self._positive(equity):
            self._log("取不到账户资产净值，无法计算仓位，跳过")
            return 0
        limit_pct = self._num(self.单笔仓位上限)
        if not self._positive(limit_pct):
            self._log("单笔仓位上限必须为正，跳过")
            return 0
        qty = int(equity * limit_pct / 100.0 / price)
        capped = True
        if mode == 2:
            risk_pct = self._num(self.每笔风险比例)
            per_share = direction * (price - stop)
            if not (self._positive(risk_pct) and self._positive(per_share)):
                self._log("每笔风险比例或每股风险无效，跳过")
                return 0
            by_risk = int(equity * risk_pct / 100.0 / per_share)
            if by_risk < qty:
                qty = by_risk
                capped = False
        self._log("仓位计算：资产净值 " + str(equity) + "，当前价 " + str(price) + "，止损 " + str(stop)
                  + "，数量 " + str(qty) + ("（受单笔仓位上限限制）" if capped and mode == 2 else ""))
        return qty

    def _price(self):
        return self._num(current_price(symbol=self.运行标的1, price_type=self._session()))

    def _held(self):
        return abs(self._num(position_holding_qty(symbol=self.运行标的1)))

    def _us(self):
        if self.is_us is None:
            try:
                self.is_us = get_symbol_market(symbol=self.运行标的1) == Market.US
            except Exception:
                self.is_us = False
        return self.is_us

    def _us_minutes(self):
        now = device_time(TimeZone.ET)
        return now.hour * 60 + now.minute

    def _cutoff(self):
        # 美股常规收盘 16:00（美东）前 N 分钟；提前收市的半日市不识别。
        minutes = int(self.美股收盘前平仓分钟)
        if minutes <= 0 or not self._us():
            return -1
        return 16 * 60 - minutes

    def _decide(self, select, why):
        self.closed_sel = select
        self._log("已收盘K线位置 = 倒数第 " + str(select) + " 根（" + why + "）")

    # ---------- K线滚动：每根已收盘K线只处理一次 ----------
    def _update_bars(self):
        b1 = self._bar(1)
        b2 = self._bar(2)
        if not (self._valid_bar(b1) and self._valid_bar(b2)):
            return False
        if self.prev_b2 is None:
            # 启动后第一次触发只记录现状，不对来历不明的旧K线下单。
            forced = int(self.已收盘K线位置)
            if forced == 1 or forced == 2:
                self._decide(forced, "运行设置指定")
                self.last_fp = b1 if forced == 1 else b2
            self.prev_b1 = b1
            self.prev_b2 = b2
            return False
        if self.closed_sel == 0:
            # 手册未说明“倒数第1根”在触发时是否已收盘，这里用行情自身判断，判定前不交易。
            if b2 == self.prev_b2:
                if b1 != self.prev_b1:
                    self._decide(2, "最新一根K线仍在变化")
            elif self.prev_b1 == b2:
                if b2[1] > b2[2]:
                    self.matches += 1
                    if self.matches >= 3:
                        self._decide(1, "触发时最新一根K线已是收盘值")
            else:
                self._decide(2, "触发时最新一根K线尚未走完")
        self.prev_b1 = b1
        self.prev_b2 = b2
        if self.closed_sel == 0:
            return False
        fingerprint = b1 if self.closed_sel == 1 else b2
        if fingerprint == self.last_fp:
            return False
        self.last_fp = fingerprint
        self.closed_bar = fingerprint
        return True

    # ---------- 入场 ----------
    def _look_for_entry(self):
        direction = 0
        stop = 0.0
        if self._indicator("LongSignal") > 0:
            direction = 1
            stop = self._indicator("LongStop")
        elif self.允许做空 and self._indicator("ShortSignal") > 0:
            direction = -1
            stop = self._indicator("ShortStop")
        if direction == 0:
            return
        side_text = "做多" if direction == 1 else "做空"
        if not self._positive(stop):
            self._log(side_text + "信号的止损值无效，跳过")
            return
        if self._held() > 0:
            self._log(side_text + "信号出现，但账户已有该标的持仓，跳过")
            return
        if self._us():
            try:
                in_session = USmarket_status(symbol=self.运行标的1) == USMktStatus.RTH
            except Exception:
                in_session = True
            if not in_session:
                self._log(side_text + "信号出现在非盘中时段，市价单不可用，跳过")
                return
            cutoff = self._cutoff()
            if cutoff >= 0 and self._us_minutes() >= cutoff:
                self._log(side_text + "信号出现在收盘前平仓时间之后，跳过")
                return
        price = self._price()
        if self._positive(price) and direction * (price - stop) <= 0:
            # 下一根开盘已越过固定止损：不挪止损，放弃本次信号。
            self._log(side_text + "信号作废：当前价 " + str(price) + " 已越过止损 " + str(stop))
            return
        qty = self._quantity(direction, stop, price)
        if qty <= 0:
            self._log(side_text + "信号：计算出的数量不足 1 股，跳过")
            return
        side = OrderSide.BUY if direction == 1 else OrderSide.SELL_SHORT
        orderid = place_market(symbol=self.运行标的1, qty=qty, side=side,
                               time_in_force=TimeInForce.DAY)
        self.state = 1
        self.direction = direction
        self.stop = stop
        self.reward = self._reward()
        self.entry_oid = orderid
        self.skip_bar_check = False
        self._log(side_text + "入场市价单已提交，数量 " + str(qty) + "，固定止损 " + str(stop)
                  + "，盈亏比 " + str(self.reward))
        self._check_entry_fill()
        if self.state == 1:
            self.skip_bar_check = True

    def _check_entry_fill(self):
        status = order_status(orderid=self.entry_oid)
        if status == OrderStatus.FILLED_ALL or status == OrderStatus.CANCELLED_PART:
            price = self._num(order_filled_avg_price(orderid=self.entry_oid))
            source = "订单成交均价"
            if not self._positive(price):
                price = self._num(position_cost(symbol=self.运行标的1,
                                                cost_price_model=CostPriceModel.AVG))
                source = "持仓平均成本价"
            if not self._positive(price):
                price = self._price()
                source = "当前价（未取到成交价）"
            self.entry = price
            self.risk = self.direction * (price - self.stop)
            if not self._positive(self.risk):
                self.target = price
                self.state = 2
                self._log("成交价 " + str(price) + " 已在止损 " + str(self.stop) + " 的错误一侧，立即平仓")
                self._exit("成交后止损无效")
                return
            self.target = price + self.direction * self.reward * self.risk
            self.state = 2
            self._log("入场成交 E=" + str(price) + "（" + source + "），止损 S=" + str(self.stop)
                      + "，每股风险 " + str(self.risk) + "，止盈 T=" + str(self.target))
        elif (status == OrderStatus.CANCELLED_ALL or status == OrderStatus.FAILED
              or status == OrderStatus.DISABLED):
            self._log("入场单未成交（" + str(status) + "），放弃本次信号")
            self.state = 0
            self.direction = 0

    # ---------- 持仓管理：止损与止盈均为成交时冻结的固定价格 ----------
    def _manage_position(self, new_bar):
        if self._held() <= 0:
            self._log("持仓已不在账户中（可能被手动平仓），策略状态复位")
            self.state = 0
            self.direction = 0
            return
        d = self.direction
        reason = ""
        if new_bar:
            if self.skip_bar_check:
                self.skip_bar_check = False
            else:
                high = self.closed_bar[1]
                low = self.closed_bar[2]
                adverse = low if d == 1 else high
                favorable = high if d == 1 else low
                # 同一根K线两头都碰到时无法判断先后，按止损处理。
                if d * (adverse - self.stop) <= 0:
                    reason = "止损"
                elif d * (favorable - self.target) >= 0:
                    reason = "止盈"
        if reason == "":
            price = self._price()
            if self._positive(price):
                if d * (price - self.stop) <= 0:
                    reason = "止损"
                elif d * (price - self.target) >= 0:
                    reason = "止盈"
        if reason == "":
            cutoff = self._cutoff()
            if cutoff >= 0:
                minutes = self._us_minutes()
                if minutes >= cutoff and minutes < 16 * 60:
                    reason = "收盘前平仓"
        if reason != "":
            self._exit(reason)

    def _exit(self, reason):
        qty = self._held()
        if qty <= 0:
            self.state = 0
            self.direction = 0
            return
        side = OrderSide.SELL if self.direction == 1 else OrderSide.BUY_BACK
        self.exit_oid = place_market(symbol=self.运行标的1, qty=qty, side=side,
                                     time_in_force=TimeInForce.DAY)
        self.exit_reason = reason
        self.state = 3
        self._log(reason + "：平仓市价单已提交，数量 " + str(qty))
        self._check_exit_fill()

    def _check_exit_fill(self):
        status = order_status(orderid=self.exit_oid)
        if status == OrderStatus.FILLED_ALL:
            price = self._num(order_filled_avg_price(orderid=self.exit_oid))
            if not self._positive(price):
                price = self._price()
            result = float("nan")
            if self._positive(self.risk):
                result = self.direction * (price - self.entry) / self.risk
            self.trade_log.append({
                "direction": self.direction, "entry": self.entry, "stop": self.stop,
                "target": self.target, "reward": self.reward, "exit": price,
                "reason": self.exit_reason, "r": result,
            })
            self._log(self.exit_reason + "成交，出场价 " + str(price) + "，入场 " + str(self.entry)
                      + "，结果 " + str(result) + " R（未计费用）")
            self.state = 0
            self.direction = 0
        elif (status == OrderStatus.CANCELLED_ALL or status == OrderStatus.CANCELLED_PART
              or status == OrderStatus.FAILED or status == OrderStatus.DISABLED):
            self._log("平仓单未完全成交（" + str(status) + "），下次触发重试")
            self.state = 2

    # ---------- 主函数 ----------
    def _step(self):
        if self.state == 1:
            self._check_entry_fill()
        if self.state == 3:
            self._check_exit_fill()
        was_flat = self.state == 0
        new_bar = self._update_bars()
        if self.state == 2:
            self._manage_position(new_bar)
        elif self.state == 0 and was_flat and new_bar:
            self._look_for_entry()

    def handle_data(self):
        try:
            self._step()
        except APIException as ex:
            self._log("接口异常，本次触发跳过，错误码 " + str(ex.err_code))
