import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def daily_discount(revenue):
    if revenue < Decimal("20.00"):
        return Decimal("0.00")
    return (revenue * Decimal("0.10")).quantize(Decimal("0.01"))


def daily_sales(rows):
    totals = defaultdict(
        lambda: {"revenue_cad": Decimal(0), "units_sold": 0, "transaction_count": 0}
    )
    for row in rows:
        quantity = int(row["quantity"])
        price = Decimal(row["unit_price_cad"])
        day = totals[row["date"]]
        day["revenue_cad"] += quantity * price
        day["units_sold"] += quantity
        day["transaction_count"] += 1
    return totals


def main():
    base_dir = Path(__file__).resolve().parent
    with (base_dir / "sales.csv").open(newline="", encoding="utf-8") as source:
        totals = daily_sales(csv.DictReader(source))

    report = base_dir / "output" / "daily_sales.csv"
    report.parent.mkdir(exist_ok=True)
    with report.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.writer(destination)
        writer.writerow(
            ["date", "revenue_cad", "units_sold", "avg_unit_price", "transaction_count", "discount_cad"]
        )
        for date, day in sorted(totals.items()):
            revenue = day["revenue_cad"]
            units = day["units_sold"]
            avg_unit_price = revenue / units if units else Decimal(0)
            writer.writerow(
                [
                    date,
                    f"{revenue:.2f}",
                    units,
                    f"{avg_unit_price:.3f}",
                    day["transaction_count"],
                    f"{daily_discount(revenue):.2f}",
                ]
            )


if __name__ == "__main__":
    main()
