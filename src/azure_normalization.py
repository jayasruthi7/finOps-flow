# FinOpsFlow - Week 2 Day 1
# Azure to FOCUS column mapping

from pathlib import Path
import duckdb
import pyarrow.parquet as pq

AZURE_FOCUS_MAPPING = {
    "SubscriptionId": "SubAccountId",
    "Date": "ChargePeriodStart",
    "ResourceId": "ResourceId",
    "ServiceName": "ServiceName",
    "Quantity": "ConsumedQuantity",
    "CostInBillingCurrency": "EffectiveCost",
}

AZURE_PROVIDER = "Azure"
AZURE_PARQUET_PATH = Path("data/parquet/azure_billing.parquet")


def validate_azure_mapping():
    print("Azure to FOCUS Column Mapping")
    print("-" * 40)

    for source, target in AZURE_FOCUS_MAPPING.items():
        print(f"{source} -> {target}")

    if not AZURE_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "Azure Parquet dataset not found."
        )

    parquet_file = pq.ParquetFile(AZURE_PARQUET_PATH)
    source_columns = parquet_file.schema_arrow.names

    missing_columns = [
        column for column in AZURE_FOCUS_MAPPING
        if column not in source_columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing Azure columns: {missing_columns}"
        )

    print("\nProvider:", AZURE_PROVIDER)
    print("Total mapped columns:", len(AZURE_FOCUS_MAPPING))
    print("Azure source records:", parquet_file.metadata.num_rows)
    print("Azure mapping validation passed!")


# FinOpsFlow - Week 2 Day 2
# Azure billing normalization

AZURE_FOCUS_OUTPUT = Path(
    "data/parquet/azure_focus.parquet"
)


def normalize_azure_billing():
    print("\nStarting Azure FOCUS normalization...")

    if not AZURE_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "Azure source dataset not found."
        )

    connection = duckdb.connect()

    try:
        connection.execute("""
            CREATE OR REPLACE TEMP VIEW azure_focus AS
            SELECT
                CAST('Azure' AS VARCHAR)
                    AS ProviderName,

                CAST(NULL AS VARCHAR)
                    AS BillingAccountId,

                CAST(SubscriptionId AS VARCHAR)
                    AS SubAccountId,

                CAST(Date AS TIMESTAMP)
                    AS ChargePeriodStart,

                CAST(Date AS TIMESTAMP)
                    + INTERVAL 1 DAY
                    AS ChargePeriodEnd,

                CAST(ServiceName AS VARCHAR)
                    AS ServiceName,

                CASE
                    WHEN ServiceName = 'Virtual Machines'
                        THEN 'Compute'
                    WHEN ServiceName = 'Storage'
                        THEN 'Storage'
                    WHEN ServiceName = 'SQL Database'
                        THEN 'Database'
                    ELSE 'Other'
                END AS ServiceCategory,

                CAST(ResourceId AS VARCHAR)
                    AS ResourceId,

                CAST(Quantity AS DOUBLE)
                    AS ConsumedQuantity,

                CAST('USD' AS VARCHAR)
                    AS BillingCurrency,

                CAST(CostInBillingCurrency AS DECIMAL(18,2))
                    AS EffectiveCost

            FROM read_parquet(
                'data/parquet/azure_billing.parquet'
            )
        """)

        connection.table("azure_focus").write_parquet(
            str(AZURE_FOCUS_OUTPUT)
        )

        source_count = connection.execute("""
            SELECT COUNT(*)
            FROM read_parquet(
                'data/parquet/azure_billing.parquet'
            )
        """).fetchone()[0]

        normalized_count, total_cost = connection.execute("""
            SELECT COUNT(*), SUM(EffectiveCost)
            FROM azure_focus
        """).fetchone()

        print("Source records:", source_count)
        print("Normalized records:", normalized_count)
        print("FOCUS columns:", 11)
        print("Total effective cost:", total_cost)
        print("Output file:", AZURE_FOCUS_OUTPUT)

        if source_count != normalized_count:
            raise ValueError("Record count mismatch!")

        print("Azure FOCUS normalization completed!")

    finally:
        connection.close()


# FinOpsFlow - Week 2 Day 3
# Azure cost reconciliation and quality audit

