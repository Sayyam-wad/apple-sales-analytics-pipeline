"""Generate customer data for a specific city."""

from __future__ import annotations

from typing import Any

import pandas as pd
from faker import Faker

from scripts.utils.helpers import generate_customer_id


def generate_customers(city: str, city_code: str, num_customers: int) -> pd.DataFrame:
    """Generate a DataFrame of customers for the provided city.

    Args:
        city: Human-readable city name.
        city_code: Short uppercase city code used in customer IDs.
        num_customers: Number of customers to generate.

    Returns:
        A pandas DataFrame containing customer data.

    Raises:
        ValueError: If the city, city_code, or num_customers is invalid.
    """
    if not city or not city.strip():
        raise ValueError("city cannot be empty")

    if not city_code or not city_code.strip():
        raise ValueError("city_code cannot be empty")

    if num_customers <= 0:
        raise ValueError("num_customers must be greater than 0")

    fake = Faker("en_IN")
    records: list[dict[str, Any]] = []

    for index in range(1, num_customers + 1):
        street_address = fake.street_address()
        city_address = f"{street_address}, {city}"

        records.append(
            {
                "customer_id": generate_customer_id(city_code, index),
                "customer_name": fake.name(),
                "age": fake.random_int(min=18, max=70),
                "gender": fake.random_element(elements=("Male", "Female")),
                "address": city_address,
            }
        )

    return pd.DataFrame(
        records,
        columns=["customer_id", "customer_name", "age", "gender", "address"],
    )
