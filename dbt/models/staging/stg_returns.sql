SELECT
    return_id,
    order_id,
    order_item_id,
    product_id,
    return_date,
    LOWER(TRIM(return_reason)) AS return_reason,
    refund_amount::NUMERIC(12, 2) AS refund_amount,
    source_file,
    ingestion_timestamp,
    batch_id
FROM {{ source('raw', 'returns') }}