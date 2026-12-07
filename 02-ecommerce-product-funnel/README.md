# E-commerce Product Funnel Analytics

**Stack:** Python, pandas, PostgreSQL SQL, Power BI, DAX

## Business problem
Understand where shoppers drop out between product view, cart, checkout, and purchase, and compare conversion performance by product, traffic source, and device.

## Dataset
`data/clickstream_events.csv` is a reproducible synthetic clickstream dataset generated with a fixed random seed. It includes event-level records with session/user IDs, timestamp, product, source, device, event name, and purchase revenue. It is not a real store's analytics export.

## Run
```bash
pip install -r requirements.txt
python analysis.py
```
Creates session-based funnel, source/product/device performance tables, and a funnel chart in `outputs/`.

## Important analytical choice
The funnel is calculated at **session level** (a session reached a stage at least once), not raw event count. This avoids counting repeated product views as multiple people moving through the funnel.

## SQL & Power BI
Run `sql/analysis_queries.sql` in PostgreSQL after importing the CSV. The queries use CTEs, session-level flags, aggregation, and ranking. Build the report using `powerbi/DAX_measures.md` and the Python output tables.

## Questions to answer
- Which funnel step has the largest absolute and relative drop-off?
- Which traffic source brings the highest converting sessions?
- Which products attract traffic but underperform in purchase conversion?
- Does conversion differ by device?

## Portfolio integrity
Describe the data as simulated. Include measured output from the generated files and avoid claiming results from a real e-commerce company.
