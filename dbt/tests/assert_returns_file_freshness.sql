WITH expected_files AS (
    SELECT
        'returns_' ||
        TO_CHAR(
            (NOW() AT TIME ZONE 'UTC')::DATE - days,
            'YYYY-MM-DD'
        ) || '.csv' AS filename
    FROM (VALUES (1), (2), (3)) AS t(days)
)

SELECT filename
FROM expected_files AS e

WHERE NOT EXISTS (
    SELECT 1
    FROM {{ ref('stg_returns') }} AS r
    WHERE r.source_file = e.filename
)