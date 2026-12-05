// Charts, position-size calculator, and language switch for /projects/fractal-ema-backtest/.
// Data: assets/json/fractal-ema-backtest.json (derived statistics only).
(function () {
  var root = document.querySelector(".fe-root");
  if (!root) return;
  var SVG = "http://www.w3.org/2000/svg";
  // view: "r" shows cumulative R, which needs no position size; "acct" shows an
  // account at the chosen position size.
  // size (account view only): "pos" puts a fixed share of the account into
  // every trade. "risk" sizes each trade so a stop-out loses a fixed share of
  // the account, with pos as the upper limit. pos and risk are percentages.
  var state = { side: "long", cost: "cost", view: "r", size: "pos", pos: 100, risk: 0.25, lang: "en", data: null };
  var BEST_LIMIT = 400;
  var TEXT = {
    en: {
      reward: "Reward ",
      label: " cumulative R by reward multiple",
      head: ["Symbol", "Reward", "Trades", "Win rate", "Average R", "Total R", "Max drawdown (R)", "Sum of % returns"],
      labelSized: " account return by reward multiple",
      headSized: ["Symbol", "Reward", "Trades", "Return", "Max drawdown", "Volatility", "Sharpe", "Sortino", "Calmar"],
      best: "Best position",
      limit: "At the limit",
      posName: "Position per trade",
      limitName: "Position limit",
      riskName: "Risk per trade",
      posUnit: "% of account",
      failed: "The backtest data could not be loaded.",
    },
    zh: {
      reward: "盈亏比 ",
      label: " 各盈亏比累计 R",
      head: ["标的", "盈亏比", "交易次数", "胜率", "平均 R", "累计 R", "最大回撤 (R)", "百分比收益合计"],
      labelSized: " 各盈亏比账户收益",
      headSized: ["标的", "盈亏比", "交易次数", "收益", "最大回撤", "波动率", "夏普比率", "索提诺比率", "卡玛比率"],
      best: "最佳仓位",
      limit: "触及上限",
      posName: "每笔仓位",
      limitName: "仓位上限",
      riskName: "每笔风险",
      posUnit: "% 账户资金",
      failed: "回测数据未能加载。",
    },
  };

  function node(tag, attrs, text) {
    var el = document.createElementNS(SVG, tag);
    for (var key in attrs) el.setAttribute(key, attrs[key]);
    if (text != null) el.textContent = text;
    return el;
  }
  function signed(value, digits) {
    var sign = value > 0 ? "+" : value < 0 ? "−" : "";
    return sign + Math.abs(value).toFixed(digits == null ? 1 : digits);
  }
  function ratio(value) {
    return value == null ? "–" : signed(value, 2);
  }
  function day(seconds) {
    return new Date(seconds * 1000).toISOString().slice(0, 10);
  }
  function series(symbol) {
    return state.data.rewards.map(function (reward) {
      return state.data.symbols[symbol][state.side + "|" + state.cost + "|" + reward];
    });
  }

  // Replays one combination's trades through an account, day by day.
  // item.tr holds one row per trade: [stop distance %, day, return %, day, return %, ...],
  // the return being that of the position's entry value at that day's close.
  // Returns the daily account values (start = 1) and statistics, annualised
  // with 252 days and a zero risk-free rate.
  function simulate(item) {
    var days = state.data.dates.length;
    var values = new Array(days);
    var equity = 1;
    var capped = 0;
    item.tr.forEach(function (row) {
      var weight = state.pos / 100;
      if (state.size === "risk") {
        var wanted = state.risk / row[0];
        if (wanted < weight) weight = wanted;
        else capped += 1;
      }
      var base = equity;
      for (var k = 1; k < row.length; k += 2) {
        equity = Math.max(0, base * (1 + (weight * row[k + 1]) / 100));
        values[row[k]] = equity;
      }
    });
    var previous = 1;
    var peak = 1;
    var worst = 0;
    var sum = 0;
    var squares = 0;
    var down = 0;
    var returns = [];
    for (var d = 0; d < days; d++) {
      if (values[d] === undefined) values[d] = previous;
      var change = previous > 0 ? values[d] / previous - 1 : 0;
      returns.push(change);
      sum += change;
      down += Math.min(change, 0) * Math.min(change, 0);
      peak = Math.max(peak, values[d]);
      worst = Math.max(worst, 1 - values[d] / peak);
      previous = values[d];
    }
    var mean = sum / days;
    returns.forEach(function (change) {
      squares += (change - mean) * (change - mean);
    });
    var volatility = Math.sqrt((252 * squares) / (days - 1));
    var downside = Math.sqrt((252 * down) / days);
    var annual = Math.pow(values[days - 1], 252 / days) - 1;
    return {
      values: values,
      ret: 100 * (values[days - 1] - 1),
      dd: 100 * worst,
      vol: 100 * volatility,
      sharpe: volatility > 0 ? annual / volatility : null,
      sortino: downside > 0 ? annual / downside : null,
      calmar: worst > 0 ? annual / worst : null,
      capped: item.tr.length ? (100 * capped) / item.tr.length : 0,
    };
  }

  // The fixed position (whole percent, 0 to BEST_LIMIT) with the highest final
  // account value. It is fitted to the same trades it is scored on.
  function bestPosition(item) {
    var best = 0;
    var top = 1;
    for (var position = 1; position <= BEST_LIMIT; position++) {
      var equity = 1;
      for (var i = 0; i < item.tr.length; i++) {
        var row = item.tr[i];
        equity = Math.max(0, equity * (1 + (position / 100) * (row[row.length - 1] / 100)));
      }
      if (equity > top) {
        top = equity;
        best = position;
      }
    }
    return best;
  }

  function draw() {
    var data = state.data;
    if (!data) return;
    var words = TEXT[state.lang];
    var sized = state.view === "acct";
    root.querySelector(".fe-size-group").hidden = !sized;
    var unit = sized ? "%" : "R";
    var symbols = Object.keys(data.symbols);
    var stamps = data.dates.map(function (text) {
      return Date.UTC(+text.slice(0, 4), +text.slice(4, 6) - 1, +text.slice(6, 8), 21) / 1000;
    });
    // lines[symbol][reward index] = [[time, value], ...]; sims holds the statistics.
    var lines = {};
    var sims = {};
    var lo = 0;
    var hi = 0;
    var t0 = Infinity;
    var t1 = -Infinity;
    symbols.forEach(function (symbol) {
      sims[symbol] = [];
      lines[symbol] = series(symbol).map(function (item) {
        var line = item.curve;
        if (sized) {
          var result = simulate(item);
          sims[symbol].push(result);
          line = result.values.map(function (value, index) {
            return [stamps[index], 100 * (value - 1)];
          });
        }
        line.forEach(function (point) {
          lo = Math.min(lo, point[1]);
          hi = Math.max(hi, point[1]);
          t0 = Math.min(t0, point[0]);
          t1 = Math.max(t1, point[0]);
        });
        return line;
      });
    });
    var step = 1000;
    [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500].some(function (candidate) {
      if ((hi - lo) / candidate <= 6) {
        step = candidate;
        return true;
      }
      return false;
    });
    lo = Math.floor(lo / step) * step;
    hi = Math.ceil(hi / step) * step || step;
    var W = 340;
    var H = 210;
    var L = 44;
    var R = 46;
    var T = 10;
    var B = 24;
    function X(x) {
      return L + ((x - t0) / (t1 - t0)) * (W - L - R);
    }
    function Y(y) {
      return T + ((hi - y) / (hi - lo)) * (H - T - B);
    }

    root.querySelectorAll(".fe-field").forEach(function (field) {
      var name = field.getAttribute("data-field");
      field.hidden = !sized || (name === "risk" && state.size !== "risk");
      var label = name === "risk" ? words.riskName : state.size === "risk" ? words.limitName : words.posName;
      field.querySelector(".fe-field-name").textContent = label;
      field.querySelector(".fe-field-unit").textContent = name === "risk" ? "%" : words.posUnit;
    });

    var legend = root.querySelector(".fe-legend");
    legend.textContent = "";
    data.rewards.forEach(function (reward, index) {
      var item = document.createElement("span");
      var swatch = document.createElement("i");
      swatch.className = "fe-s" + (index + 1);
      item.appendChild(swatch);
      item.appendChild(document.createTextNode(words.reward + reward));
      legend.appendChild(item);
    });

    var host = root.querySelector(".fe-charts");
    host.textContent = "";
    symbols.forEach(function (symbol) {
      var card = document.createElement("div");
      card.className = "fe-card";
      var title = document.createElement("h3");
      title.textContent = symbol;
      card.appendChild(title);
      var svg = node("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": symbol + (sized ? words.labelSized : words.label) });
      for (var value = lo; value <= hi; value += step) {
        svg.appendChild(node("line", { x1: L, x2: W - R, y1: Y(value), y2: Y(value), class: value === 0 ? "fe-zero" : "fe-grid" }));
        svg.appendChild(node("text", { x: L - 6, y: Y(value) + 4, "text-anchor": "end" }, (value > 0 ? "+" : "") + value + unit));
      }
      [0, 0.5, 1].forEach(function (fraction) {
        var at = t0 + fraction * (t1 - t0);
        var anchor = fraction === 0 ? "start" : fraction === 1 ? "end" : "middle";
        svg.appendChild(node("text", { x: X(at), y: H - 6, "text-anchor": anchor }, day(at).slice(0, 7)));
      });
      var items = lines[symbol];
      var ends = [];
      items.forEach(function (item, index) {
        var line = [[t0, 0]].concat(item);
        var path = line
          .map(function (point, k) {
            return (k ? "L" : "M") + X(point[0]).toFixed(1) + " " + Y(point[1]).toFixed(1);
          })
          .join("");
        svg.appendChild(node("path", { d: path, class: "fe-line fe-s" + (index + 1) }));
        ends.push({ index: index, y: Y(line[line.length - 1][1]) });
      });
      ends.sort(function (a, b) {
        return a.y - b.y;
      });
      for (var k = 1; k < ends.length; k++) {
        if (ends[k].y - ends[k - 1].y < 12) ends[k].y = ends[k - 1].y + 12;
      }
      ends.forEach(function (end) {
        svg.appendChild(node("circle", { cx: W - R + 6, cy: end.y, r: 3, class: "fe-dot fe-s" + (end.index + 1) }));
        svg.appendChild(node("text", { x: W - R + 12, y: end.y + 4, class: "fe-end" }, "R " + data.rewards[end.index]));
      });
      var cross = node("line", { y1: T, y2: H - B, class: "fe-cross", visibility: "hidden" });
      svg.appendChild(cross);
      var tip = document.createElement("div");
      tip.className = "fe-tip";
      svg.addEventListener("pointermove", function (event) {
        var box = svg.getBoundingClientRect();
        var px = ((event.clientX - box.left) / box.width) * W;
        if (px < L || px > W - R) {
          tip.style.display = "none";
          cross.setAttribute("visibility", "hidden");
          return;
        }
        var at = t0 + ((px - L) / (W - L - R)) * (t1 - t0);
        cross.setAttribute("x1", px);
        cross.setAttribute("x2", px);
        cross.setAttribute("visibility", "visible");
        tip.textContent = "";
        var heading = document.createElement("b");
        heading.textContent = day(at);
        tip.appendChild(heading);
        items.forEach(function (item, index) {
          var total = 0;
          for (var i = 0; i < item.length; i++) {
            if (item[i][0] > at) break;
            total = item[i][1];
          }
          var row = document.createElement("div");
          var swatch = document.createElement("i");
          swatch.className = "fe-s" + (index + 1);
          row.appendChild(swatch);
          row.appendChild(document.createTextNode(words.reward + data.rewards[index] + ": " + signed(total) + unit));
          tip.appendChild(row);
        });
        tip.style.display = "block";
        var left = event.clientX - box.left + 14;
        tip.style.left = Math.max(0, Math.min(left, box.width - tip.offsetWidth)) + "px";
        tip.style.top = event.clientY - box.top + 44 + "px";
      });
      svg.addEventListener("pointerleave", function () {
        tip.style.display = "none";
        cross.setAttribute("visibility", "hidden");
      });
      card.appendChild(svg);
      card.appendChild(tip);
      host.appendChild(card);
    });

    var table = root.querySelector(".fe-table");
    table.textContent = "";
    var labels = words.head;
    if (sized) labels = words.headSized.concat([state.size === "risk" ? words.limit : words.best]);
    var head = table.createTHead().insertRow();
    labels.forEach(function (label) {
      var cell = document.createElement("th");
      cell.textContent = label;
      head.appendChild(cell);
    });
    var body = table.createTBody();
    symbols.forEach(function (symbol) {
      series(symbol).forEach(function (item, index) {
        var row = body.insertRow();
        var cells = [
          [index ? "" : symbol],
          [data.rewards[index]],
          [String(item.n)],
          [item.win.toFixed(1) + "%"],
          [signed(item.avg, 3), item.avg],
          [signed(item.total), item.total],
          [item.dd.toFixed(1)],
          [signed(item.pct) + "%", item.pct],
        ];
        if (sized) {
          var result = sims[symbol][index];
          var last = result.capped.toFixed(0) + "%";
          if (state.size === "pos") {
            var best = bestPosition(item);
            last = (best === BEST_LIMIT ? "≥" : "") + best + "%";
          }
          cells = cells
            .slice(0, 3)
            .concat([
              [signed(result.ret) + "%", result.ret],
              [result.dd.toFixed(1) + "%"],
              [result.vol.toFixed(1) + "%"],
              [ratio(result.sharpe), result.sharpe],
              [ratio(result.sortino), result.sortino],
              [ratio(result.calmar), result.calmar],
              [last],
            ]);
        }
        cells.forEach(function (cell) {
          var td = row.insertCell();
          td.textContent = cell[0];
          if (cell.length > 1 && cell[1]) td.className = cell[1] < 0 ? "fe-neg" : "fe-pos";
        });
      });
    });
  }

  root.querySelectorAll(".fe-seg").forEach(function (group) {
    group.addEventListener("click", function (event) {
      var button = event.target.closest("button");
      if (!button) return;
      state[group.getAttribute("data-key")] = button.getAttribute("data-value");
      group.querySelectorAll("button").forEach(function (other) {
        other.setAttribute("aria-pressed", String(other === button));
      });
      draw();
    });
  });
  root.querySelectorAll(".fe-field input").forEach(function (input) {
    input.addEventListener("input", function () {
      var value = parseFloat(input.value);
      if (!(value >= 0)) return;
      state[input.getAttribute("data-input")] = Math.min(value, parseFloat(input.max));
      draw();
    });
  });

  // Language: the same behaviour as Trading Reflections. Every new visit opens in
  // English; a Chinese choice lasts only for this tab (sessionStorage).
  var group = document.querySelector(".lang-switch");
  var bodies = document.querySelectorAll("[data-lang-body]");
  var title = document.querySelector(".post-header .post-title");
  var description = document.querySelector(".post-header .post-description");
  var suffix = document.title.indexOf(" | ") >= 0 ? document.title.slice(document.title.indexOf(" | ")) : "";
  var key = "reflection-lang";
  function apply(lang) {
    if (lang !== "zh") lang = "en";
    state.lang = lang;
    bodies.forEach(function (body) {
      body.hidden = body.getAttribute("data-lang-body") !== lang;
    });
    if (group) {
      group.setAttribute("data-lang", lang);
      group.querySelectorAll("[data-set-lang]").forEach(function (button) {
        button.setAttribute("aria-pressed", String(button.getAttribute("data-set-lang") === lang));
      });
      var heading = group.getAttribute("data-title-" + lang);
      if (title) {
        title.textContent = heading;
        title.setAttribute("lang", lang === "zh" ? "zh-CN" : "en");
      }
      if (description) {
        description.textContent = group.getAttribute("data-description-" + lang);
        description.setAttribute("lang", lang === "zh" ? "zh-CN" : "en");
      }
      document.title = heading + suffix;
    }
    draw();
  }
  var saved = "en";
  try {
    saved = sessionStorage.getItem(key) || "en";
  } catch (error) {}
  var requested = new URLSearchParams(location.search).get("lang");
  if (requested === "zh" || requested === "en") saved = requested;
  if (group) {
    group.hidden = false;
    group.addEventListener("click", function (event) {
      var button = event.target.closest("[data-set-lang]");
      if (!button) return;
      var lang = button.getAttribute("data-set-lang");
      try {
        sessionStorage.setItem(key, lang);
      } catch (error) {}
      apply(lang);
    });
  }
  apply(saved);

  fetch(root.getAttribute("data-src"))
    .then(function (response) {
      if (!response.ok) throw new Error(String(response.status));
      return response.json();
    })
    .then(function (data) {
      state.data = data;
      draw();
    })
    .catch(function () {
      root.querySelector(".fe-charts").textContent = TEXT[state.lang].failed;
    });
})();
