
# Retail Intelligence

### End-to-End ETL and Business Analytics Pipeline

A modular data engineering and business analytics project
that transforms real-world retail transactions into
validated, structured and actionable analytical reports.

## Project Overview

The project demonstrates the complete data lifecycle,
from raw data ingestion and quality assessment to
relational database storage and SQL-based business
analytics.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy, Pytest |
| Data Extraction | OpenPyXL |
| Database | SQLite |
| Database Connectivity | SQLAlchemy |
| Analytics | SQL |
| Monitoring | Python Logging |
| Version Control | Git, GitHub |

## Pipeline Architecture

```mermaid
flowchart TD
    A[Raw Excel Dataset] --> B[Data Extraction]
    B --> C[Data Profiling and Validation]
    C --> D[Data Transformation]
    C --> E[Rejected Records]
    C --> F[Data Quality Report]
    D --> G[SQLite Database]
    G --> H[SQL Analytics]
    H --> I[Business Reports]
```

## Dataset

UCI Online Retail Dataset

- 541,909 invoice line items
- 8 original variables
- December 2010 to December 2011
- Currency: GBP
- Licence: CC BY 4.0

Source:
https://archive.ics.uci.edu/dataset/352/online+retail

## Implemented Features

- Modular Excel-based data extraction
- Data profiling and schema standardisation
- Missing-value assessment
- Duplicate identification
- Rule-based data validation and quarantine
- Financial and temporal feature engineering
- Source-to-output record reconciliation
- Relational database loading with SQLAlchemy
- Database constraints and indexes
- Batch-based full-refresh loading
- SQL aggregations, CTEs and window functions
- Automated analytical report generation
- Pipeline integration and execution logging

## Data Quality Results

| Metric | Result |
|---|---:|
| Source records | 541,909 |
| Accepted records | 541,907 |
| Rejected records | 2 |
| Missing customer IDs in source | 135,080 |
| Duplicate occurrences beyond first | 5,268 |
| Missing descriptions in source | 1,454 |
| Accepted zero-price records | 2,515 |
| Record reconciliation | 100% |

Invalid records are quarantined rather than silently
discarded. Exact duplicate occurrences are flagged
and retained pending business-level verification.

## Business Analytics Results

| KPI | Result |
|---|---:|
| Net transaction value | GBP 9,769,872.05 |
| Gross sales value | GBP 10,666,684.54 |
| Distinct sales invoices | 20,726 |
| Unique identified customers | 4,372 |
| Identified purchasing customers | 4,339 |
| Repeat purchasing customers | 2,845 |
| Observed repeat purchase rate | 65.57% |

## Key Business Insights

- The United Kingdom contributes approximately 84%
  of net transaction value.
- November 2011 records the highest observed monthly
  net transaction value, approximately GBP 1.46 million.
- Approximately 65.57% of identified purchasing
  customers have more than one sales invoice.
- Missing customer identifiers affect approximately
  24.93% of source records, highlighting the importance
  of separating financial and customer-level analysis.

## Repository Structure

    Retail-Intelligence-ETL/
    |-- src/
    |   |-- extract.py
    |   |-- transform.py
    |   |-- load.py
    |   |-- analyze.py
    |   |-- pipeline.py
    |-- sql/
    |   |-- schema.sql
    |   |-- analytics.sql
    |-- docs/
    |-- reports/
    |-- requirements.txt
    |-- README.md

## Reproducing the Project

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

       python -m pip install -r requirements.txt

4. Download the UCI Online Retail dataset.
5. Place the workbook at:

       data/raw/online_retail.xlsx

6. Create the logs directory if it does not exist.
7. Execute the pipeline:

       python src/pipeline.py

## Analytical Outputs

- [Data Quality Report](reports/data_quality_report.json)
- [Executive KPIs](reports/executive_kpis.csv)
- [Monthly Performance](reports/monthly_performance.csv)
- [Product Performance](reports/top_products.csv)
- [Country Performance](reports/country_performance.csv)
- [Monthly Growth](reports/monthly_growth.csv)
- [Customer Repeat Purchases](reports/customer_retention.csv)

## Documentation

- [Business Requirements](docs/business_requirements.md)
- [Data Dictionary](docs/data_dictionary.md)
- [ETL Design](docs/etl_design.md)
- [Development Log](docs/development_log.md)


## Automated Testing

The project includes 13 automated test cases using
Pytest, covering transformation logic, data quality
rules, financial calculations, record reconciliation
and database integrity.

After executing the ETL pipeline, run:

    python -m pytest tests/ -v

See [Testing Documentation](docs/testing.md).


## Limitations

- Duplicate occurrences are retained and may influence
  financial aggregates.
- Non-merchandise transaction codes are not yet
  separated from product-level analytics.
- The final month is incomplete, limiting direct
  month-on-month comparisons.
- Repeat purchase rate is not equivalent to customer
  retention or churn rate.
- Financial metrics represent dataset-derived transaction
  values rather than audited accounting revenue.
- The current implementation uses a single-table SQLite
  database and full-refresh loading.

## Project Status

Under active development.

Planned extensions:

- PostgreSQL and dimensional data modelling
- REST API integration
- Excel-based business reporting
- Power BI and DAX
- Automated testing and pipeline orchestration

## Dataset Attribution

Chen, D. (2015). Online Retail [Dataset].
UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33


## Author

Oditi
