# Daily sales

Run `python3 pipeline.py` from this directory with Python 3.8 or newer.
The pipeline uses only the Python standard library.

Each row in `sales.csv` represents one sale. The pipeline multiplies the
quantity by the unit price in CAD and sums the revenue for each day.
The `units_sold` column sums the quantities across all products for that day.
The `transaction_count` column counts sales rows, regardless of quantity.
The pipeline divides daily revenue by units sold to calculate `avg_unit_price`
in CAD, rounded to three decimal places. Days with zero units sold show `0.000`.

Each run replaces the report at `output/daily_sales.csv`.

The sample data should produce this report.

```csv
date,revenue_cad,units_sold,avg_unit_price,transaction_count
2026-12-01,12.50,3,4.167,2
2026-12-02,14.00,4,3.500,2
2026-12-03,20.50,5,4.100,2
```
