from pathlib import Path
from datetime import date, timedelta
import csv
import random


OUTPUT_PATH = Path("data/raw/telemetry/daily_active_users.csv")

START_DATE = date(2026, 12, 1)
END_DATE = date(2026, 12, 10)


def generate_business_telemetry():
    random_generator = random.Random(42)

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    records = []
    current_date = START_DATE

    while current_date <= END_DATE:

        daily_active_users = random_generator.randint(
            80000, 120000
        )

        premium_users = int(
            daily_active_users
            * random_generator.uniform(0.20, 0.35)
        )

        free_users = (
            daily_active_users - premium_users
        )

        api_requests = (
            daily_active_users
            * random_generator.randint(20, 50)
        )

        records.append({
            "billing_date": current_date.isoformat(),
            "daily_active_users": daily_active_users,
            "premium_users": premium_users,
            "free_users": free_users,
            "api_requests": api_requests
        })

        current_date += timedelta(days=1)

    fieldnames = [
        "billing_date",
        "daily_active_users",
        "premium_users",
        "free_users",
        "api_requests"
    ]

    with OUTPUT_PATH.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(records)

    print("\nFinOpsFlow - Business Telemetry")
    print("-" * 50)

    for record in records:
        print(record)

    print("\nTotal telemetry records:", len(records))
    print("Output file:", OUTPUT_PATH)
    print("Business telemetry generated successfully!")

    return records


if __name__ == "__main__":
    generate_business_telemetry()

import duckdb


PARQUET_OUTPUT_PATH = Path(
    "data/parquet/business_telemetry.parquet"
)


def validate_business_telemetry():

    if not OUTPUT_PATH.exists():
        generate_business_telemetry()

    connection = duckdb.connect()

    try:

        connection.read_csv(
            str(OUTPUT_PATH),
            header=True
        ).create_view("telemetry")

        results = connection.execute("""
            SELECT
                COUNT(*) AS total_records,

                COUNT(DISTINCT billing_date)
                    AS unique_dates,

                COUNT(*) FILTER (
                    WHERE billing_date IS NULL
                       OR daily_active_users IS NULL
                       OR premium_users IS NULL
                       OR free_users IS NULL
                       OR api_requests IS NULL
                ) AS missing_values,

                COUNT(*) FILTER (
                    WHERE daily_active_users < 0
                       OR premium_users < 0
                       OR free_users < 0
                       OR api_requests < 0
                ) AS invalid_values,

                COUNT(*) FILTER (
                    WHERE premium_users + free_users
                        != daily_active_users
                ) AS inconsistent_users,

                MIN(CAST(billing_date AS DATE)),

                MAX(CAST(billing_date AS DATE))

            FROM telemetry
        """).fetchone()

        (
            total_records,
            unique_dates,
            missing_values,
            invalid_values,
            inconsistent_users,
            minimum_date,
            maximum_date
        ) = results

        print("\nBusiness Telemetry Validation")
        print("=" * 50)

        print("Total records:", total_records)
        print("Unique dates:", unique_dates)
        print("Missing values:", missing_values)
        print("Invalid values:", invalid_values)
        print("Inconsistent users:", inconsistent_users)
        print("Start date:", minimum_date)
        print("End date:", maximum_date)

        if (
            total_records != 10
            or unique_dates != 10
            or missing_values != 0
            or invalid_values != 0
            or inconsistent_users != 0
            or minimum_date != START_DATE
            or maximum_date != END_DATE
        ):
            raise ValueError(
                "Business telemetry validation failed!"
            )

        print("Business telemetry validation passed!")

        return True

    finally:
        connection.close()


