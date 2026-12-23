SELECT
    product_id,
    COALESCE(
        NULLIF(TRIM(product_category_name), ''),
        'unknown'
    ) AS category,
    ingestion_timestamp,
    batch_id
FROM {{ source('raw', 'products') }}