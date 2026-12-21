from pathlib import Path
import pyarrow.parquet as pq

AWS_FOCUS_MAPPING = {
    "lineItem/UsageAccountId": "SubAccountId",
    "lineItem/UsageStartDate": "ChargePeriodStart",
    "lineItem/ProductCode": "ServiceName",
    "lineItem/UsageAmount": "ConsumedQuantity",
    "lineItem/UnblendedCost": "EffectiveCost"
}

AWS_PROVIDER = "AWS"

AWS_PARQUET_PATH = Path(
    "data/parquet/aws_cur.parquet"
)


def validate_aws_mapping():
    print("AWS to FOCUS Column Mapping")
    print("=" * 40)

    for source, target in AWS_FOCUS_MAPPING.items():
        print(f"{source} -> {target}")

    if not AWS_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "AWS Parquet dataset not found."
        )

    parquet_file = pq.ParquetFile(AWS_PARQUET_PATH)
    source_columns = parquet_file.schema_arrow.names

    missing_columns = [
        column for column in AWS_FOCUS_MAPPING
        if column not in source_columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing AWS columns: {missing_columns}"
        )

    print("\nProvider:", AWS_PROVIDER)
    print("Total mapped columns:", len(AWS_FOCUS_MAPPING))
    print("AWS source records:", parquet_file.metadata.num_rows)
    print("AWS mapping validation passed!")


if __name__ == "__main__":
    validate_aws_mapping()

import duckdb

AWS_FOCUS_OUTPUT = Path(
    "data/parquet/aws_focus.parquet"
)


