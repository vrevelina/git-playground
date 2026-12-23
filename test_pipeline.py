import unittest
from decimal import Decimal

from pipeline import daily_sales


class DailySalesTests(unittest.TestCase):
    def test_fractional_prices_sum_to_exact_cents(self):
        rows = [
            {"date": "2026-12-01", "quantity": "3", "unit_price_cad": "0.10"},
            {"date": "2026-12-01", "quantity": "1", "unit_price_cad": "0.20"},
        ]
        day = daily_sales(rows)["2026-12-01"]
        self.assertEqual(day["revenue_cad"], Decimal("0.50"))
        self.assertEqual(day["units_sold"], 4)
