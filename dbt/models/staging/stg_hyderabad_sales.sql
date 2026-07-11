WITH source_data AS (
    SELECT
        transaction_line_id,
        transaction_id,
        CAST(transaction_date AS DATE) AS transaction_date,
        city,
        customer_id,
        TRIM(customer_name) AS customer_name,
        age,
        gender,
        TRIM(address) AS address,
        product_id,
        TRIM(product_name) AS product_name,
        TRIM(category) AS category,
        CAST(quantity AS INTEGER) AS quantity,
        CAST(unit_price AS NUMERIC) AS unit_price,
        CAST(total_amount AS NUMERIC) AS total_amount
    FROM {{ source('raw_sales', 'raw_hyderabad_sales') }}
)

SELECT
    transaction_line_id,
    transaction_id,
    transaction_date,
    city,
    customer_id,
    customer_name,
    age,
    gender,
    address,
    product_id,
    product_name,
    category,
    quantity,
    unit_price,
    total_amount
FROM source_data
