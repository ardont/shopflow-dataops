WITH item_totals AS (
    SELECT
        order_id,
        COUNT(*) AS items_count,
        SUM(price) AS order_amount
    FROM {{ ref('fact_order_items') }}
    GROUP BY order_id
)

SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    o.order_date,
    o.order_status,
    COALESCE(t.items_count, 0) AS items_count,
    COALESCE(t.order_amount, 0) AS order_amount
FROM {{ ref('stg_orders') }} AS o

LEFT JOIN item_totals AS t
    ON o.order_id = t.order_id

LEFT JOIN {{ ref('dim_customer') }} AS c
    ON o.customer_id = c.customer_id