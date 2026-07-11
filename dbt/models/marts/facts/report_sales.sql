SELECT
    f.transaction_line_id,
    f.transaction_id,
    f.transaction_date,
    f.customer_id,

    f.product_id,
    p.product_name,
    p.category,

    f.city,
    f.quantity,
    f.unit_price,
    f.total_amount

FROM {{ ref('fact_sales') }} AS f
INNER JOIN {{ ref('dim_product') }} AS p
    ON f.product_id = p.product_id