-- FinOpsFlow - Week 2 Day 2
-- Daily cloud cost aggregation model

WITH billing_data AS (

    {% if var('use_live_focus', false) %}

    SELECT
        ProviderName,
        SubAccountId,
        ChargePeriodStart,
        ServiceCategory,
        EffectiveCost,
        BillingCurrency
    FROM focus_billing

    {% else %}

    -- Temporary sample data for independent testing

    SELECT
        'AWS' AS ProviderName,
        'ACCOUNT-001' AS SubAccountId,
        TIMESTAMP '2026-12-01 00:00:00'
            AS ChargePeriodStart,
        'Compute' AS ServiceCategory,
        CAST(100.50 AS DECIMAL(18,2))
            AS EffectiveCost,
        'USD' AS BillingCurrency

    UNION ALL

    SELECT
        'AWS',
        'ACCOUNT-001',
        TIMESTAMP '2026-12-01 00:00:00',
        'Compute',
        CAST(50.00 AS DECIMAL(18,2)),
        'USD'

    UNION ALL

    SELECT
        'Azure',
        'SUB-001',
        TIMESTAMP '2026-12-01 00:00:00',
        'Storage',
        CAST(75.25 AS DECIMAL(18,2)),
        'USD'

    {% endif %}
)

SELECT
    CAST(ChargePeriodStart AS DATE)
        AS billing_date,

    ProviderName,
    SubAccountId,
    ServiceCategory,
    BillingCurrency,

    COUNT(*) AS total_records,

    SUM(EffectiveCost)
        AS total_effective_cost

FROM billing_data

GROUP BY
    billing_date,
    ProviderName,
    SubAccountId,
    ServiceCategory,
    BillingCurrency