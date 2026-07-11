WITH all_customer_records AS (
    SELECT
        customer_id,
        customer_name,
        age,
        gender,
        address,
        city,
        transaction_date
    FROM {{ ref('stg_delhi_sales') }}

    UNION ALL

    SELECT
        customer_id,
        customer_name,
        age,
        gender,
        address,
        city,
        transaction_date
    FROM {{ ref('stg_noida_sales') }}

    UNION ALL

    SELECT
        customer_id,
        customer_name,
        age,
        gender,
        address,
        city,
        transaction_date
    FROM {{ ref('stg_pune_sales') }}

    UNION ALL

    SELECT
        customer_id,
        customer_name,
        age,
        gender,
        address,
        city,
        transaction_date
    FROM {{ ref('stg_hyderabad_sales') }}
),
ranked_customer_records AS (
    SELECT
        customer_id,
        customer_name,
        age,
        gender,
        address,
        city,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY transaction_date DESC
        ) AS row_num
    FROM all_customer_records
)

SELECT
    customer_id,
    customer_name,
    age,
    gender,
    address,
    city
FROM ranked_customer_records
WHERE row_num = 1
