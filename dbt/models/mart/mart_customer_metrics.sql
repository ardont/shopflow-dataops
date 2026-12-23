SELECT
    customer_unique_id,
    COUNT(*) AS orders_count,
    SUM(order_amount) AS total_revenue,
    ROUND(AVG(order_amount), 2) AS average_order_value,
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date
FROM {{ ref('fact_orders') }}
WHERE order_status = 'delivered'
GROUP BY customer_unique_id