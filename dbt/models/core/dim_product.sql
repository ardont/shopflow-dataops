SELECT
    product_id,
    category
FROM {{ ref('stg_products') }}