SELECT *
FROM {{ ref('stg_order_items') }}
WHERE price IS NULL
   OR price < 0
   OR freight_value IS NULL
   OR freight_value < 0