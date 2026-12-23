SELECT
    order_id,
    order_item_id,
    COUNT(*) AS duplicates
FROM {{ ref('stg_order_items') }}
GROUP BY order_id, order_item_id
HAVING COUNT(*) > 1