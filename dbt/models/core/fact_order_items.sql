SELECT
    i.order_id,
    i.order_item_id,
    i.product_id,
    o.customer_id,
    o.order_date,
    o.order_status,
    COALESCE(p.category, 'unknown') AS category,
    i.price,
    i.freight_value
FROM {{ ref('stg_order_items') }} AS i

LEFT JOIN {{ ref('stg_orders') }} AS o
    ON i.order_id = o.order_id

LEFT JOIN {{ ref('dim_product') }} AS p
    ON i.product_id = p.product_id