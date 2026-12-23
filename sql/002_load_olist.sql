BEGIN;

TRUNCATE TABLE
    ops.order_items,
    ops.orders,
    ops.customers,
    ops.products;





COPY ops.customers (
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
)
FROM '/data/olist/olist_customers_dataset.csv'
WITH (FORMAT CSV, HEADER TRUE);

COPY ops.orders (
    order_id,
    customer_id,
    order_status,
    order_purchase_timestamp,
    order_approved_at,
    order_delivered_carrier_date,
    order_delivered_customer_date,
    order_estimated_delivery_date
)
FROM '/data/olist/olist_orders_dataset.csv'
WITH (FORMAT CSV, HEADER TRUE);

COPY ops.order_items (
    order_id,
    order_item_id,
    product_id,
    seller_id,
    shipping_limit_date,
    price,
    freight_value
)






FROM '/data/olist/olist_order_items_dataset.csv'
WITH (FORMAT CSV, HEADER TRUE);

COPY ops.products (
    product_id,
    product_category_name,
    product_name_lenght,
    product_description_lenght,
    product_photos_qty,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
)
FROM '/data/olist/olist_products_dataset.csv'
WITH (FORMAT CSV, HEADER TRUE);

COMMIT;