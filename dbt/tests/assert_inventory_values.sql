SELECT *
FROM {{ ref('stg_api_products') }}
WHERE stock IS NULL
   OR stock < 0
   OR price IS NULL
   OR price < 0
   OR rating IS NULL
   OR rating NOT BETWEEN 0 AND 5