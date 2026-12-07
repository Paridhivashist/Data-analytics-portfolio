# Power BI measures
Import `data/loan_portfolio.csv`. This is synthetic educational data. Default is an outcome field; do not treat it as a predictor in a real underwriting model.

```DAX
Loan Count = DISTINCTCOUNT(loan_portfolio[loan_id])
Total Originated = SUM(loan_portfolio[loan_amount])
Outstanding Balance = SUM(loan_portfolio[outstanding_balance])
Defaulted Loans = CALCULATE([Loan Count], loan_portfolio[default_flag] = 1)
Default Rate = DIVIDE([Defaulted Loans], [Loan Count], 0)
Defaulted Outstanding = CALCULATE([Outstanding Balance], loan_portfolio[default_flag] = 1)
Average Loan Size = DIVIDE([Total Originated], [Loan Count], 0)
Average DTI = AVERAGE(loan_portfolio[debt_to_income])
```

Recommended page: KPI cards; default rate by credit-score band and DTI band; loan purpose portfolio; employment type risk; balance by status; slicers for purpose, employment, term, score band. For responsible interpretation, show segment loan counts alongside rates and avoid treating small samples as reliable.
