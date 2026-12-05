# 富途 / moomoo Python 自定义指标，粘贴到“指标编辑器”。
# API: https://openapi.moomoo.com/moomoo-api-doc/file/mm-indicator-help.html?lang=en&skin=1
# 负责画图、入场候选与参考止盈价；实际持仓止盈止损由量化策略管理。
from fbasic import *
from fquote import *
from fta import *
from ftool import *
from fplot import *

indicator("IND4", "三根分型 + EMA20/50/100", True, "圆点对齐分型中心，盈亏比可调")

# 缓冲使用标的的价格单位；0 表示没有额外缓冲，请按测试标的设置。
stop_buffer = input_parameter("止损缓冲（非负价格值）", 0.0)
if stop_buffer < 0:
    stop_buffer = 0.0

# 例如：2 表示风险:收益=1:2，2.5 表示1:2.5；非正值回退为5。
reward_multiple = input_parameter("盈亏比（止盈/止损）", 5.0)
if reward_multiple <= 0:
    reward_multiple = 5.0


def as_bool(x):
    return replace_na(x, 0) > 0


def both(a, b):
    # 当前客户端不接受 &，iff 的结果须再次转换为布尔序列。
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

    # 红色短期、黄色中期、蓝色长期均线。
    plot("EMA20", ema20, Color.red, Line.line, 2)
    plot("EMA50", ema50, Color.rgb(255, 215, 0), Line.line, 2)
    plot("EMA100", ema100, Color.blue, Line.line, 2)

    # 三根K线：中心在前一根，当前K线收盘后确认。
    up_sig = both(high(1) > high(2), high(1) > h)
    down_sig = both(low(1) < low(2), low(1) < l)

    # backset 只用于回画圆点，禁止把 up_draw/down_draw 用于交易输出。
    up_draw = as_bool(iff(up_sig, 0, backset(up_sig, 2)))
    down_draw = as_bool(iff(down_sig, 0, backset(down_sig, 2)))
    plot_icon("顶分型", up_draw, h, Shape.circle, Color.red, 2, 0, 10)
    plot_icon("底分型", down_draw, l, Shape.circle, Color.green, 2, 0, -10)

    ready = bars_count(c) >= 100
    bull = both(ema20 > ema50, ema50 > ema100)
    bear = both(ema20 < ema50, ema50 < ema100)
    valid_long = both(ready, both(bull, c > ema100))
    valid_short = both(ready, both(bear, c < ema100))

    # 回调起点约定：前一根整根K线在EMA20外侧，本根影线触及EMA20。
    # 多头：从上方回落；空头：从下方反弹。
    start_long = both(valid_long, both(ref(l, 1) > ref(ema20, 1), l <= ema20))
    start_short = both(valid_short, both(ref(h, 1) < ref(ema20, 1), h >= ema20))
    long_age = age(start_long)
    short_age = age(start_short)

    # 排列失效或收盘越过EMA100，就取消本次等待，须重新回调。
    long_active = both(seen(start_long), both(valid_long, long_age < age(valid_long == False)))
    short_active = both(seen(start_short), both(valid_short, short_age < age(valid_short == False)))

    # 分型中心必须在本次回调起点或之后；双顶底同现时跳过。
    long_candidate = both(down_sig, both(up_sig == False, both(long_active, both(as_bool(ref(long_active, 1)), long_age >= 1))))
    short_candidate = both(up_sig, both(down_sig == False, both(short_active, both(as_bool(ref(short_active, 1)), short_age >= 1))))

    # 每次回调只保留第一个候选信号；再次触及的新起点会重新计数。
    previous_long = as_bool(ref(long_candidate, 1))
    previous_short = as_bool(ref(short_candidate, 1))
    first_long = as_bool(iff(seen(previous_long), age(previous_long) >= long_age, True))
    first_short = as_bool(iff(seen(previous_short), age(previous_short) >= short_age, True))

    # 本轮影线跌破/升破EMA50，归为深回调；仅触及不算穿破。
    deep_long_event = l < ema50
    deep_short_event = h > ema50
    deep_long = both(seen(deep_long_event), age(deep_long_event) <= long_age)
    deep_short = both(seen(deep_short_event), age(deep_short_event) <= short_age)
    long_stop = iff(deep_long, ema100, ema50) - stop_buffer
    short_stop = iff(deep_short, ema100, ema50) + stop_buffer

    # 这些是候选入场条件，持仓检查由量化策略处理。
    long_signal = both(long_candidate, both(first_long, both(long_stop > 0, c > long_stop)))
    short_signal = both(short_candidate, both(first_short, c < short_stop))

    # 参考止盈按信号确认时的收盘价计算，并非实际成交后的止盈委托。
    # 执行层需同步reward_multiple，并按真实成交价与冻结止损重新计算。
    long_target_ref = c + (c - long_stop) * reward_multiple
    short_target_ref = c - (short_stop - c) * reward_multiple

    # 过滤后的入场三角在确认K线上，不回画到分型中心。
    plot_icon("做多确认", long_signal, l, Shape.triangleup, Color.green, 2, 0, -25)
    plot_icon("做空确认", short_signal, h, Shape.triangledown, Color.red, 2, 0, 25)

    # 止损值只在信号出现时输出，成交后须由量化策略保存并冻结。
    # LongSignal/ShortSignal 是开多/开空候选，不是彼此的平仓信号。
    output_parameter(
        UpFractal=iff(up_sig, 1, 0),
        DownFractal=iff(down_sig, 1, 0),
        LongSignal=iff(long_signal, 1, 0),
        ShortSignal=iff(short_signal, 1, 0),
        LongStop=iff(long_signal, long_stop, 0),
        ShortStop=iff(short_signal, short_stop, 0),
        LongTargetRef=iff(long_signal, long_target_ref, 0),
        ShortTargetRef=iff(short_signal, short_target_ref, 0),
        RewardMultiple=iff(ready, reward_multiple, 0),
        EMA20=ema20,
        EMA50=ema50,
        EMA100=ema100
    )
