
# FinOpsFlow - Week 2 Day 1
# Common FOCUS schema definition

import duckdb

FOCUS_SCHEMA = {
    "ProviderName": "VARCHAR",
    "BillingAccountId": "VARCHAR",
    "SubAccountId": "VARCHAR",
    "ChargePeriodStart": "TIMESTAMP",
    "ChargePeriodEnd": "TIMESTAMP",
    "ServiceName": "VARCHAR",
    "ServiceCategory": "VARCHAR",
    "ResourceId": "VARCHAR",
    "ConsumedQuantity": "DOUBLE",
    "BillingCurrency": "VARCHAR",
    "EffectiveCost": "DECIMAL(18, 2)"
}


def create_focus_table():
    connection = duckdb.connect("finopsflow.duckdb")

    columns = ", ".join(
        f'"{name}" {datatype}'
        for name, datatype in FOCUS_SCHEMA.items()
    )

    connection.execute(f"""
        CREATE TABLE IF NOT EXISTS focus_billing (
            {columns}
        )
    """)

    print("FOCUS billing table created successfully!")
    print("\nCommon FOCUS schema:")

    schema = connection.execute(
        "DESCRIBE focus_billing"
    ).fetchall()

    for column in schema:
        print(column[0], "-", column[1])

    print("\nTotal schema columns:", len(FOCUS_SCHEMA))
    print("FOCUS schema initialization completed!")

    connection.close()


if __name__ == "__main__":
    create_focus_table()


# FinOpsFlow - Week 2 Day 2
# Normalized billing schema validation

from pathlib import Path
from tempfile import TemporaryDirectory


