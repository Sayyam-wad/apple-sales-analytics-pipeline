"""Verify that the raw PostgreSQL tables contain data."""

from __future__ import annotations

from typing import Final

from sqlalchemy import text

from scripts.load_to_postgres import get_engine

RAW_TABLES: Final[list[str]] = [
    "raw_delhi_sales",
    "raw_noida_sales",
    "raw_pune_sales",
    "raw_hyderabad_sales",
]


def main() -> None:
    """Ensure each raw sales table has at least one row."""
    engine = get_engine()

    try:
        print("Verifying raw tables...")
        for table_name in RAW_TABLES:
            with engine.connect() as connection:
                result = connection.execute(text(f"SELECT COUNT(*) AS row_count FROM {table_name}"))
                row_count = result.scalar_one()

            print(f"{table_name}: {row_count} rows")
            if row_count <= 0:
                raise RuntimeError(f"Verification failed: {table_name} contains no rows.")

        print("All raw tables contain data.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
