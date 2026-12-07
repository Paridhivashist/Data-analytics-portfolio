# Power BI measures
Import `data/clickstream_events.csv`. Use `session_id` as the session grain; event rows alone overcount visitors at each funnel stage.

```DAX
Sessions = DISTINCTCOUNT(clickstream_events[session_id])
View Sessions = CALCULATE([Sessions], clickstream_events[event_name] = "view")
Cart Sessions = CALCULATE([Sessions], clickstream_events[event_name] = "add_to_cart")
Checkout Sessions = CALCULATE([Sessions], clickstream_events[event_name] = "checkout")
Purchase Sessions = CALCULATE([Sessions], clickstream_events[event_name] = "purchase")
Session Conversion = DIVIDE([Purchase Sessions], [View Sessions], 0)
Purchase Revenue = SUM(clickstream_events[purchase_revenue])
```

For a correct funnel visual, create a separate session-stage table in Power Query or use the included Python output `outputs/funnel_summary.csv`. Recommended visuals: funnel stages, conversion by traffic source, product conversion/revenue scatter, device conversion, date/source/product slicers. Note that `Purchase Sessions` as a direct event filter counts distinct sessions with purchase events.
