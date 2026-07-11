"""Load raw sales CSV files into PostgreSQL tables."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Final

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

DEFAULT_CONNECTION_STRING: Final[str] = (
    "postgresql+psycopg2://postgres:postgres@postgres:5432/apple_sales"
)

ROOT_DIR: Final[Path] = Path(__file__).resolve().parent.parent
CSV_CONFIG: Final[dict[str, tuple[Path, str]]] = {
    "Delhi": (ROOT_DIR / "data" / "raw" / "delhi.csv", "raw_delhi_sales"),
    "Noida": (ROOT_DIR / "data" / "raw" / "noida.csv", "raw_noida_sales"),
    "Pune": (ROOT_DIR / "data" / "raw" / "pune.csv", "raw_pune_sales"),
    "Hyderabad": (ROOT_DIR / "data" / "raw" / "hyderabad.csv", "raw_hyderabad_sales"),
}


def get_engine() -> Engine:
    """Create a SQLAlchemy engine using the configured database URL."""
    connection_strings = [
        os.getenv("DATABASE_URL"),
        DEFAULT_CONNECTION_STRING,
    ]

    last_error: Exception | None = None
    for connection_string in connection_strings:
        if not connection_string:
            continue

        try:
            engine = create_engine(connection_string)
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            return engine
        except Exception as exc:  # pragma: no cover - defensive fallback
            last_error = exc

    if last_error is None:
        raise RuntimeError("No database connection string was available.")

    raise RuntimeError(f"Unable to connect to PostgreSQL: {last_error}") from last_error


def load_city(csv_path: Path, table_name: str, engine: Engine) -> None:
    """Load a single CSV file into the specified PostgreSQL table."""
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    print(f"Loading {csv_path.stem.title()}...")

    try:
        data_frame = pd.read_csv(csv_path)
    except Exception as exc:
        raise RuntimeError(f"Failed to read CSV file {csv_path}: {exc}") from exc

    try:
        with engine.begin() as connection:
            connection.execute(text(f"TRUNCATE TABLE {table_name}"))
    except Exception as exc:
        raise RuntimeError(f"Failed to truncate table {table_name}: {exc}") from exc

    try:
        data_frame.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False,
            method="multi",
        )
    except Exception as exc:
        raise RuntimeError(f"Failed to load data into {table_name}: {exc}") from exc

    print(f"Loaded {len(data_frame)} rows into {table_name}")


def main() -> None:
    """Load all raw sales CSVs into PostgreSQL."""
    engine = get_engine()

    try:
        for _, (csv_path, table_name) in CSV_CONFIG.items():
            load_city(csv_path, table_name, engine)

        print("All raw tables loaded successfully.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
