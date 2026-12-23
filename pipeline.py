import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def daily_revenue(rows):
    totals = defaultdict(Decimal)
    for row in rows:
        quantity = int(row["quantity"])
        price = Decimal(row["unit_price_cad"])
        totals[row["date"]] += quantity * price
    return totals


def main():
    with open("sales.csv", newline="", encoding="utf-8") as source:
        totals = daily_revenue(csv.DictReader(source))

    report = Path("output/daily_sales.csv")
    report.parent.mkdir(exist_ok=True)
    with report.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.writer(destination)
        writer.writerow(["date", "revenue_cad"])
        for date, revenue in sorted(totals.items()):
            writer.writerow([date, f"{revenue:.2f}"])


if __name__ == "__main__":
    main()
