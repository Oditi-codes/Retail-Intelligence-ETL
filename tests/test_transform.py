import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from transform import transform_data


@pytest.fixture
def sample_data():
    """Create controlled synthetic transaction records."""

    return pd.DataFrame({
        "InvoiceNo": ["1001", "1002", "C1003", "1004", "1005"],
        "StockCode": ["A", "B", "A", "C", "D"],
        "Description": ["Pen", "Book", "Pen", "Bag", None],
        "Quantity": [2, 3, -1, 1, 4],
        "InvoiceDate": pd.to_datetime(["2011-01-01"] * 5),
        "UnitPrice": [10.0, 20.0, 10.0, -5.0, 5.0],
        "CustomerID": ["101", "102", "101", "103", None],
        "Country": ["UK"] * 5
    })


def test_record_reconciliation(sample_data):
    clean, rejected, audit = transform_data(sample_data)

    assert len(clean) + len(rejected) == len(sample_data)
    assert audit["records_reconciled"] is True


def test_negative_price_quarantine(sample_data):
    clean, rejected, audit = transform_data(sample_data)

    assert len(rejected) == 1
    assert rejected.iloc[0]["invoice_id"] == "1004"
    assert (clean["unit_price"] >= 0).all()


def test_missing_customer_retained(sample_data):
    clean, _, _ = transform_data(sample_data)

    assert clean["customer_id"].isna().sum() == 1


def test_cancellation_classification(sample_data):
    clean, _, _ = transform_data(sample_data)

    row = clean.loc[clean["invoice_id"] == "C1003"].iloc[0]

    assert row["transaction_type"] == "Cancellation"
    assert row["transaction_value"] == -10.0


def test_transaction_value(sample_data):
    clean, _, _ = transform_data(sample_data)

    row = clean.loc[clean["invoice_id"] == "1001"].iloc[0]

    assert row["transaction_value"] == 20.0


def test_duplicate_flagging(sample_data):
    data = pd.concat(
        [sample_data, sample_data.iloc[[0]]],
        ignore_index=True
    )

    clean, _, audit = transform_data(data)

    assert audit["exact_duplicate_rows"] == 1
    assert clean["duplicate_flag"].sum() == 2


def test_missing_description_handling(sample_data):
    clean, _, _ = transform_data(sample_data)

    assert clean["description"].isna().sum() == 0
    assert "Unknown" in clean["description"].values


def test_unique_source_row_ids(sample_data):
    clean, _, _ = transform_data(sample_data)

    assert clean["source_row_id"].is_unique