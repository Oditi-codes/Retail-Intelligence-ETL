import json
import sqlite3
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "retail.db"


@pytest.fixture
def connection():

    assert DB_PATH.exists(), "Run the ETL pipeline first"

    conn = sqlite3.connect(DB_PATH)

    yield conn

    conn.close()


def test_database_record_count(connection):

    audit = json.loads(
        (ROOT / "reports" / "data_quality_report.json")
        .read_text(encoding="utf-8")
    )

    count = connection.execute(
        "SELECT COUNT(*) FROM retail_transactions"
    ).fetchone()[0]

    assert count == audit["accepted_records"]


def test_primary_key_uniqueness(connection):

    total, unique = connection.execute("""
        SELECT COUNT(*), COUNT(DISTINCT source_row_id)
        FROM retail_transactions
    """).fetchone()

    assert total == unique


def test_no_negative_prices(connection):

    count = connection.execute("""
        SELECT COUNT(*)
        FROM retail_transactions
        WHERE unit_price < 0 OR unit_price IS NULL
    """).fetchone()[0]

    assert count == 0


def test_transaction_value_integrity(connection):

    count = connection.execute("""
        SELECT COUNT(*)
        FROM retail_transactions
        WHERE ABS(
            transaction_value -
            ROUND(quantity * unit_price, 2)
        ) > 0.010001
    """).fetchone()[0]

    assert count == 0


def test_database_integrity(connection):

    result = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    assert result == "ok"