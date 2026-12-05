// Charts and language switch for /projects/fractal-ema-backtest/.
// Data: assets/json/fractal-ema-backtest.json (derived statistics only).
(function () {
  var root = document.querySelector(".fe-root");
  if (!root) return;
  var SVG = "http://www.w3.org/2000/svg";
  // size: "r" shows cumulative R; any other value is a position-size rule and
  // shows the compounded account return in percent.
  var state = { side: "long", cost: "cost", size: "r", lang: "en", data: null };
  var TEXT = {
    en: {
      reward: "Reward ",
      label: " cumulative R by reward multiple",
      head: ["Symbol", "Reward", "Trades", "Win rate", "Average R", "Total R", "Max drawdown (R)", "Sum of % returns"],
      labelSized: " account return by reward multiple",
      headSized: ["Symbol", "Reward", "Trades", "Win rate", "Account return", "Max drawdown", "Average position", "Trades at the limit"],
      failed: "The backtest data could not be loaded.",
    },
    zh: {
      reward: "盈亏比 ",
      label: " 各盈亏比累计 R",
      head: ["标的", "盈亏比", "交易次数", "胜率", "平均 R", "累计 R", "最大回撤 (R)", "百分比收益合计"],
      labelSized: " 各盈亏比账户收益",
      headSized: ["标的", "盈亏比", "交易次数", "胜率", "账户收益", "最大回撤", "平均仓位", "触及上限的交易"],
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
  function day(seconds) {
    return new Date(seconds * 1000).toISOString().slice(0, 10);
  }
  function series(symbol) {
    return state.data.rewards.map(function (reward) {
      return state.data.symbols[symbol][state.side + "|" + state.cost + "|" + reward];
    });
  }

  // Points [time, value] for one series in the current view.
  function points(item) {
    if (state.size === "r") return item.curve;
    var values = item.size[state.size].v;
    return item.curve.map(function (point, index) {
      return [point[0], values[index]];
    });
  }

  function draw() {
    var data = state.data;
    if (!data) return;
    var words = TEXT[state.lang];
    var sized = state.size !== "r";
    var unit = sized ? "%" : "R";
    var symbols = Object.keys(data.symbols);
    var lo = 0;
    var hi = 0;
    var t0 = Infinity;
    var t1 = -Infinity;
    symbols.forEach(function (symbol) {
      series(symbol).forEach(function (item) {
        points(item).forEach(function (point) {
          lo = Math.min(lo, point[1]);
          hi = Math.max(hi, point[1]);
          t0 = Math.min(t0, point[0]);
          t1 = Math.max(t1, point[0]);
        });
      });
    });
    var step = 200;
    [1, 2, 5, 10, 20, 25, 50, 100].some(function (candidate) {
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
    var L = 40;
    var R = 46;
    var T = 10;
    var B = 24;
    function X(x) {
      return L + ((x - t0) / (t1 - t0)) * (W - L - R);
    }
    function Y(y) {
      return T + ((hi - y) / (hi - lo)) * (H - T - B);
    }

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
      var items = series(symbol).map(points);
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
    var head = table.createTHead().insertRow();
    (sized ? words.headSized : words.head).forEach(function (label) {
      var cell = document.createElement("th");
      cell.textContent = label;
      head.appendChild(cell);
    });
    var body = table.createTBody();
    symbols.forEach(function (symbol) {
      series(symbol).forEach(function (item, index) {
        var row = body.insertRow();
        var account = sized ? item.size[state.size] : null;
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
          cells = cells
            .slice(0, 4)
            .concat([
              [signed(account.ret) + "%", account.ret],
              [account.dd.toFixed(1) + "%"],
              [account.pos + "%"],
              [state.size === "fixed" ? "–" : account.cap + "%"],
            ]);
        }
        cells.forEach(function (cell) {
          var td = row.insertCell();
          td.textContent = cell[0];
          if (cell.length > 1 && cell[1] !== 0) td.className = cell[1] < 0 ? "fe-neg" : "fe-pos";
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
