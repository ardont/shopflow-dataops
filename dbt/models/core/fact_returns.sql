SELECT
    r.return_id,
    r.order_id,
    r.order_item_id,
    r.product_id,
    r.return_date,
    r.return_reason,
    r.refund_amount,
    i.price AS item_price,
    i.order_date,
    i.order_status
FROM {{ ref('stg_returns') }} AS r

LEFT JOIN {{ ref('fact_order_items') }} AS i
    ON r.order_id = i.order_id
    AND r.order_item_id = i.order_item_id
    AND r.product_id = i.product_id