def convert_telemetry_to_parquet():

    validate_business_telemetry()

    PARQUET_OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = duckdb.connect()

    try:

        connection.read_csv(
            str(OUTPUT_PATH),
            header=True
        ).create_view("telemetry")

        connection.sql("""
            SELECT
                CAST(billing_date AS DATE)
                    AS billing_date,

                CAST(daily_active_users AS BIGINT)
                    AS daily_active_users,

                CAST(premium_users AS BIGINT)
                    AS premium_users,

                CAST(free_users AS BIGINT)
                    AS free_users,

                CAST(api_requests AS BIGINT)
                    AS api_requests

            FROM telemetry

            ORDER BY billing_date
        """).write_parquet(
            str(PARQUET_OUTPUT_PATH)
        )

        records = connection.read_parquet(
            str(PARQUET_OUTPUT_PATH)
        ).count("*").fetchall()[0][0]

        assert records == 10

        print("\nParquet records:", records)
        print("Parquet file:", PARQUET_OUTPUT_PATH)
        print("Parquet conversion successful!")
        print("Business Telemetry Day 2 completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    convert_telemetry_to_parquet()

TELEMETRY_SUMMARY_PATH = Path(
    "data/processed/business_telemetry_summary.parquet"
)


def analyze_business_telemetry():

    if not PARQUET_OUTPUT_PATH.exists():
        convert_telemetry_to_parquet()

    validate_business_telemetry()

    TELEMETRY_SUMMARY_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = duckdb.connect()

    try:

        connection.read_parquet(
            str(PARQUET_OUTPUT_PATH)
        ).create_view("business_telemetry")

        quality = connection.execute("""
            SELECT
                COUNT(*),
                COUNT(DISTINCT billing_date),
                COUNT(*) FILTER (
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
                MIN(billing_date),
                MAX(billing_date)
            FROM business_telemetry
        """).fetchone()

        if quality != (
            10, 10, 0, START_DATE, END_DATE
        ):
            raise ValueError(
                "Parquet telemetry quality check failed."
            )

        query = """
            WITH daily_metrics AS (
                SELECT
                    billing_date,
                    daily_active_users,
                    premium_users,
                    free_users,
                    api_requests,

                    ROUND(
                        100.0 * premium_users
                        / NULLIF(daily_active_users, 0),
                        2
                    ) AS premium_user_percentage,

                    ROUND(
                        1.0 * api_requests
                        / NULLIF(daily_active_users, 0),
                        2
                    ) AS api_requests_per_user,

                    LAG(daily_active_users) OVER (
                        ORDER BY billing_date
                    ) AS previous_day_users

                FROM business_telemetry
            )

            SELECT
                *,

                ROUND(
                    100.0 * (
                        daily_active_users
                        - previous_day_users
                    )
                    / NULLIF(previous_day_users, 0),
                    2
                ) AS daily_user_growth_percentage

            FROM daily_metrics

            ORDER BY billing_date
        """

        cursor=connection.cursor()
        cursor.execute(f"COPY({query})TO'{str(TELEMETRY_SUMMARY_PATH)}'")
        rows=cursor.execute(query).fetchall()
        cursor.close()

        print("\nFinOpsFlow - Telemetry Analytics")
        print("=" * 65)

        for row in rows:

            print(
                f"{row[0]} | "
                f"Users: {row[1]:,} | "
                f"Premium %: {row[5]} | "
                f"API/User: {row[6]} | "
                f"Growth %: {row[8]}"
            )

        summary = connection.execute("""
            SELECT
                COUNT(*),
                SUM(daily_active_users),
                SUM(premium_users),
                SUM(free_users),
                SUM(api_requests)
            FROM business_telemetry
        """).fetchone()

        days, users, premium, free, requests = summary

        if premium + free != users:
            raise ValueError(
                "Aggregate user reconciliation failed."
            )

        print("\nTelemetry Analytics Summary")
        print("=" * 50)

        print("Total days:", days)
        print(f"Total active user-days: {users:,}")
        print(f"Total premium user-days: {premium:,}")
        print(f"Total free user-days: {free:,}")
        print(f"Total API requests: {requests:,}")

        print("Parquet quality validation passed!")
        print("User reconciliation passed!")
        print("Telemetry analytics exported!")
        print("Output file:", TELEMETRY_SUMMARY_PATH)
        print("Business Telemetry Day 3 completed!")

    finally:
        connection.close()


if __name__ == "__main__":
    analyze_business_telemetry()
