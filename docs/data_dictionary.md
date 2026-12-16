
# Data Dictionary

## Source Dataset

- Name: Online Retail
- Source: UCI Machine Learning Repository
- Expected records: 541,909
- Source format: XLSX
- Currency: GBP
- Licence: CC BY 4.0

## Source Schema

| Column | Logical Type | Description |
|---|---|---|
| InvoiceNo | String | Invoice identifier |
| StockCode | String | Product identifier |
| Description | String | Product description |
| Quantity | Integer | Number of units |
| InvoiceDate | Datetime | Transaction timestamp |
| UnitPrice | Decimal | Unit price in GBP |
| CustomerID | String | Customer identifier |
| Country | String | Customer country |

## Data Granularity

Each row represents an invoice line item.

An invoice may contain multiple products and therefore
multiple rows. InvoiceNo is not necessarily unique
at the row level.

## Validation Considerations

- Missing customer identifiers
- Missing product descriptions
- Duplicate records
- Negative quantities
- Cancellation invoices
- Invalid prices
- Invalid timestamps

These conditions will be investigated during profiling.

## Reference

Chen, D. (2015). Online Retail [Dataset].
UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33
