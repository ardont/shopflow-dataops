WITH sales AS (
    SELECT
        product_id,
        category,
        COUNT(*) AS sold_quantity,
        SUM(price) AS revenue
    FROM {{ ref('fact_order_items') }}
    WHERE order_status = 'delivered'
    GROUP BY product_id, category
),

returns AS (
    SELECT
        product_id,
        COUNT(*) AS returns_count,
        SUM(refund_amount) AS refund_amount
    FROM {{ ref('fact_returns') }}
    GROUP BY product_id
)

SELECT
    s.product_id,
    s.category,
    s.sold_quantity,
    s.revenue,
    COALESCE(r.returns_count, 0) AS returns_count,
    COALESCE(r.refund_amount, 0) AS refund_amount,
    ROUND(
        100.0 * COALESCE(r.returns_count, 0)
        / NULLIF(s.sold_quantity, 0),
        2
    ) AS return_rate
FROM sales AS s
LEFT JOIN returns AS r
    ON s.product_id = r.product_id