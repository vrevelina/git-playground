# Daily sales

Run `python3 pipeline.py` from this directory with Python 3.8 or newer.
The pipeline uses only the Python standard library.

Each row in `sales.csv` represents one sale. The pipeline multiplies the
quantity by the unit price in CAD and sums the revenue for each day.
The `units_sold` column sums the quantities across all products for that day.
It writes the results to `output/daily_sales.csv`, replacing the previous report.

The sample data should produce this report.

```csv
date,revenue_cad,units_sold
2026-12-01,12.50,3
2026-12-02,14.00,4
```
