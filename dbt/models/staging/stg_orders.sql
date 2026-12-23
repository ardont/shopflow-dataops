SELECT
    order_id,
    customer_id,
    LOWER(TRIM(order_status)) AS order_status,
    order_purchase_timestamp,
    order_purchase_timestamp::DATE AS order_date,
    order_approved_at,
    order_delivered_carrier_date,
    order_delivered_customer_date,
    order_estimated_delivery_date,
    ingestion_timestamp,
    batch_id
FROM {{ source('raw', 'orders') }}