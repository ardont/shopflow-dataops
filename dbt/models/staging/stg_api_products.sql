SELECT
    api_product_id,
    TRIM(payload->>'title') AS product_name,
    LOWER(payload->>'category') AS category,
    (payload->>'price')::NUMERIC(12, 2) AS price,
    (payload->>'stock')::INTEGER AS stock,
    (payload->>'rating')::NUMERIC(4, 2) AS rating,
    payload->>'availabilityStatus' AS availability_status,
    ingestion_timestamp,
    batch_id
FROM {{ source('raw', 'api_products') }}