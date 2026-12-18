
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