def audit_azure_normalization():
    print("\nStarting Azure normalization audit...")

    if not AZURE_FOCUS_OUTPUT.exists():
        raise FileNotFoundError(
            "Normalized Azure dataset not found."
        )

    connection = duckdb.connect()

    try:
        source_count, source_cost = connection.execute("""
            SELECT
                COUNT(*),
                SUM(CAST(
                    CostInBillingCurrency
                    AS DECIMAL(18,2)
                ))
            FROM read_parquet(
                'data/parquet/azure_billing.parquet'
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
                    WHERE ProviderName IS DISTINCT FROM 'Azure'
                ),

                COUNT(*) FILTER (
                    WHERE ChargePeriodStart IS NULL
                    OR ChargePeriodEnd IS NULL
                    OR ChargePeriodEnd <= ChargePeriodStart
                )

            FROM read_parquet(
                'data/parquet/azure_focus.parquet'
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
            print("Azure normalization audit passed!")
        else:
            raise ValueError(
                "Azure normalization audit failed!"
            )

    finally:
        connection.close()


if __name__ == "__main__":
    validate_azure_mapping()
    normalize_azure_billing()
    audit_azure_normalization()
    
import duckdb


def validate_azure_service_categories(
    parquet_path: str = "data/parquet/azure_focus.parquet",
) -> None:
    print("\nStarting Azure service validation...")

    connection = duckdb.connect()

    try:
        results = connection.execute(
            """
            SELECT
                ServiceName,
                ServiceCategory,
                COUNT(*) AS total_records,
                SUM(EffectiveCost) AS total_cost
            FROM read_parquet(?)
            GROUP BY ServiceName, ServiceCategory
            ORDER BY ServiceName
            """,
            [parquet_path],
        ).fetchall()

        print("\nAzure service category summary:")
        for record in results:
            print(record)

        invalid_categories = connection.execute(
            """
            SELECT COUNT(*)
            FROM read_parquet(?)
            WHERE ServiceCategory IS DISTINCT FROM
                CASE
                    WHEN ServiceName = 'Virtual Machines' THEN 'Compute'
                    WHEN ServiceName = 'Storage' THEN 'Storage'
                    WHEN ServiceName = 'SQL Database' THEN 'Database'
                    ELSE 'Other'
                END
            """,
            [parquet_path],
        ).fetchone()[0]

        missing_accounts = connection.execute(
            """
            SELECT COUNT(*)
            FROM read_parquet(?)
            WHERE SubAccountId IS NULL
               OR TRIM(SubAccountId) = ''
            """,
            [parquet_path],
        ).fetchone()[0]

        invalid_currency = connection.execute(
            """
            SELECT COUNT(*)
            FROM read_parquet(?)
            WHERE BillingCurrency IS DISTINCT FROM 'USD'
            """,
            [parquet_path],
        ).fetchone()[0]

        print("\nInvalid service categories:", invalid_categories)
        print("Missing subaccount IDs:", missing_accounts)
        print("Invalid currency records:", invalid_currency)

        if (
            invalid_categories == 0
            and missing_accounts == 0
            and invalid_currency == 0
        ):
            print("Azure service validation passed!")
        else:
            raise ValueError("Azure service validation failed!")

    finally:
        connection.close()


if __name__ == "__main__":
    validate_azure_service_categories()    

# FinOpsFlow - Week 2 Day 5
# Final Azure normalization audit

def final_azure_normalization_audit():
    print("\nStarting final Azure normalization audit...")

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
                'data/parquet/azure_focus.parquet'
            )
        """).fetchall()

        actual_columns = [
            column[0] for column in schema
        ]

        print("\nAzure normalized schema:")

        for column in schema:
            print(column[0], "-", column[1])

        if actual_columns != expected_columns:
            raise ValueError("Azure schema mismatch!")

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
                    'data/parquet/azure_focus.parquet'
                )

                WHERE ServiceName = 'Virtual Machines'
            """).fetchone()
        )

        print("\nAzure VM normalization summary:")
        print("VM records:", records)
        print("Invalid VM records:", invalid_records)
        print("VM effective cost:", total_cost)

        if records == 0 or invalid_records != 0:
            raise ValueError("Azure VM audit failed!")

        sample = connection.execute("""
            SELECT
                ProviderName,
                ServiceName,
                ServiceCategory,
                BillingCurrency,
                EffectiveCost

            FROM read_parquet(
                'data/parquet/azure_focus.parquet'
            )

            WHERE ServiceName = 'Virtual Machines'

            LIMIT 5
        """).fetchall()

        print("\nNormalized VM sample records:")

        for row in sample:
            print(row)

        print("Azure schema validation passed!")
        print("Azure VM normalization audit passed!")
        print("Azure Week 2 tasks completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    final_azure_normalization_audit()

    