"""Verify that dbt-created models exist and contain data."""

from __future__ import annotations

from typing import Final

from sqlalchemy import text

from scripts.load_to_postgres import get_engine

DBT_MODELS: Final[list[tuple[str, str]]] = [
    ("dim_customer", "dim_customer"),
    ("dim_product", "dim_product"),
    ("fact_sales", "fact_sales"),
]


def main() -> None:
    """Ensure each dbt model exists and contains at least one row."""
    engine = get_engine()

    try:
        print("Verifying dbt models...")
        for table_name, model_name in DBT_MODELS:
            with engine.connect() as connection:
                result = connection.execute(text(f"SELECT COUNT(*) AS row_count FROM {table_name}"))
                row_count = result.scalar_one()

            print(f"{model_name}: {row_count} rows")
            if row_count <= 0:
                raise RuntimeError(f"Verification failed: {model_name} contains no rows.")

        print("All dbt models contain data.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