def normalize_aws_billing():
    print("\nStarting AWS FOCUS normalization...")

    if not AWS_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "AWS source dataset not found."
        )

    connection = duckdb.connect()

    try:
        connection.execute("""
            CREATE OR REPLACE TEMP VIEW aws_focus AS
            SELECT
                CAST('AWS' AS VARCHAR)
                    AS ProviderName,

                CAST(NULL AS VARCHAR)
                    AS BillingAccountId,

                CAST("lineItem/UsageAccountId" AS VARCHAR)
                    AS SubAccountId,

                CAST("lineItem/UsageStartDate" AS TIMESTAMP)
                    AS ChargePeriodStart,

                CAST("lineItem/UsageStartDate" AS TIMESTAMP)
                    + INTERVAL 1 DAY
                    AS ChargePeriodEnd,

                CAST("lineItem/ProductCode" AS VARCHAR)
                    AS ServiceName,

                CASE
                    WHEN "lineItem/ProductCode" = 'AmazonEC2'
                        THEN 'Compute'
                    WHEN "lineItem/ProductCode" = 'AmazonS3'
                        THEN 'Storage'
                    WHEN "lineItem/ProductCode" = 'AmazonRDS'
                        THEN 'Database'
                    ELSE 'Other'
                END AS ServiceCategory,

                CAST(NULL AS VARCHAR)
                    AS ResourceId,

                CAST("lineItem/UsageAmount" AS DOUBLE)
                    AS ConsumedQuantity,

                CAST('USD' AS VARCHAR)
                    AS BillingCurrency,

                CAST("lineItem/UnblendedCost" AS DECIMAL(18,2))
                    AS EffectiveCost

            FROM read_parquet(
                'data/parquet/aws_cur.parquet'
            )
        """)

        connection.table("aws_focus").write_parquet(
            str(AWS_FOCUS_OUTPUT)
        )

        source_count = connection.execute("""
            SELECT COUNT(*)
            FROM read_parquet(
                'data/parquet/aws_cur.parquet'
            )
        """).fetchone()[0]

        normalized_count, total_cost = connection.execute("""
            SELECT COUNT(*), SUM(EffectiveCost)
            FROM aws_focus
        """).fetchone()

        print("Source records:", source_count)
        print("Normalized records:", normalized_count)
        print("FOCUS columns:", 11)
        print("Total effective cost:", total_cost)
        print("Output file:", AWS_FOCUS_OUTPUT)

        if source_count != normalized_count:
            raise ValueError("Record count mismatch!")

        print("AWS FOCUS normalization completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    normalize_aws_billing()

def audit_aws_normalization():
    print("\nStarting AWS normalization audit...")

    if not AWS_FOCUS_OUTPUT.exists():
        raise FileNotFoundError(
            "Normalized AWS dataset not found."
        )

    connection = duckdb.connect()

    try:
        source_count, source_cost = connection.execute("""
            SELECT
                COUNT(*),
                SUM(CAST(
                    "lineItem/UnblendedCost"
                    AS DECIMAL(18,2)
                ))
            FROM read_parquet(
                'data/parquet/aws_cur.parquet'
            )
        """).fetchone()

        result = connection.execute("""
            SELECT
                COUNT(*),
                SUM(EffectiveCost),

                COUNT(*) FILTER (
                    WHERE EffectiveCost IS NULL
                ),

                COUNT(*) FILTER (
                    WHERE ProviderName IS DISTINCT FROM 'AWS'
                ),

                COUNT(*) FILTER (
                    WHERE ChargePeriodStart IS NULL
                    OR ChargePeriodEnd IS NULL
                    OR ChargePeriodEnd <= ChargePeriodStart
                )

            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )
        """).fetchone()

        normalized_count = result[0]
        normalized_cost = result[1]
        missing_costs = result[2]
        invalid_providers = result[3]
        invalid_periods = result[4]

        cost_difference = source_cost - normalized_cost

        print("Source records:", source_count)
        print("Normalized records:", normalized_count)
        print("Source billing cost:", source_cost)
        print("Normalized effective cost:", normalized_cost)
        print("Cost difference:", cost_difference)
        print("Missing costs:", missing_costs)
        print("Invalid providers:", invalid_providers)
        print("Invalid charge periods:", invalid_periods)

        if (
            source_count > 0
            and source_count == normalized_count
            and cost_difference == 0
            and missing_costs == 0
            and invalid_providers == 0
            and invalid_periods == 0
        ):
            print("AWS normalization audit passed!")
        else:
            raise ValueError(
                "AWS normalization audit failed!"
            )

    finally:
        connection.close()


if __name__ == "__main__":
    audit_aws_normalization()

def validate_aws_service_categories():
    print("\nStarting AWS service validation...")

    connection = duckdb.connect()

    try:
        results = connection.execute("""
            SELECT
                ServiceName,
                ServiceCategory,
                COUNT(*) AS total_records,
                SUM(EffectiveCost) AS total_cost

            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )

            GROUP BY ServiceName, ServiceCategory
            ORDER BY ServiceName
        """).fetchall()

        print("\nAWS service category summary:")

        for record in results:
            print(record)

        invalid_categories = connection.execute("""
            SELECT COUNT(*)
            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )
            WHERE ServiceCategory IS DISTINCT FROM
                CASE
                    WHEN ServiceName = 'AmazonEC2'
                        THEN 'Compute'
                    WHEN ServiceName = 'AmazonS3'
                        THEN 'Storage'
                    WHEN ServiceName = 'AmazonRDS'
                        THEN 'Database'
                    ELSE 'Other'
                END
        """).fetchone()[0]

        missing_accounts = connection.execute("""
            SELECT COUNT(*)
            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )
            WHERE SubAccountId IS NULL
            OR TRIM(SubAccountId) = ''
        """).fetchone()[0]

        invalid_currency = connection.execute("""
            SELECT COUNT(*)
            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )
            WHERE BillingCurrency
                IS DISTINCT FROM 'USD'
        """).fetchone()[0]

        print("\nInvalid service categories:",
              invalid_categories)

        print("Missing subaccount IDs:",
              missing_accounts)

        print("Invalid currency records:",
              invalid_currency)

        if (
            invalid_categories == 0
            and missing_accounts == 0
            and invalid_currency == 0
        ):
            print("AWS service validation passed!")
        else:
            raise ValueError(
                "AWS service validation failed!"
            )

    finally:
        connection.close()


if __name__ == "__main__":
    validate_aws_service_categories()

def final_aws_normalization_audit():
    print("\nStarting final AWS normalization audit...")

    connection = duckdb.connect()

    try:
        expected_columns = [
            "ProviderName",
            "BillingAccountId",
            "SubAccountId",
            "ChargePeriodStart",
            "ChargePeriodEnd",
            "ServiceName",
            "ServiceCategory",
            "ResourceId",
            "ConsumedQuantity",
            "BillingCurrency",
            "EffectiveCost"
        ]

        schema = connection.execute("""
            DESCRIBE SELECT *
            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )
        """).fetchall()

        actual_columns = [
            column[0] for column in schema
        ]

        print("\nAWS normalized schema:")

        for column in schema:
            print(column[0], "-", column[1])

        if actual_columns != expected_columns:
            raise ValueError("AWS schema mismatch!")

        print("\nSchema columns:", len(actual_columns))

        records, invalid_records, total_cost = (
            connection.execute("""
                SELECT
                    COUNT(*),

                    COUNT(*) FILTER (
                        WHERE ServiceCategory
                            IS DISTINCT FROM 'Compute'
                        OR EffectiveCost IS NULL
                        OR BillingCurrency
                            IS DISTINCT FROM 'USD'
                    ),

                    SUM(EffectiveCost)

                FROM read_parquet(
                    'data/parquet/aws_focus.parquet'
                )

                WHERE ServiceName = 'AmazonEC2'
            """).fetchone()
        )

        print("\nAWS EC2 normalization summary:")
        print("EC2 records:", records)
        print("Invalid EC2 records:", invalid_records)
        print("EC2 effective cost:", total_cost)

        if records == 0 or invalid_records != 0:
            raise ValueError("AWS EC2 audit failed!")

        sample = connection.execute("""
            SELECT
                ProviderName,
                ServiceName,
                ServiceCategory,
                BillingCurrency,
                EffectiveCost

            FROM read_parquet(
                'data/parquet/aws_focus.parquet'
            )

            WHERE ServiceName = 'AmazonEC2'

            LIMIT 5
        """).fetchall()

        print("\nNormalized EC2 sample records:")

        for row in sample:
            print(row)

        print("AWS schema validation passed!")
        print("AWS EC2 normalization audit passed!")
        print("AWS Week 2 tasks completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    final_aws_normalization_audit()
