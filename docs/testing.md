
# Testing and Quality Assurance

## Testing Framework

Pytest is used to automate transformation validation
and database integrity checks.

## Testing Strategy

### Unit Testing

Controlled synthetic transaction records are used to
verify individual transformation behaviours:

- Source-to-output record reconciliation
- Invalid price quarantine
- Missing customer identifier handling
- Cancellation classification
- Transaction value calculation
- Duplicate identification
- Missing description handling
- Source row identifier uniqueness

### Database Integrity Testing

The populated SQLite database is tested for:

- Record count reconciliation
- Primary key uniqueness
- Price validity
- Transaction value consistency
- SQLite database integrity

## Execution

Run the ETL pipeline before database integrity tests:

    python src/pipeline.py

Execute the complete test suite:

    python -m pytest tests/ -v

## Test Coverage

- Transformation unit tests: 8
- Database integrity tests: 5
- Total test cases: 13

## Limitations

The current suite does not measure code coverage,
test every possible source schema variation, or
simulate database failures and concurrent ingestion.

The database tests require a populated local database.


## Verified Test Results

Execution date: 16 December 2026

| Metric | Result |
|---|---:|
| Total tests | 13 |
| Passed | 13 |
| Failed | 0 |
| Skipped | 0 |
| Test pass rate | 100% |
| Execution time | 35.08 seconds |

### Execution Environment

- Operating system: Windows
- Python: 3.14.3
- Pytest: 9.2.0

All implemented transformation and database integrity
tests passed successfully.

The 100% test pass rate applies to the implemented
test suite and does not imply 100% code coverage.

