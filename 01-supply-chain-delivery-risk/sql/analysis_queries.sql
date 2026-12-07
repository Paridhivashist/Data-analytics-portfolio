-- PostgreSQL: load data/orders_shipments.csv into public.orders_shipments
-- Overall KPIs
SELECT COUNT(*) AS orders, ROUND(AVG(late_delivery::int)*100,2) AS late_rate_pct,
       ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(revenue_at_risk),2) AS revenue_at_risk
FROM orders_shipments;

-- Late-delivery rate by region and shipping method
SELECT region, shipping_method, COUNT(*) AS orders,
       ROUND(AVG(late_delivery::int)*100,2) AS late_rate_pct,
       SUM(revenue_at_risk) AS revenue_at_risk
FROM orders_shipments GROUP BY region, shipping_method
HAVING COUNT(*) >= 20 ORDER BY late_rate_pct DESC;

-- Monthly trend using CTE
WITH monthly AS (
 SELECT DATE_TRUNC('month', order_date::date) AS month,
        COUNT(*) AS orders, AVG(late_delivery::int) AS late_rate,
        SUM(revenue) AS revenue, SUM(revenue_at_risk) AS risk
 FROM orders_shipments GROUP BY 1
)
SELECT month, orders, ROUND(late_rate*100,2) AS late_rate_pct, revenue, risk,
       LAG(late_rate) OVER (ORDER BY month) AS previous_month_late_rate
FROM monthly ORDER BY month;

-- Rank risky product categories within each region
WITH risk AS (
 SELECT region, product_category, COUNT(*) AS orders,
        AVG(late_delivery::int) AS late_rate, SUM(revenue_at_risk) AS risk
 FROM orders_shipments GROUP BY region, product_category
)
SELECT *, DENSE_RANK() OVER(PARTITION BY region ORDER BY late_rate DESC) AS risk_rank
FROM risk ORDER BY region, risk_rank;
