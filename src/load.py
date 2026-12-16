import pandas as pd
from sqlalchemy import create_engine, text

from extract import ROOT

DB_PATH = ROOT / "data" / "processed" / "retail.db"

engine = create_engine(
    f"sqlite:///{DB_PATH.as_posix()}"
)


def load_data(df):
    """Load validated transactions into SQLite."""

    schema_path = ROOT / "sql" / "schema.sql"
    schema = schema_path.read_text(encoding="utf-8")

    df = df.copy()

    df["invoice_date"] = pd.to_datetime(
        df["invoice_date"]
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    with engine.begin() as conn:

        # Create database schema
        for statement in schema.split(";"):
            if statement.strip():
                conn.execute(text(statement))

        # Full-refresh loading
        conn.execute(
            text("DELETE FROM retail_transactions")
        )

        # Batch insertion
        df.to_sql(
            "retail_transactions",
            con=conn,
            if_exists="append",
            index=False,
            chunksize=5000
        )

        # Verify database record count
        loaded_count = conn.execute(
            text("SELECT COUNT(*) FROM retail_transactions")
        ).scalar()

        if loaded_count != len(df):
            raise ValueError("Database reconciliation failed")

    print(f"Loaded records: {loaded_count:,}")
    print(f"Database: {DB_PATH}")
    print("Database reconciliation successful")

    return loaded_count


if __name__ == "__main__":

    df = pd.read_csv(
        ROOT / "data" / "processed" /
        "retail_transactions.csv",
        dtype={
            "invoice_id": "string",
            "product_id": "string",
            "customer_id": "string"
        }
    )

    load_data(df)