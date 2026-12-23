WITH expected AS (
    SELECT
        COALESCE(SUM(i.price), 0) AS revenue
    FROM {{ ref('stg_order_items') }} AS i

    JOIN {{ ref('stg_orders') }} AS o
        ON i.order_id = o.order_id

    WHERE o.order_status = 'delivered'
),

actual AS (
    SELECT
        COALESCE(SUM(revenue), 0) AS revenue
    FROM {{ ref('mart_sales_daily') }}
)

SELECT
    e.revenue AS expected_revenue,
    a.revenue AS actual_revenue
FROM expected AS e
CROSS JOIN actual AS a
WHERE e.revenue IS DISTINCT FROM a.revenue