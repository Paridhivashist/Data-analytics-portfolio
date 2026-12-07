-- Import clickstream_events.csv as clickstream_events in PostgreSQL
-- Session funnel: stage reached at least once per session
WITH session_flags AS (
 SELECT session_id,
  MAX((event_name='view')::int) AS viewed,
  MAX((event_name='add_to_cart')::int) AS added_cart,
  MAX((event_name='checkout')::int) AS checked_out,
  MAX((event_name='purchase')::int) AS purchased
 FROM clickstream_events GROUP BY session_id
)
SELECT SUM(viewed) AS views, SUM(added_cart) AS carts, SUM(checked_out) AS checkouts,
       SUM(purchased) AS purchases,
       ROUND(SUM(purchased)::numeric/NULLIF(SUM(viewed),0),4) AS session_conversion
FROM session_flags;

-- Traffic source conversion with session-level deduplication
WITH session_metrics AS (
 SELECT session_id, MAX(traffic_source) AS traffic_source,
        MAX((event_name='purchase')::int) AS purchased,
        SUM(purchase_revenue) AS revenue
 FROM clickstream_events GROUP BY session_id
)
SELECT traffic_source, COUNT(*) AS sessions, SUM(purchased) AS purchases,
       ROUND(SUM(purchased)::numeric/COUNT(*),4) AS conversion_rate, SUM(revenue) AS revenue
FROM session_metrics GROUP BY traffic_source ORDER BY conversion_rate DESC;

-- Product ranking and conversion
WITH product_sessions AS (
 SELECT session_id, MAX(product) AS product, MAX((event_name='purchase')::int) AS purchased,
        SUM(purchase_revenue) AS revenue FROM clickstream_events GROUP BY session_id
)
SELECT product, COUNT(*) AS sessions, SUM(purchased) AS purchases,
       ROUND(SUM(purchased)::numeric/COUNT(*),4) AS conversion_rate, SUM(revenue) AS revenue,
       DENSE_RANK() OVER(ORDER BY SUM(revenue) DESC) AS revenue_rank
FROM product_sessions GROUP BY product ORDER BY revenue_rank;
