SELECT
    category,
    COUNT(*) AS products_count,
    SUM(stock) AS total_stock,
    ROUND(AVG(price), 2) AS average_price,
    ROUND(AVG(rating), 2) AS average_rating,
    COUNT(*) FILTER (
        WHERE stock = 0
    ) AS out_of_stock_count
FROM {{ ref('stg_api_products') }}
GROUP BY category