WITH metrics AS (

SELECT *
FROM {{ ref('daily_unit_economics') }}

)

SELECT
billing_date,
billing_currency,
'Unit economics calculation mismatch' AS issue

FROM metrics

WHERE

cost_per_active_user IS DISTINCT FROM
    ROUND(
        total_cloud_cost
        / NULLIF(daily_active_users, 0),
        6
    )

OR cost_per_premium_user IS DISTINCT FROM
    ROUND(
        premium_allocated_cost
        / NULLIF(premium_users, 0),
        6
    )

OR cost_per_free_user IS DISTINCT FROM
    ROUND(
        free_allocated_cost
        / NULLIF(free_users, 0),
        6
    )

OR cost_per_api_request IS DISTINCT FROM
    ROUND(
        total_cloud_cost
        / NULLIF(api_requests, 0),
        6
    )

OR (
    daily_active_users = 0
    AND unallocated_cost
        IS DISTINCT FROM total_cloud_cost
)

OR (
    daily_active_users > 0
    AND unallocated_cost
        IS DISTINCT FROM 0
)
