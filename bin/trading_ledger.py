#!/usr/bin/env python3
"""Export matched long-option groups and check both rendered tables offline."""
from __future__ import annotations

import argparse
from datetime import date
from decimal import Decimal
from html.parser import HTMLParser
import json
from pathlib import Path
import re

HEADERS = {
    "en": ["Contract", "Buy time", "Sale or expiry", "Qty", "Entry", "Exit or est. value", "Gross P&L"],
    "zh": ["合约", "买入时间", "卖出或结算", "张数", "买入价", "卖出价或估值", "毛盈亏"],
}
EXPIRY = {"en": "Expiry est.", "zh": "到期估算"}


def positive(value):
    if type(value) is not int or value <= 0:
        raise ValueError("Quantity, scale and multiplier must be positive integers")
    return value


def price(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        raise ValueError("Supply prices as decimal strings, retaining fill precision")
    return Decimal(value)


def clock(value):
    if not isinstance(value, str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]", value):
        raise ValueError("Order time must be HH:MM:SS")
    return value


def calendar_day(value, year):
    if year is not None and isinstance(value, str) and re.fullmatch(r"[0-9]{2}/[0-9]{2}", value):
        value = f"{year:04d}-" + value.replace("/", "-")
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Use YYYY-MM-DD or MM/DD within the review year")
    return date.fromisoformat(value)


def amount(n, separator=""):
    digits = format(n, separator + "f")
    return digits.rstrip("0").rstrip(".") if "." in digits else digits


def _rows_and_totals(data, trade_date):
    """One review day, one buy per group. q is already scaled unless explicitly raw."""
    day = calendar_day(trade_date, None)
    scale = positive(data.get("quantityScale", 1))
    multiplier = positive(data["contractMultiplier"])
    basis = data.get("quantityBasis", "display")
    if basis not in ("raw", "display"):
        raise ValueError("Choose raw or display quantityBasis")
    factor = scale if basis == "raw" else 1
    groups = data["groups"]
    if not isinstance(groups, list) or not groups:
        raise ValueError("No transaction groups")
    batches = {}
    sold = estimated = cost = Decimal(0)
    estimates = 0
    for group in groups:
        contract = group["contract"]
        if not isinstance(contract, str) or not re.fullmatch(r"[A-Za-z0-9.$-]+ [0-9]+(?:\.[0-9]+)? (?:Put|Call)", contract):
            raise ValueError("Expected a plain option contract label")
        if group.get("sym", contract.split()[0]) != contract.split()[0]:
            raise ValueError("Contract and symbol differ")
        opened = calendar_day(group["date"], day.year)
        expiry = calendar_day(group["expiry"], day.year)
        if not opened <= day <= expiry:
            raise ValueError("Review day must fall between entry and expiration")
        buy = clock(group["buy"])
        key = (opened, buy, contract)
        if key in batches:
            raise ValueError("Ambiguous duplicate opening")
        prefix = ""
        if opened != day:
            prefix = opened.strftime("%m/%d " if opened.year == day.year else "%Y-%m-%d ")
        entry = price(group["p"])
        qty = positive(group["q"]) * factor
        if not entry or not isinstance(group["exits"], list) or not group["exits"]:
            raise ValueError("Each positive premium needs matched exits")
        cost += entry * qty * multiplier
        rows = []
        for part in group["exits"]:
            time = part["time"]
            value = price(part["price"])
            units = positive(part["q"]) * factor
            gain = (value - entry) * units * multiplier
            if not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", str(part["profit"])) or Decimal(str(part["profit"])) != gain:
                raise ValueError("Exit P/L disagrees with displayed quantities and premiums")
            if "date" in part and calendar_day(part["date"], day.year) != day:
                raise ValueError("Exit outside review day")
            if time is None:
                if expiry != day or any(row[2] is None for row in rows):
                    raise ValueError("Only one estimated expiry per group on expiration day")
                estimates += 1
                estimated += gain
            else:
                if (day, clock(time)) < (opened, buy) or not value:
                    raise ValueError("Invalid sale time or fill price")
                sold += gain
            qty -= units
            pnl = ("+" if gain >= 0 else "−") + "$" + amount(abs(gain), ",")
            rows.append([contract, prefix + buy, time, str(units), "$" + group["p"], "$" + part["price"], pnl])
        if qty:
            raise ValueError("Unmatched contracts in group")
        batches[key] = sorted(rows, key=lambda row: (row[2] is None, row[2]))
    rows = [row for key in sorted(batches) for row in batches[key]]
    return rows, dict(groups=len(batches), trade_rows=len(rows), closed_exits=len(rows) - estimates,
                      estimated_expiries=estimates, sale_gross_usd=amount(sold),
                      estimated_gross_usd=amount(estimated), combined_gross_usd=amount(sold + estimated),
                      entry_premiums_usd=amount(cost), quantity_scale=scale)


def rows_and_totals(data, trade_date):
    try:
        return _rows_and_totals(data, trade_date)
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Missing or malformed ledger field") from exc


def localized(rows, lang):
    return [[*row[:2], row[2] or EXPIRY[lang], *row[3:]] for row in rows]


def ledger_markdown(data, trade_date, language="both"):
    rows, _ = rows_and_totals(data, trade_date)
    tables = []
    for lang in (HEADERS if language == "both" else [language]):
        lines = [HEADERS[lang], [":---"] * 3 + ["---:"] * 4, *localized(rows, lang)]
        tables.append("\n".join("| " + " | ".join(cells) + " |" for cells in lines))
    return "\n\n".join(tables)


class Tables(HTMLParser):
    """Collect text cells only within the bilingual article bodies."""

    def __init__(self):
        super().__init__()
        self.tables = {}
        self.lang = self.table = self.cell = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            if "reflection-body" in attrs.get("class", "").split():
                lang = attrs.get("data-lang")
                if self.lang or lang not in HEADERS or lang in self.tables:
                    raise ValueError("Expected one article with one body per language")
                self.lang = lang
                self.tables[lang] = []
            if self.lang:
                self.depth += 1
        if not self.lang:
            return
        if tag == "table":
            self.table = []
            self.tables[self.lang].append(self.table)
        elif self.table is not None:
            if tag == "tr":
                self.table.append([])
            elif tag in ("th", "td"):
                if not self.table:
                    raise ValueError("Table cell outside a row")
                self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == "div" and self.lang:
            self.depth -= 1
            if not self.depth:
                self.lang = None
        elif tag in ("th", "td") and self.cell is not None:
            self.table[-1].append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "table":
            self.table = None


def check_ledger(data, trade_date, html=None):
    rows, totals = rows_and_totals(data, trade_date)
    if html is not None:
        parsed = Tables()
        parsed.feed(html)
        parsed.close()
        # Older articles order carry-ins by their first intraday event.
        # Keep groups contiguous, compare every cell and require bilingual parity.
        orders = []
        for lang, header in HEADERS.items():
            matches = [table[1:] for table in parsed.tables.get(lang, []) if table and table[0] == header]
            if len(matches) != 1 or len(matches[0]) != len(rows):
                raise ValueError(f"{lang} ledger missing, repeated or wrong length")
            shown = matches[0]
            order = [tuple(row[:2]) for row in shown]
            orders.append(order)
            sequence = {key: i for i, key in enumerate(dict.fromkeys(order))}
            expected = sorted(localized(rows, lang), key=lambda row: sequence.get(tuple(row[:2]), len(sequence)))
            for index, (actual, wanted) in enumerate(zip(shown, expected), 1):
                if actual != wanted:
                    raise ValueError(f"{lang} ledger differs at row {index}")
        if orders[0] != orders[1]:
            raise ValueError("English and Chinese group order differs")
        totals["languages_checked"] = list(HEADERS)
    return totals


def main():
    from trading_release import private_path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--date", required=True, metavar="YYYY-MM-DD")
    parser.add_argument("--html", type=Path, help="Private single-article HTML to check offline")
    parser.add_argument("--markdown", choices=("en", "zh", "both"), help="Write table(s) to stdout instead of totals")
    args = parser.parse_args()
    try:
        data = json.loads(private_path(args.ledger).read_text(encoding="utf-8-sig"), parse_float=Decimal)
        html = private_path(args.html).read_text(encoding="utf-8-sig") if args.html else None
        totals = check_ledger(data, args.date, html)
        print(ledger_markdown(data, args.date, args.markdown) if args.markdown else json.dumps(totals))
    except (ValueError, OSError, TypeError, KeyError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
