import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def daily_sales(rows):
    totals = defaultdict(lambda: {"revenue_cad": Decimal(0), "units_sold": 0})
    for row in rows:
        quantity = int(row["quantity"])
        price = Decimal(row["unit_price_cad"])
        day = totals[row["date"]]
        day["revenue_cad"] += quantity * price
        day["units_sold"] += quantity
    return totals


def main():
    with open("sales.csv", newline="", encoding="utf-8") as source:
        totals = daily_sales(csv.DictReader(source))

    report = Path("output/daily_sales.csv")
    report.parent.mkdir(exist_ok=True)
    with report.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.writer(destination)
        writer.writerow(["date", "revenue_cad", "units_sold"])
        for date, day in sorted(totals.items()):
            writer.writerow([date, f"{day['revenue_cad']:.2f}", day["units_sold"]])


if __name__ == "__main__":
    main()
