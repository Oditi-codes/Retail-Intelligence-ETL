CREATE TABLE IF NOT EXISTS retail_transactions (
    source_row_id INTEGER PRIMARY KEY,
    invoice_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    description TEXT,
    quantity INTEGER NOT NULL CHECK (quantity <> 0),
    invoice_date TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    customer_id TEXT,
    country TEXT,
    duplicate_flag INTEGER NOT NULL,
    transaction_type TEXT NOT NULL,
    transaction_value REAL NOT NULL,
    year INTEGER,
    month INTEGER,
    year_month TEXT,
    day_of_week TEXT,
    zero_price_flag INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_invoice
ON retail_transactions(invoice_id);

CREATE INDEX IF NOT EXISTS idx_customer
ON retail_transactions(customer_id);

CREATE INDEX IF NOT EXISTS idx_year_month
ON retail_transactions(year_month);

CREATE INDEX IF NOT EXISTS idx_product
ON retail_transactions(product_id);