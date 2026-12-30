WITH daily_cloud_billing AS (

    SELECT
        billing_date,
        BillingCurrency AS billing_currency,
        SUM(total_records)
            AS total_billing_records,
        SUM(total_effective_cost)
            AS total_cloud_cost

    FROM {{ ref('daily_cloud_cost') }}

    GROUP BY
        billing_date,
        BillingCurrency

),

business_telemetry AS (

    SELECT
        billing_date,
        daily_active_users,
        premium_users,
        free_users,
        api_requests

    FROM read_parquet(
        'data/parquet/business_telemetry.parquet'
    )

),

integrated_data AS (

    SELECT
        billing.billing_date,
        billing.billing_currency,
        billing.total_billing_records,
        billing.total_cloud_cost,

        telemetry.daily_active_users,
        telemetry.premium_users,
        telemetry.free_users,
        telemetry.api_requests

    FROM daily_cloud_billing AS billing

    LEFT JOIN business_telemetry AS telemetry

        ON billing.billing_date =
           telemetry.billing_date

),

premium_allocation AS (

    SELECT
        *,

        CASE

            WHEN daily_active_users IS NULL
                THEN NULL

            WHEN daily_active_users > 0

                THEN CAST(
                    ROUND(
                        total_cloud_cost
                        * (CAST(premium_users AS DECIMAL(18, 6)) / CAST(daily_active_users AS DECIMAL(18, 6))),
                        2
                    ) AS DECIMAL(18, 2)
                )

            ELSE CAST(0 AS DECIMAL(18, 2))

        END AS premium_allocated_cost

    FROM integrated_data

),

allocated_costs AS (

    SELECT
        *,

        CASE

            WHEN daily_active_users IS NULL
                THEN NULL

            WHEN daily_active_users > 0

                THEN total_cloud_cost
- premium_allocated_cost

            ELSE 0

        END AS free_allocated_cost,

        CASE

            WHEN daily_active_users IS NULL
                THEN NULL

            WHEN daily_active_users = 0
                THEN total_cloud_cost

            ELSE 0

        END AS unallocated_cost

    FROM premium_allocation

)

SELECT
    *,

    ROUND(
        total_cloud_cost
        / NULLIF(daily_active_users, 0),
        6
    ) AS cost_per_active_user,

    ROUND(
        premium_allocated_cost
        / NULLIF(premium_users, 0),
        6
    ) AS cost_per_premium_user,

    ROUND(
        free_allocated_cost
        / NULLIF(free_users, 0),
        6
    ) AS cost_per_free_user,

    ROUND(
        total_cloud_cost
        / NULLIF(api_requests, 0),
        6
    ) AS cost_per_api_request

FROM allocated_costs
