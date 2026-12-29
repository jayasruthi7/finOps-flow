WITH unit_economics AS (

    SELECT *
    FROM {{ ref('daily_unit_economics') }}

),

expected_billing AS (

    SELECT
        billing_date,
        BillingCurrency AS billing_currency,
        SUM(total_records) AS expected_records,
        SUM(total_effective_cost) AS expected_cost

    FROM {{ ref('daily_cloud_cost') }}

    GROUP BY
        billing_date,
        BillingCurrency

),

invalid_metrics AS (

    SELECT
        billing_date,
        billing_currency,
        'Invalid unit economics metrics' AS issue

    FROM unit_economics

    WHERE daily_active_users IS NULL
       OR premium_users IS NULL
       OR free_users IS NULL
       OR api_requests IS NULL
       OR daily_active_users < 0
       OR premium_users < 0
       OR free_users < 0
       OR api_requests < 0
       OR premium_users + free_users
           != daily_active_users
       OR premium_allocated_cost IS NULL
       OR free_allocated_cost IS NULL
       OR unallocated_cost IS NULL
       OR premium_allocated_cost
          + free_allocated_cost
          + unallocated_cost
          != total_cloud_cost

),

duplicate_records AS (

    SELECT
        billing_date,
        billing_currency,
        'Duplicate daily billing group' AS issue

    FROM unit_economics

    GROUP BY
        billing_date,
        billing_currency

    HAVING COUNT(*) != 1

),

reconciliation_errors AS (

    SELECT
        COALESCE(
            expected.billing_date,
            actual.billing_date
        ) AS billing_date,

        COALESCE(
            expected.billing_currency,
            actual.billing_currency
        ) AS billing_currency,

        'Billing reconciliation failed' AS issue

    FROM expected_billing AS expected

    FULL OUTER JOIN unit_economics AS actual

        ON expected.billing_date =
           actual.billing_date

        AND expected.billing_currency =
            actual.billing_currency

    WHERE expected.billing_date IS NULL
       OR actual.billing_date IS NULL
       OR expected.expected_records
           != actual.total_billing_records
       OR expected.expected_cost
           != actual.total_cloud_cost

)

SELECT * FROM invalid_metrics

UNION ALL

SELECT * FROM duplicate_records

UNION ALL

SELECT * FROM reconciliation_errors
