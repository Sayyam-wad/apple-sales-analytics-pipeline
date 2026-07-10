"""Orchestrate the generation of customer and transaction data for all cities."""

from __future__ import annotations

from pathlib import Path

from scripts.generators.customer_generator import generate_customers
from scripts.generators.transaction_generator import generate_transactions
from scripts.utils.helpers import load_product_catalog


def main() -> None:
    """Run the end-to-end data generation flow for all cities."""
    root_dir = Path(__file__).resolve().parent.parent
    products_file = root_dir / "data" / "master" / "products.csv"
    output_dir = root_dir / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    products = load_product_catalog(str(products_file))

    cities = [
        ("Delhi", "DEL"),
        ("Noida", "NOI"),
        ("Pune", "PUN"),
        ("Hyderabad", "HYD"),
    ]

    for city, city_code in cities:
        customers = generate_customers(city, city_code, 600)
        transactions = generate_transactions(city, city_code, customers, products, 2000, 2026, 7)
        output_path = output_dir / f"{city.lower()}.csv"
        transactions.to_csv(output_path, index=False)
        print(f"{city}: {len(transactions)} rows")


if __name__ == "__main__":
    main()
