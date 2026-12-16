"""Offline checks using fictional, fully matched long options."""
from html import escape
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trading_ledger import check_ledger, ledger_markdown


DAY = "2032-01-02"


def fixture():
    return {
        "quantityScale": 2, "contractMultiplier": 100,
        "groups": [
            {"contract": "DEMO 30 Put", "date": "01/02", "expiry": DAY, "buy": "09:35:00",
             "q": 2, "p": "1.20", "exits": [{"time": None, "q": 2, "price": "0.00", "profit": -240}]},
            {"contract": "DEMO 32.5 Call", "date": "2031-12-31", "expiry": "01/03", "buy": "15:20:00",
             "q": 4, "p": "2.345", "exits": [
                 {"time": "12:00:00", "q": 2, "price": "8.00", "profit": 1131},
                 {"time": "11:00:00", "q": 2, "price": "2.350", "profit": 1},
             ]},
        ],
    }


def body(lang, reverse=False):
    rows = ledger_markdown(fixture(), DAY, lang).splitlines()
    fills = rows[2:]
    if reverse:
        fills = fills[-1:] + fills[:-1]
    output = f'<div data-lang="{lang}" class="reflection-body"><div><table><tr><td>Other</td></tr></table></div><table>'
    for line in [rows[0], *fills]:
        tag = "th" if line == rows[0] else "td"
        output += "<tr>" + "".join(
            f"<{tag}><strong>{escape(cell.strip())}</strong></{tag}>" for cell in line.strip("|").split("|")
        ) + "</tr>"
    return output + "</table></div>"


class LedgerTests(unittest.TestCase):
    def test_order_precision_and_estimated_expiry(self):
        data = fixture()
        table = ledger_markdown(data, DAY)
        self.assertIn("2031-12-31 15:20:00 | 11:00:00 | 2 | $2.345 | $2.350 | +$1", table)
        self.assertLess(table.index("11:00:00"), table.index("12:00:00"))
        self.assertLess(table.index("12:00:00"), table.index("09:35:00"))
        self.assertIn("+$1,131", table)
        self.assertIn("到期估算", table)
        self.assertIn("Expiry est.", table)
        summary = check_ledger(data, DAY, body("en") + body("zh"))
        self.assertEqual((summary["groups"], summary["closed_exits"], summary["estimated_expiries"]), (2, 2, 1))
        self.assertEqual(summary["entry_premiums_usd"], "1178")
        self.assertEqual(summary["sale_gross_usd"], "1132")
        self.assertEqual(summary["estimated_gross_usd"], "-240")
        self.assertEqual(summary["combined_gross_usd"], "892")
        self.assertEqual(summary["languages_checked"], ["en", "zh"])

    def test_quantity_scale_applies_exactly_once(self):
        raw = fixture()
        raw["quantityBasis"] = "raw"
        for group in raw["groups"]:
            group["q"] //= 2
            for part in group["exits"]:
                part["q"] //= 2
        self.assertEqual(check_ledger(raw, DAY), check_ledger(fixture(), DAY))
        raw["quantityBasis"] = "display"
        with self.assertRaisesRegex(ValueError, "P/L"):
            check_ledger(raw, DAY)

    def test_bilingual_cell_parity_including_legacy_carry_in_order(self):
        check_ledger(fixture(), DAY, body("en", True) + body("zh", True))
        en, zh = body("en"), body("zh")
        for bad in (en, zh, en + zh + en, en + body("zh", True),
                    en + zh.replace("到期估算", "15:59:59"), en.replace("2.345", "2.34") + zh,
                    en + zh.replace("−$240", "+$240"), en.replace("11:00:00", "12:00:00") + zh):
            with self.assertRaises(ValueError):
                check_ledger(fixture(), DAY, bad)

    def test_ambiguous_or_unmatched_records_are_rejected(self):
        for update in ({"q": 1}, {"q": 3}, {"q": True}, {"q": 0}, {"exits": []}, {"date": "01/03"},
                       {"expiry": "01/03"}, {"expiry": "02/31"}, {"p": "NaN"}, {"p": 1.2},
                       {"contract": "<script>"}, {"sym": "OTHER"}, {"buy": "29:15:00"}):
            data = fixture()
            data["groups"][0].update(update)
            with self.subTest(update=update), self.assertRaises(ValueError):
                check_ledger(data, DAY)
        for update in ({"time": "09:30:00", "price": "1.00", "profit": -40},
                       {"time": ""}, {"price": "-0.01"}, {"date": "01/03"}, {"profit": -241}):
            data = fixture()
            data["groups"][0]["exits"][0].update(update)
            with self.subTest(update=update), self.assertRaises(ValueError):
                check_ledger(data, DAY)
        data = fixture()
        data["groups"].append(data["groups"][0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check_ledger(data, DAY)
        data = fixture()
        del data["groups"][0]["exits"][0]["time"]
        with self.assertRaises(ValueError):
            check_ledger(data, DAY)


if __name__ == "__main__":
    unittest.main()
