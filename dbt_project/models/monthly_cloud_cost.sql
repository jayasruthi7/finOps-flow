-- FinOpsFlow - Week 2 Day 3
-- Monthly cloud cost aggregation

WITH daily_billing AS (

    SELECT
        billing_date,
        ProviderName,
        SubAccountId,
        ServiceCategory,
        BillingCurrency,
        total_records,
        total_effective_cost

    FROM {{ ref('daily_cloud_cost') }}

)

SELECT

    CAST(
        DATE_TRUNC('month', billing_date)
        AS DATE
    ) AS billing_month,

    ProviderName,

    SubAccountId,

    ServiceCategory,

    BillingCurrency,

    SUM(total_records)
        AS monthly_records,

    SUM(total_effective_cost)
        AS monthly_effective_cost,

    COUNT(DISTINCT billing_date)
        AS active_billing_days,

    ROUND(
        SUM(total_effective_cost)
        / NULLIF(COUNT(DISTINCT billing_date), 0),
        2
    ) AS average_daily_cost

FROM daily_billing

GROUP BY
    billing_month,
    ProviderName,
    SubAccountId,
    ServiceCategory,
    BillingCurrency