-- FinOpsFlow - Week 2 Day 4
-- Daily and monthly cost reconciliation test

WITH daily_totals AS (

    SELECT
        ProviderName,
        BillingCurrency,
        SUM(total_records) AS record_count,
        SUM(total_effective_cost) AS total_cost

    FROM {{ ref('daily_cloud_cost') }}

    GROUP BY ProviderName, BillingCurrency

),

monthly_totals AS (

    SELECT
        ProviderName,
        BillingCurrency,
        SUM(monthly_records) AS record_count,
        SUM(monthly_effective_cost) AS total_cost

    FROM {{ ref('monthly_cloud_cost') }}

    GROUP BY ProviderName, BillingCurrency

)

SELECT
    COALESCE(
        d.ProviderName,
        m.ProviderName
    ) AS provider,

    COALESCE(
        d.BillingCurrency,
        m.BillingCurrency
    ) AS currency,

    d.record_count AS daily_records,
    m.record_count AS monthly_records,

    d.total_cost AS daily_cost,
    m.total_cost AS monthly_cost

FROM daily_totals d

FULL OUTER JOIN monthly_totals m
    ON d.ProviderName = m.ProviderName
    AND d.BillingCurrency = m.BillingCurrency

WHERE d.record_count
          IS DISTINCT FROM m.record_count

   OR d.total_cost
          IS DISTINCT FROM m.total_cost

   OR d.total_cost IS NULL

   OR m.total_cost IS NULL

UNION ALL

SELECT
    'EMPTY_DATA',
    NULL,
    NULL,
    NULL,
    NULL,
    NULL

WHERE NOT EXISTS (
    SELECT 1 FROM daily_totals
)
OR NOT EXISTS (
    SELECT 1 FROM monthly_totals
)