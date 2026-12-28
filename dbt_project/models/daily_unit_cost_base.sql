WITH daily_billing AS (

    SELECT
        billing_date,
        BillingCurrency,
        ProviderName,
        total_records,
        total_effective_cost

    FROM {{ ref('daily_cloud_cost') }}

),

daily_cost_summary AS (

    SELECT
        billing_date,

        BillingCurrency AS billing_currency,

        SUM(total_records) AS total_billing_records,

        SUM(total_effective_cost) AS total_cloud_cost,

        SUM(
            CASE
                WHEN ProviderName = 'AWS'
                THEN total_effective_cost
                ELSE 0
            END
        ) AS aws_cloud_cost,

        SUM(
            CASE
                WHEN ProviderName = 'Azure'
                THEN total_effective_cost
                ELSE 0
            END
        ) AS azure_cloud_cost,

        COUNT(
            DISTINCT ProviderName
        ) AS cloud_provider_count

    FROM daily_billing

    GROUP BY
        billing_date,
        BillingCurrency

)

SELECT
    billing_date,
    billing_currency,
    total_billing_records,
    total_cloud_cost,
    aws_cloud_cost,
    azure_cloud_cost,
    cloud_provider_count

FROM daily_cost_summary