def validate_focus_dataset(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        print("Dataset not found:", file_path)
        return False

    connection = duckdb.connect()

    try:
        dataset = connection.read_parquet(str(file_path))

        actual_columns = dataset.columns
        expected_columns = list(FOCUS_SCHEMA.keys())

        print("\nValidating:", file_path.name)

        if actual_columns != expected_columns:
            print("FOCUS column validation failed!")
            return False

        expected_types = [
            str(duckdb.sqltype(t))
            for t in FOCUS_SCHEMA.values()
        ]

        actual_types = [
            str(t) for t in dataset.types
        ]

        if actual_types != expected_types:
            print("FOCUS datatype validation failed!")
            print("Expected:", expected_types)
            print("Actual:", actual_types)
            return False

        result = dataset.aggregate("""
            COUNT(*) AS total_records,
            COUNT(*) FILTER (
                WHERE EffectiveCost IS NULL
            ) AS missing_costs,
            SUM(EffectiveCost) AS total_cost
       """).fetchall()[0]

        total_records, missing_costs, total_cost = result

        print("Total records:", total_records)
        print("Missing costs:", missing_costs)
        print("Total effective cost:", total_cost)

        if total_records > 0 and missing_costs == 0:
            print("FOCUS dataset validation passed!")
            return True

        print("FOCUS dataset validation failed!")
        return False

    finally:
        connection.close()


def test_focus_validation():
    print("\nStarting FOCUS validation test...")

    with TemporaryDirectory() as temp_dir:
        test_path = Path(temp_dir) / "focus_test.parquet"

        connection = duckdb.connect()

        columns = ", ".join(
            f'"{name}" {datatype}'
            for name, datatype in FOCUS_SCHEMA.items()
        )

        connection.execute(
            f"CREATE TABLE focus_test ({columns})"
        )

        connection.execute("""
            INSERT INTO focus_test VALUES (
                'AWS',
                'BILLING-001',
                'ACCOUNT-001',
                '2026-12-01 00:00:00',
                '2026-12-02 00:00:00',
                'AmazonEC2',
                'Compute',
                NULL,
                10.0,
                'USD',
                100.50
            )
        """)

        connection.table("focus_test").write_parquet(
            str(test_path)
        )

        connection.close()

        if not validate_focus_dataset(test_path):
            raise RuntimeError("Validation test failed!")

        print("FOCUS validation test completed!")


if __name__ == "__main__":
    test_focus_validation()


# FinOpsFlow - Week 2 Day 3
# Unified cloud billing integration

def integrate_focus_datasets(aws_path, azure_path, database_path):
    print("\nStarting unified FOCUS integration...")

    if not validate_focus_dataset(aws_path):
        raise ValueError("AWS schema validation failed!")

    if not validate_focus_dataset(azure_path):
        raise ValueError("Azure schema validation failed!")

    connection = duckdb.connect(str(database_path))

    try:
        aws_data = connection.read_parquet(str(aws_path))
        azure_data = connection.read_parquet(str(azure_path))

        aws_data.create_view("aws_normalized")
        azure_data.create_view("azure_normalized")

        connection.execute("""
            CREATE OR REPLACE TABLE focus_billing AS

            SELECT * FROM aws_normalized

            UNION ALL

            SELECT * FROM azure_normalized
        """)

        total_records = connection.execute("""
            SELECT COUNT(*) FROM focus_billing
        """).fetchone()[0]

        print("\nTotal unified records:", total_records)

        results = connection.execute("""
            SELECT
                ProviderName,
                COUNT(*) AS total_records,
                SUM(EffectiveCost) AS total_cost
            FROM focus_billing
            GROUP BY ProviderName
            ORDER BY ProviderName
        """).fetchall()

        print("\nProvider-wise billing summary:")

        for record in results:
            print(record)

        print("Unified FOCUS integration completed!")

    finally:
        connection.close()


def test_focus_integration():
    print("\nStarting integration test...")

    with TemporaryDirectory() as temp_dir:

        aws_path = Path(temp_dir) / "aws_test.parquet"
        azure_path = Path(temp_dir) / "azure_test.parquet"
        database_path = Path(temp_dir) / "integration.duckdb"

        connection = duckdb.connect()

        columns = ", ".join(
            f'"{name}" {datatype}'
            for name, datatype in FOCUS_SCHEMA.items()
        )

        connection.execute(
            f"CREATE TABLE sample_billing ({columns})"
        )

        connection.execute("""
            INSERT INTO sample_billing VALUES
            (
                'AWS', NULL, 'ACCOUNT-001',
                '2026-12-01', '2026-12-02',
                'AmazonEC2', 'Compute', NULL,
                10.0, 'USD', 100.50
            ),
            (
                'Azure', NULL, 'SUB-001',
                '2026-12-01', '2026-12-02',
                'Virtual Machines', 'Compute',
                'RESOURCE-001',
                15.0, 'USD', 150.75
            )
        """)

        connection.sql("""
            SELECT * FROM sample_billing
            WHERE ProviderName = 'AWS'
        """).write_parquet(str(aws_path))

        connection.sql("""
            SELECT * FROM sample_billing
            WHERE ProviderName = 'Azure'
        """).write_parquet(str(azure_path))

        connection.close()

        integrate_focus_datasets(
            aws_path,
            azure_path,
            database_path
        )

        print("FOCUS integration test completed!")


if __name__ == "__main__":
    test_focus_integration()


# FinOpsFlow - Week 2 Day 4
# Unified cloud cost aggregation

def aggregate_focus_costs(database_path):
    print("\nStarting FOCUS cost aggregation...")

    connection = duckdb.connect(str(database_path))

    try:
        queries = {
            "Daily cloud cost": """
                SELECT
                    CAST(ChargePeriodStart AS DATE)
                        AS billing_date,
                    BillingCurrency,
                    SUM(EffectiveCost) AS total_cost
                FROM focus_billing
                GROUP BY billing_date, BillingCurrency
                ORDER BY billing_date, BillingCurrency
            """,

            "Account-wise cloud cost": """
                SELECT
                    ProviderName,
                    SubAccountId,
                    BillingCurrency,
                    SUM(EffectiveCost) AS total_cost
                FROM focus_billing
                GROUP BY ProviderName,
                         SubAccountId,
                         BillingCurrency
                ORDER BY ProviderName, SubAccountId
            """,

            "Service category-wise cloud cost": """
                SELECT
                    ServiceCategory,
                    BillingCurrency,
                    COUNT(*) AS total_records,
                    SUM(EffectiveCost) AS total_cost
                FROM focus_billing
                GROUP BY ServiceCategory,
                         BillingCurrency
                ORDER BY ServiceCategory
            """
        }

        for heading, query in queries.items():
            print("\n" + heading + ":")

            results = connection.execute(
                query
            ).fetchall()

            for record in results:
                print(record)

        totals = connection.execute("""
            SELECT
                BillingCurrency,
                SUM(EffectiveCost)
            FROM focus_billing
            GROUP BY BillingCurrency
            ORDER BY BillingCurrency
        """).fetchall()

        print("\nTotal unified billing cost:")

        for record in totals:
            print(record)

        print("FOCUS cost aggregation completed!")

        return totals

    finally:
        connection.close()


def test_focus_aggregation():
    print("\nStarting aggregation test...")

    with TemporaryDirectory() as temp_dir:

        database_path = (
            Path(temp_dir) / "aggregation.duckdb"
        )

        connection = duckdb.connect(
            str(database_path)
        )

        columns = ", ".join(
            f'"{name}" {datatype}'
            for name, datatype in FOCUS_SCHEMA.items()
        )

        connection.execute(
            f"CREATE TABLE focus_billing ({columns})"
        )

        connection.execute("""
            INSERT INTO focus_billing VALUES
            (
                'AWS', NULL, 'ACCOUNT-001',
                '2026-12-01', '2026-12-02',
                'AmazonEC2', 'Compute', NULL,
                10.0, 'USD', 100.50
            ),
            (
                'Azure', NULL, 'SUB-001',
                '2026-12-01', '2026-12-02',
                'Virtual Machines', 'Compute',
                'RESOURCE-001',
                15.0, 'USD', 150.75
            ),
            (
                'AWS', NULL, 'ACCOUNT-001',
                '2026-12-02', '2026-12-03',
                'AmazonS3', 'Storage', NULL,
                5.0, 'USD', 50.00
            )
        """)

        connection.close()

        totals = aggregate_focus_costs(
            database_path
        )

        from decimal import Decimal

        if totals != [("USD", Decimal("301.25"))]:
            raise ValueError(
                "Aggregation test failed!"
            )

        print("FOCUS aggregation test passed!")


if __name__ == "__main__":
    test_focus_aggregation()


# FinOpsFlow - Week 2 Day 5
# Large-scale DuckDB performance benchmark

from time import perf_counter


def benchmark_focus_performance():
    print("\nStarting FOCUS performance benchmark...")

    connection = duckdb.connect()

    try:
        connection.execute("SET threads = 4")
        connection.execute("SET memory_limit = '4GB'")

        total_rows = 10_000_000

        print("Generating synthetic billing records...")

        start = perf_counter()

        connection.execute(f"""
            CREATE TABLE benchmark_billing AS
            SELECT
                CASE
                    WHEN i % 2 = 0 THEN 'AWS'
                    ELSE 'Azure'
                END AS ProviderName,

                DATE '2026-01-01'
                    + CAST(i % 365 AS INTEGER)
                    AS ChargePeriodStart,

                CAST(
                    (i % 1000 + 1) / 100.0
                    AS DECIMAL(18,2)
                ) AS EffectiveCost

            FROM range({total_rows}) AS t(i)
        """)

        generation_time = perf_counter() - start

        record_count = connection.execute("""
            SELECT COUNT(*)
            FROM benchmark_billing
        """).fetchone()[0]

        print("Total records:", record_count)
        print(
            "Data generation time:",
            round(generation_time, 4),
            "seconds"
        )

        query = """
            SELECT
                DATE_TRUNC(
                    'month', ChargePeriodStart
                ) AS billing_month,

                SUM(EffectiveCost) AS total_cost

            FROM benchmark_billing

            GROUP BY billing_month
            ORDER BY billing_month
        """

        start = perf_counter()

        results = connection.execute(
            query
        ).fetchall()

        query_time = perf_counter() - start

        print("\nMonthly cloud cost summary:")

        for record in results:
            print(record)

        print("\nMonthly groups:", len(results))

        print(
            "Aggregation query time:",
            round(query_time, 4),
            "seconds"
        )

        if record_count != total_rows:
            raise ValueError("Record count mismatch!")

        if len(results) != 12:
            raise ValueError("Monthly aggregation failed!")

        if query_time < 1:
            print("Performance target achieved!")
        else:
            print("Performance target requires optimization.")

        print("FOCUS performance benchmark completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    benchmark_focus_performance()
