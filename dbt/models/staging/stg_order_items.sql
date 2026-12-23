SELECT
    order_id,
    order_item_id,
    product_id,
    seller_id,
    shipping_limit_date,
    price::NUMERIC(12, 2) AS price,
    freight_value::NUMERIC(12, 2) AS freight_value,
    ingestion_timestamp,
    batch_id
FROM {{ source('raw', 'order_items') }}