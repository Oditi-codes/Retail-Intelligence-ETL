import pandas as pd
from sqlalchemy import text

from extract import ROOT
from load import engine


def run_analytics():
    """Execute SQL queries and export analytical reports."""

    sql_file = ROOT / "sql" / "analytics.sql"

    queries = [
        query.strip()
        for query in sql_file.read_text(
            encoding="utf-8"
        ).split(";")
        if query.strip()
    ]

    report_names = [
        "executive_kpis",
        "monthly_performance",
        "top_products",
        "country_performance",
        "monthly_growth",
        "customer_retention"
    ]

    with engine.connect() as conn:

        for name, query in zip(report_names, queries):

            result = pd.read_sql_query(
                text(query), conn
            )

            result.to_csv(
                ROOT / "reports" / f"{name}.csv",
                index=False
            )

            print(f"\n{name.upper()}")
            print(result.to_string(index=False))


if __name__ == "__main__":
    run_analytics()