from pathlib import Path
from decimal import Decimal
import csv
import duckdb


DATABASE_PATH = Path("finopsflow.duckdb")

PYTHON_RESULTS = Path(
    "data/processed/daily_unit_economics.csv"
)


def compare_unit_economics():

    if not DATABASE_PATH.exists():
        raise FileNotFoundError(DATABASE_PATH)

    if not PYTHON_RESULTS.exists():
        raise FileNotFoundError(PYTHON_RESULTS)

    with PYTHON_RESULTS.open(
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        python_rows = list(csv.DictReader(file))

    connection = duckdb.connect(
        str(DATABASE_PATH),
        read_only=True
    )

    try:

        cursor = connection.execute("""
            SELECT *
            FROM daily_unit_economics
            ORDER BY billing_date, billing_currency
        """)

        columns = [
            column[0]
            for column in cursor.description
        ]

        sql_rows = [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

    finally:
        connection.close()

    def python_key(row):

        return (
            row["billing_date"],
            row["billing_currency"]
        )

    def sql_key(row):

        return (
            str(row["billing_date"]),
            row["billing_currency"]
        )

    python_map = {
        python_key(row): row
        for row in python_rows
    }

    sql_map = {
        sql_key(row): row
        for row in sql_rows
    }

    if (
        len(python_map) != len(python_rows)
        or len(sql_map) != len(sql_rows)
    ):
        raise ValueError("Duplicate billing groups.")

    if set(python_map) != set(sql_map):
        raise ValueError("Billing groups do not match.")

    if len(python_map) != 10:
        raise ValueError("Expected 10 daily groups.")

    count_fields = [
        "daily_active_users",
        "premium_users",
        "free_users",
        "api_requests"
    ]

    financial_fields = [
        "total_cloud_cost",
        "premium_allocated_cost",
        "free_allocated_cost",
        "unallocated_cost"
    ]

    metric_fields = [
        "cost_per_active_user",
        "cost_per_premium_user",
        "cost_per_free_user",
        "cost_per_api_request"
    ]

    comparisons = 0
    total_records = 0
    total_cost = Decimal("0.00")

    for key in sorted(python_map):

        py = python_map[key]
        sql = sql_map[key]

        if int(py["billing_records"]) != int(
            sql["total_billing_records"]
        ):
            raise ValueError(
                f"Billing record mismatch: {key}"
            )

        comparisons += 1

        for field in count_fields:

            if int(py[field]) != int(sql[field]):
                raise ValueError(
                    f"Count mismatch: {key}, {field}"
                )

            comparisons += 1

        for field in financial_fields:

            if Decimal(py[field]) != Decimal(
                str(sql[field])
            ):
                raise ValueError(
                    f"Financial mismatch: {key}, {field}"
                )

            comparisons += 1

        for field in metric_fields:

            py_value = py[field]
            sql_value = sql[field]

            if py_value in ("", None):

                if sql_value is not None:
                    raise ValueError(
                        f"NULL mismatch: {key}, {field}"
                    )

            else:

                if sql_value is None:
                    raise ValueError(
                        f"Missing SQL metric: {key}, {field}"
                    )

                difference = abs(
                    Decimal(py_value)
- Decimal(str(sql_value))
                )

                if difference > Decimal("0.000001"):
                    raise ValueError(
                        f"Metric mismatch: {key}, {field}"
                    )

            comparisons += 1

        total_records += int(py["billing_records"])

        total_cost += Decimal(
            py["total_cloud_cost"]
        )

        print(
            f"{key[0]} | {key[1]} | "
            "Python-SQL comparison passed"
        )

    if total_records != 2000000:
        raise ValueError("Unexpected billing count.")

    if total_cost != Decimal("13629321.62"):
        raise ValueError("Unexpected total cloud cost.")

    print("\nFinal Python-SQL Reconciliation")
    print("=" * 55)

    print("Daily groups compared:", len(python_map))
    print("Field comparisons:", comparisons)
    print(f"Billing records: {total_records:,}")
    print(f"Total cloud cost: USD {total_cost:,.2f}")

    print("Count reconciliation passed!")
    print("Financial reconciliation passed!")
    print("Unit economics metric comparison passed!")
    print("dbt Unit Economics Day 4 completed!")


if __name__ == "__main__":
    compare_unit_economics()
