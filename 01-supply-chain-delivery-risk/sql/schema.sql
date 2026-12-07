-- PostgreSQL table definition for CSV import.
CREATE TABLE orders_shipments (order_id TEXT PRIMARY KEY, customer_id TEXT, order_date DATE, region TEXT, shipping_method TEXT, product_category TEXT, quantity INTEGER, revenue NUMERIC(12,2), cost NUMERIC(12,2), promised_delivery_date DATE, actual_delivery_date DATE, late_delivery INTEGER, revenue_at_risk NUMERIC(12,2));
