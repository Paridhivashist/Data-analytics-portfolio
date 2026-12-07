-- PostgreSQL table definition for CSV import.
CREATE TABLE loan_portfolio (loan_id TEXT PRIMARY KEY, borrower_age INTEGER, annual_income NUMERIC(12,2), loan_amount NUMERIC(12,2), term_months INTEGER, employment_type TEXT, loan_purpose TEXT, credit_score INTEGER, debt_to_income NUMERIC(5,3), apr NUMERIC(5,2), loan_status TEXT, default_flag INTEGER, outstanding_balance NUMERIC(12,2));
