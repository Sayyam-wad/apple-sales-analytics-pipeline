WITH all_product_records AS (
    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        transaction_date
    FROM {{ ref('stg_delhi_sales') }}

    UNION ALL

    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        transaction_date
    FROM {{ ref('stg_noida_sales') }}

    UNION ALL

    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        transaction_date
    FROM {{ ref('stg_pune_sales') }}

    UNION ALL

    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        transaction_date
    FROM {{ ref('stg_hyderabad_sales') }}
),
ranked_product_records AS (
    SELECT
        product_id,
        product_name,
        category,
        unit_price,
        ROW_NUMBER() OVER (
            PARTITION BY product_id
            ORDER BY transaction_date DESC
        ) AS row_num
    FROM all_product_records
)

SELECT
    product_id,
    product_name,
    category,
    unit_price
FROM ranked_product_records
WHERE row_num = 1
