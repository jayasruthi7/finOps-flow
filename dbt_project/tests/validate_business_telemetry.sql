WITH invalid_records AS (

    SELECT billing_date

    FROM {{ ref('stg_business_telemetry') }}

    WHERE billing_date IS NULL

       OR daily_active_users IS NULL

       OR premium_users IS NULL

       OR free_users IS NULL

       OR api_requests IS NULL

       OR daily_active_users < 0

       OR premium_users < 0

       OR free_users < 0

       OR api_requests < 0

       OR premium_users + free_users
            != daily_active_users

),

duplicate_dates AS (

    SELECT billing_date

    FROM {{ ref('stg_business_telemetry') }}

    GROUP BY billing_date

    HAVING COUNT(*) > 1

),

empty_dataset AS (

    SELECT CAST(NULL AS DATE) AS billing_date

    WHERE NOT EXISTS (

        SELECT 1

        FROM {{ ref('stg_business_telemetry') }}

    )

)

SELECT * FROM invalid_records

UNION ALL

SELECT * FROM duplicate_dates

UNION ALL

SELECT * FROM empty_dataset
