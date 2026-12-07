# Supply Chain & Delivery Risk Intelligence

**Stack:** Python, pandas, PostgreSQL SQL, Power BI, DAX

## Business problem
Operations teams need to identify where delivery promises are missed and which shipments create the greatest revenue exposure. This project explores order-level shipment performance across regions, product categories, and shipping methods.

## Dataset
`data/orders_shipments.csv` contains 2,400 simulated order records (seeded, reproducible) for a one-year period. It includes order date, region, shipping method, category, revenue/cost, promised and actual delivery dates, late flag, and revenue-at-risk. This is synthetic portfolio data—not a real company's operational records.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
```
The script writes KPI tables and a PNG chart to `outputs/`.

## SQL
Run `sql/analysis_queries.sql` in PostgreSQL after importing the CSV into a table named `orders_shipments`. The queries demonstrate aggregations, CTEs, `LAG`, and `DENSE_RANK`.

## Power BI
Follow `powerbi/DAX_measures.md`. Build a one-page operations dashboard with KPI cards, monthly trend, region/method matrix, category risk ranking, and slicers.

## Key questions
- Which regions and shipping methods have the highest late-delivery rate?
- Which categories contribute most to revenue at risk?
- Is late delivery improving month over month?
- Does a high order volume coincide with poor service performance?

## Portfolio note
Use the generated outputs to write your own concise findings. Do not claim these are real company results; clearly label them as simulated data in your portfolio.
