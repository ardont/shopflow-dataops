SELECT
    order_date,
    COUNT(*) AS orders_count,
    COUNT(DISTINCT customer_unique_id) AS customers_count,
    SUM(items_count) AS items_count,
    SUM(order_amount) AS revenue,
    ROUND(AVG(order_amount), 2) AS average_order_value
FROM {{ ref('fact_orders') }}
WHERE order_status = 'delivered'
GROUP BY order_date