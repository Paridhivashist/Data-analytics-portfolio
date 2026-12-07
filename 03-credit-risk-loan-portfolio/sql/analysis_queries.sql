-- Import loan_portfolio.csv as loan_portfolio in PostgreSQL
-- Portfolio KPIs
SELECT COUNT(*) AS loans, ROUND(AVG(default_flag::int)*100,2) AS default_rate_pct,
       SUM(loan_amount) AS originated, SUM(outstanding_balance) AS outstanding_balance,
       SUM(CASE WHEN default_flag=1 THEN outstanding_balance ELSE 0 END) AS defaulted_balance
FROM loan_portfolio;

-- Risk by credit-score band
SELECT CASE WHEN credit_score<580 THEN 'Very Poor' WHEN credit_score<640 THEN 'Poor'
 WHEN credit_score<700 THEN 'Fair' WHEN credit_score<760 THEN 'Good' ELSE 'Very Good' END AS score_band,
 COUNT(*) AS loans, AVG(default_flag::int) AS default_rate,
 SUM(outstanding_balance) AS outstanding_balance
FROM loan_portfolio GROUP BY 1 ORDER BY MIN(credit_score);

-- Risk segmentation with CTE and rank
WITH segment AS (
 SELECT employment_type, loan_purpose, COUNT(*) AS loans,
        AVG(default_flag::int) AS default_rate,
        SUM(outstanding_balance) AS balance
 FROM loan_portfolio GROUP BY employment_type, loan_purpose
)
SELECT *, DENSE_RANK() OVER(ORDER BY default_rate DESC) AS risk_rank
FROM segment WHERE loans >= 20 ORDER BY risk_rank, loans DESC;

-- Cohort-style loan vintage and cumulative origination (loan_id ordered as generated)
WITH vintages AS (
 SELECT ((CAST(SUBSTRING(loan_id FROM 2) AS int)-1)/250)+1 AS vintage,
        COUNT(*) AS loans, SUM(loan_amount) AS originated,
        AVG(default_flag::int) AS default_rate
 FROM loan_portfolio GROUP BY 1
)
SELECT *, SUM(originated) OVER(ORDER BY vintage ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_originated
FROM vintages ORDER BY vintage;
