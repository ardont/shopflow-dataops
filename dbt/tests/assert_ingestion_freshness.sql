WITH freshness AS (

    {% for table in [
        'customers',
        'orders',
        'order_items',
        'products',
        'api_products',
        'returns'
    ] %}

        SELECT
            '{{ table }}' AS table_name,
            MAX(ingestion_timestamp) AS loaded_at
        FROM {{ source('raw', table) }}

        {% if not loop.last %}
            UNION ALL
        {% endif %}

    {% endfor %}

)

SELECT *
FROM freshness
WHERE loaded_at IS NULL
   OR loaded_at < NOW() - INTERVAL '24 hours'
   