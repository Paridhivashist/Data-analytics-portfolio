# Power BI measures
Import `data/orders_shipments.csv` and set date columns to Date, numeric fields to Decimal/Whole Number.

```DAX
Total Orders = DISTINCTCOUNT(orders_shipments[order_id])
Late Orders = CALCULATE([Total Orders], orders_shipments[late_delivery] = 1)
Late Delivery Rate = DIVIDE([Late Orders], [Total Orders], 0)
Total Revenue = SUM(orders_shipments[revenue])
Revenue at Risk = SUM(orders_shipments[revenue_at_risk])
Average Delivery Days = AVERAGEX(orders_shipments, DATEDIFF(orders_shipments[order_date], orders_shipments[actual_delivery_date], DAY))
On-Time Orders = [Total Orders] - [Late Orders]
On-Time Rate = DIVIDE([On-Time Orders], [Total Orders], 0)
```

Recommended report: KPI cards (orders, late rate, revenue, revenue at risk); monthly late-rate line; region × shipping method matrix with conditional formatting; category risk bar; slicers for date, region, category, shipping method. Use a proper Date table and relate it to `order_date`.
