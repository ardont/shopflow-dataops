SELECT *
FROM {{ ref('fact_returns') }}
WHERE item_price IS NULL
   OR order_date IS NULL
   OR return_date IS NULL
   OR refund_amount IS NULL
   OR refund_amount < 0
   OR refund_amount > item_price
   OR return_date < order_date
   OR order_status IS DISTINCT FROM 'delivered'