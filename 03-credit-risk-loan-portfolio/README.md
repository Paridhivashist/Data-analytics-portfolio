# Credit Risk & Loan Portfolio Analysis

**Stack:** Python, pandas, PostgreSQL SQL, Power BI, DAX

## Business problem
Portfolio analysts monitor loan exposure, repayment outcomes, and segments with elevated simulated default rates. This project analyzes portfolio composition and risk patterns using borrower and loan attributes.

## Dataset
`data/loan_portfolio.csv` contains 2,000 seeded synthetic loan records. Fields include income, loan amount/term, employment type, purpose, credit score, debt-to-income ratio, APR, status, default flag, and outstanding balance. The data is fabricated for a portfolio project and does not represent actual borrowers or lender performance.

## Run
```bash
pip install -r requirements.txt
python analysis.py
```
Outputs portfolio KPIs and risk segmentation tables plus a credit-score chart in `outputs/`.

## SQL & Power BI
Run `sql/analysis_queries.sql` after importing the CSV into PostgreSQL. It demonstrates conditional aggregation, CTEs, segmentation, and window functions. Dashboard measures and recommended visuals are in `powerbi/DAX_measures.md`.

## Questions
- How does default rate vary across credit-score and DTI bands?
- Which loan purposes and employment segments hold the largest balance?
- Which segments have higher observed simulated default rates, and how many loans are in each segment?
- How does portfolio exposure compare with defaulted outstanding balance?

## Responsible analysis
This is an educational portfolio analysis, not a credit decision system. Do not use these synthetic patterns to approve/deny real applicants. In real lending, validate data quality, fairness, explainability, legal requirements, and model performance with qualified review. Always report segment sizes with rates.
