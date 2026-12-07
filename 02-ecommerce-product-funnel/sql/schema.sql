-- PostgreSQL table definition for CSV import.
CREATE TABLE clickstream_events (event_id TEXT PRIMARY KEY, user_id TEXT, session_id TEXT, event_timestamp TIMESTAMP, product TEXT, traffic_source TEXT, device TEXT, event_name TEXT, purchase_revenue NUMERIC(12,2));
