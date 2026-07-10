"""Generate transaction line data for a specific city."""

from __future__ import annotations

import random
from typing import Any

import pandas as pd

from scripts.utils.helpers import (
    calculate_total_amount,
    choose_customer,
    generate_quantity,
    generate_transaction_date,
    generate_transaction_id,
    generate_transaction_line_id,
    select_product_by_weight,
)


def generate_transactions(
    city: str,
    city_code: str,
    customers: pd.DataFrame,
    products: list[dict[str, Any]],
    target_rows: int,
    year: int,
    month: int,
) -> pd.DataFrame:
    """Generate transaction rows for a city until the target row count is reached.

    Args:
        city: Human-readable city name.
        city_code: Short uppercase city code used in transaction IDs.
        customers: DataFrame containing customer records.
        products: Product catalog records.
        target_rows: Desired number of product rows to generate.
        year: Year for transaction dates.
        month: Month for transaction dates.

    Returns:
        A pandas DataFrame containing generated transaction rows.

    Raises:
        ValueError: If any required input is invalid.
    """
    if not city or not city.strip():
        raise ValueError("city cannot be empty")

    if not city_code or not city_code.strip():
        raise ValueError("city_code cannot be empty")

    if customers is None or customers.empty:
        raise ValueError("customers cannot be empty")

    if not products:
        raise ValueError("products cannot be empty")

    if target_rows <= 0:
        raise ValueError("target_rows must be greater than 0")

    customer_pool = customers.to_dict(orient="records")
    records: list[dict[str, Any]] = []
    line_counter = 1
    transaction_counter = 1

    while len(records) < target_rows:
        basket_size = random.choices([1, 2, 3], weights=[70, 25, 5], k=1)[0]
        customer = choose_customer(customer_pool)
        transaction_date = generate_transaction_date(year, month)
        transaction_id = generate_transaction_id(city_code, transaction_date, transaction_counter)

        selected_product_ids: set[str] = set()
        for _ in range(basket_size):
            if len(records) >= target_rows:
                break

            while True:
                product = select_product_by_weight(products)
                if product["product_id"] not in selected_product_ids:
                    break

            selected_product_ids.add(product["product_id"])
            quantity = generate_quantity()
            unit_price = float(product["unit_price"])
            total_amount = calculate_total_amount(quantity, unit_price)
            transaction_line_id = generate_transaction_line_id(city_code, line_counter)

            records.append(
                {
                    "transaction_line_id": transaction_line_id,
                    "transaction_id": transaction_id,
                    "transaction_date": transaction_date,
                    "city": city,
                    "customer_id": customer["customer_id"],
                    "customer_name": customer["customer_name"],
                    "age": customer["age"],
                    "gender": customer["gender"],
                    "address": customer["address"],
                    "product_id": product["product_id"],
                    "product_name": product["product_name"],
                    "category": product["category"],
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "total_amount": total_amount,
                }
            )
            line_counter += 1

        transaction_counter += 1

    return pd.DataFrame(
        records,
        columns=[
            "transaction_line_id",
            "transaction_id",
            "transaction_date",
            "city",
            "customer_id",
            "customer_name",
            "age",
            "gender",
            "address",
            "product_id",
            "product_name",
            "category",
            "quantity",
            "unit_price",
            "total_amount",
        ],
    )
