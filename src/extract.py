from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "online_retail.xlsx"


def extract_data():
    """Extract retail transactions from the source workbook."""

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Source not found: {RAW_FILE}")

    df = pd.read_excel(
        RAW_FILE,
        dtype={
            "InvoiceNo": "string",
            "StockCode": "string",
            "CustomerID": "string"
        }
    )

    print(f"Extracted records: {len(df):,}")
    print(f"Number of columns: {len(df.columns)}")

    return df


if __name__ == "__main__":
    df = extract_data()

    print("\nFirst five records:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nExact duplicate rows:")
    print(df.duplicated().sum())