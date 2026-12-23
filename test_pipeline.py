import unittest
from decimal import Decimal

from pipeline import daily_discount, daily_sales


class DailySalesTests(unittest.TestCase):
    def test_daily_discount(self):
        self.assertEqual(daily_discount(Decimal("19.99")), Decimal("0.00"))
        self.assertEqual(daily_discount(Decimal("20.00")), Decimal("2.00"))
        self.assertEqual(daily_discount(Decimal("20.56")), Decimal("2.06"))

    def test_fractional_prices_sum_to_exact_cents(self):
        rows = [
            {"date": "2026-12-01", "quantity": "3", "unit_price_cad": "0.10"},
            {"date": "2026-12-01", "quantity": "1", "unit_price_cad": "0.20"},
        ]
        day = daily_sales(rows)["2026-12-01"]
        self.assertEqual(day["revenue_cad"], Decimal("0.50"))
        self.assertEqual(day["units_sold"], 4)
