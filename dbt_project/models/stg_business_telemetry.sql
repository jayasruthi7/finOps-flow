WITH business_telemetry AS (

    {% if var('use_live_telemetry', false) %}

    SELECT
        billing_date,
        daily_active_users,
        premium_users,
        free_users,
        api_requests

    FROM read_parquet(
        'data/parquet/business_telemetry.parquet'
    )

    {% else %}

    SELECT
        DATE '2026-12-01' AS billing_date,
        100000 AS daily_active_users,
        30000 AS premium_users,
        70000 AS free_users,
        4000000 AS api_requests

    UNION ALL

    SELECT
        DATE '2026-12-02',
        110000,
        33000,
        77000,
        4400000

    UNION ALL

    SELECT
        DATE '2026-12-03',
        120000,
        36000,
        84000,
        4800000

    {% endif %}

)

SELECT

    CAST(billing_date AS DATE)
        AS billing_date,

    CAST(daily_active_users AS BIGINT)
        AS daily_active_users,

    CAST(premium_users AS BIGINT)
        AS premium_users,

    CAST(free_users AS BIGINT)
        AS free_users,

    CAST(api_requests AS BIGINT)
        AS api_requests,

    ROUND(
        100.0 * premium_users
        / NULLIF(daily_active_users, 0),
        2
    ) AS premium_user_percentage

FROM business_telemetry
