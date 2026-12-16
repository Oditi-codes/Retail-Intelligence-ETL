from pathlib import Path
import json

import pandas as pd
import numpy as np

from extract import extract_data, ROOT


def transform_data(df):
    """Validate, standardise and enrich retail transactions."""

    df = df.copy()
    original_count = len(df)

    # 1. Standardise column names
    df = df.rename(columns={
        "InvoiceNo": "invoice_id",
        "StockCode": "product_id",
        "Description": "description",
        "Quantity": "quantity",
        "InvoiceDate": "invoice_date",
        "UnitPrice": "unit_price",
        "CustomerID": "customer_id",
        "Country": "country"
    })

    # 2. Audit source data
    audit = {
        "source_records": original_count,
        "missing_values": {
            col: int(value)
            for col, value in df.isna().sum().items()
        },
        "exact_duplicate_rows": int(df.duplicated().sum())
    }

    # Preserve duplicate information
    df["duplicate_flag"] = df.duplicated(keep=False)

    # Source row identifier
    df["source_row_id"] = np.arange(1, len(df) + 1)

    # 3. Standardise text fields
    text_columns = [
        "invoice_id", "product_id", "description",
        "customer_id", "country"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)

    # 4. Standardise data types
    df["invoice_date"] = pd.to_datetime(
        df["invoice_date"], errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"], errors="coerce"
    )

    # 5. Validate essential fields
    rules = {
        "missing_invoice_id": df["invoice_id"].isna(),
        "missing_product_id": df["product_id"].isna(),
        "invalid_date": df["invoice_date"].isna(),
        "invalid_quantity": (
            df["quantity"].isna() |
            ~np.isfinite(df["quantity"]) |
            df["quantity"].eq(0) |
            df["quantity"].mod(1).ne(0)
        ),
        "invalid_price": (
            df["unit_price"].isna() |
            ~np.isfinite(df["unit_price"]) |
            df["unit_price"].lt(0)
        )
    }

    violations = pd.DataFrame(rules).fillna(True)
    invalid_mask = violations.any(axis=1)

    audit["validation_violations"] = {
        col: int(value)
        for col, value in violations.sum().items()
    }

    rejected = df.loc[invalid_mask].copy()

    rejected["rejection_reason"] = (
        violations.loc[invalid_mask]
        .apply(
            lambda row: "; ".join(row.index[row]),
            axis=1
        )
    )

    clean = df.loc[~invalid_mask].copy()

    # 6. Handle non-essential missing values
    clean["description"] = clean["description"].fillna(
        "Unknown"
    )

    clean["country"] = clean["country"].fillna(
        "Unknown"
    )

    clean["quantity"] = clean["quantity"].astype("int64")

    # 7. Classify transactions
    cancellation = (
        clean["invoice_id"]
        .str.upper()
        .str.startswith("C", na=False)
    )

    clean["transaction_type"] = np.select(
        [
            cancellation,
            clean["quantity"].lt(0)
        ],
        [
            "Cancellation",
            "Negative Adjustment"
        ],
        default="Sale"
    )

    # 8. Feature engineering
    clean["transaction_value"] = (
        clean["quantity"] * clean["unit_price"]
    ).round(2)

    clean["year"] = clean["invoice_date"].dt.year
    clean["month"] = clean["invoice_date"].dt.month

    clean["year_month"] = (
        clean["invoice_date"].dt.strftime("%Y-%m")
    )

    clean["day_of_week"] = (
        clean["invoice_date"].dt.day_name()
    )

    clean["zero_price_flag"] = clean["unit_price"].eq(0)

    # 9. Final audit summary
    audit.update({
        "accepted_records": len(clean),
        "rejected_records": len(rejected),
        "records_reconciled": (
            original_count == len(clean) + len(rejected)
        ),
        "missing_customer_ids": int(
            clean["customer_id"].isna().sum()
        ),
        "zero_price_records": int(
            clean["zero_price_flag"].sum()
        ),
        "transaction_types": {
            str(key): int(value)
            for key, value in
            clean["transaction_type"].value_counts().items()
        }
    })

    # 10. Reconciliation check
    assert original_count == len(clean) + len(rejected), (
        "Record reconciliation failed"
    )

    return clean, rejected, audit


def save_outputs(clean, rejected, audit):
    """Persist transformed data and audit results."""

    processed_path = ROOT / "data" / "processed"
    rejected_path = ROOT / "data" / "rejected"
    reports_path = ROOT / "reports"

    for path in [processed_path, rejected_path, reports_path]:
        path.mkdir(parents=True, exist_ok=True)

    clean.to_csv(
        processed_path / "retail_transactions.csv",
        index=False
    )

    rejected.to_csv(
        rejected_path / "rejected_transactions.csv",
        index=False
    )

    with open(
        reports_path / "data_quality_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(audit, file, indent=4)

    print("\nData Quality Report:")
    print(json.dumps(audit, indent=4))


if __name__ == "__main__":
    raw = extract_data()
    clean, rejected, audit = transform_data(raw)
    save_outputs(clean, rejected, audit)