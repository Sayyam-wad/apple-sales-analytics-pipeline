WITH combined_sales AS (
    SELECT
        transaction_line_id,
        transaction_id,
        transaction_date,
        customer_id,
        product_id,
        city,
        quantity,
        unit_price,
        total_amount
    FROM {{ ref('stg_delhi_sales') }}

    UNION ALL

    SELECT
        transaction_line_id,
        transaction_id,
        transaction_date,
        customer_id,
        product_id,
        city,
        quantity,
        unit_price,
        total_amount
    FROM {{ ref('stg_noida_sales') }}

    UNION ALL

    SELECT
        transaction_line_id,
        transaction_id,
        transaction_date,
        customer_id,
        product_id,
        city,
        quantity,
        unit_price,
        total_amount
    FROM {{ ref('stg_pune_sales') }}

    UNION ALL

    SELECT
        transaction_line_id,
        transaction_id,
        transaction_date,
        customer_id,
        product_id,
        city,
        quantity,
        unit_price,
        total_amount
    FROM {{ ref('stg_hyderabad_sales') }}
),
joined_sales AS (
    SELECT
        sales.transaction_line_id,
        sales.transaction_id,
        sales.transaction_date,
        customer.customer_id,
        product.product_id,
        sales.city,
        sales.quantity,
        sales.unit_price,
        sales.total_amount
    FROM combined_sales AS sales
    -- These joins ensure each fact row references a valid customer and product dimension record.
    INNER JOIN {{ ref('dim_customer') }} AS customer
        ON sales.customer_id = customer.customer_id
    INNER JOIN {{ ref('dim_product') }} AS product
        ON sales.product_id = product.product_id
)

SELECT
    transaction_line_id,
    transaction_id,
    transaction_date,
    customer_id,
    product_id,
    city,
    quantity,
    unit_price,
    total_amount
FROM joined_sales
