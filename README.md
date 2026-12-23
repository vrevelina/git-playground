# Daily sales

Run `python3 pipeline.py` from this directory with Python 3.8 or newer.
The pipeline uses only the Python standard library.

Each row in `sales.csv` represents one sale. The pipeline multiplies the
quantity by the unit price in CAD and sums the revenue for each day.
The `units_sold` column sums the quantities across all products for that day.
The `transaction_count` column counts sales rows, regardless of quantity.
The pipeline divides daily revenue by units sold to calculate `avg_unit_price`
in CAD, rounded to three decimal places. Days with zero units sold show `0.000`.

When daily revenue reaches $20 CAD, `discount_cad` shows 10% of the full
day's revenue, rounded to the nearest cent. Below $20, it shows `0.00`.
Both `revenue_cad` and `avg_unit_price` remain pre-discount amounts.

For example, the two December 3 sales total $13.50 and $7.00. Neither sale
alone reaches $20, but together they qualify for a $2.05 discount.

Each run replaces the report at `output/daily_sales.csv`.

The sample data should produce this report.

```csv
date,revenue_cad,units_sold,avg_unit_price,transaction_count,discount_cad
2026-12-01,12.50,3,4.167,2,0.00
2026-12-02,14.00,4,3.500,2,0.00
2026-12-03,20.50,5,4.100,2,2.05
```
