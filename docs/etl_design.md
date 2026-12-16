
# ETL Pipeline Design

## 1. Architecture

Excel Source -> Extraction -> Data Profiling ->
Validation -> Transformation -> Database (planned)

Invalid records are routed to a quarantine dataset.

## 2. Extraction

- Source: UCI Online Retail workbook.
- Extraction library: Pandas and OpenPyXL.
- Identifier columns are extracted as strings.
- Source data is preserved without modification.
- Missing source files raise explicit exceptions.

## 3. Transformation

- Standardise column names and text fields.
- Convert timestamps and numerical fields.
- Assign source row identifiers.
- Flag exact duplicate records.
- Classify transaction types.
- Derive transaction value and temporal features.

## 4. Validation Rules

Records are quarantined for:

- Missing invoice identifiers.
- Missing product identifiers.
- Invalid timestamps.
- Missing, zero or invalid quantities.
- Missing, negative or invalid prices.

Missing customer identifiers are retained for
transaction-level analysis.

Negative quantities and cancellation invoices are
retained to preserve financial information.

Exact duplicates are flagged rather than automatically
removed because identical invoice lines may be legitimate.

## 5. Data Quality and Reconciliation

Source records = Accepted records + Rejected records

A JSON audit report captures:

- Source record count
- Missing values
- Exact duplicate count
- Validation violations
- Accepted and rejected record counts
- Transaction classifications
- Reconciliation status

## 6. Outputs

- data/processed/retail_transactions.csv
- data/rejected/rejected_transactions.csv
- reports/data_quality_report.json

## 7. Design Limitations

- Validation rules are analytical assumptions.
- Negative quantities do not always represent returns.
- Duplicate flags do not establish erroneous duplication.
- Customer-level metrics exclude unidentified customers.
- Database loading is implemented in the next phase.

## 8. Database Design

The current implementation uses SQLite as a relational
database with SQLAlchemy for database connectivity.

The retail_transactions table stores validated
invoice-level line items.

- Primary key: source_row_id
- Mandatory fields enforced through NOT NULL constraints
- Quantity and price validation through CHECK constraints
- Indexes on invoice, customer, product and month fields

## 9. Loading Strategy

The pipeline uses full-refresh batch loading.

Existing records are deleted before validated records
are inserted in batches of 5,000.

Deletion and insertion occur within a database
transaction. The loaded record count is reconciled
against the accepted record count.

This strategy prevents repeated ingestion from
accumulating duplicate database records.

## 10. SQL Analytics

Six analytical reports are generated using:

- Conditional aggregation
- Distinct counts
- Grouping and filtering
- Common Table Expressions (CTEs)
- Window functions
- Month-on-month growth calculations

## 11. Pipeline Integration

The pipeline.py module coordinates extraction,
transformation, database loading and analytics.

Execution logging records pipeline stages, failures
and completion time.

## 12. Database Reconciliation

Accepted records: 541,907

Database record count is validated against the
accepted population during loading.
