import duckdb
import sys
import pyarrow.csv as arrow_csv
import pyarrow.parquet as pq

AWS_COLUMNS = [
    "identity/LineItemId",
    "lineItem/UsageAccountId",
    "lineItem/UsageStartDate",
    "lineItem/ProductCode",
    "lineItem/UsageType",
    "lineItem/UsageAmount",
    "lineItem/UnblendedCost"
]

if __name__ == "__main__":
    print("AWS Billing Dataset Columns:")

    for column in AWS_COLUMNS:
        print(column)

import csv
import random
from pathlib import Path
from datetime import date, timedelta

def generate_aws_data(num_records=10000):
    random.seed(42)

    output_path = Path("data/raw/aws/aws_cur.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    services = ["AmazonEC2", "AmazonS3", "AmazonRDS"]

    with output_path.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(AWS_COLUMNS)

        for i in range(num_records):
            usage = round(random.uniform(1, 100), 2)
            cost = round(usage * 0.12, 2)

            writer.writerow([
                f"AWS-{i + 1}",
                "123456789012",
                date(2026, 12, 1) + timedelta(days=i % 10),
                random.choice(services),
                "MockUsage",
                usage,
                cost
            ])

    print("AWS billing dataset generated successfully!")
    print("Total records:", num_records)
    print("File location:", output_path)


if __name__ == "_main_":
    generate_aws_data()

def convert_aws_to_parquet():
    csv_path = Path("data/raw/aws/aws_cur.csv")
    parquet_path = Path("data/parquet/aws_cur.parquet")

    parquet_path.parent.mkdir(parents=True, exist_ok=True)

    if not csv_path.exists():
        print("AWS CSV file not found.")
        return

    table = arrow_csv.read_csv(csv_path)

    pq.write_table(
        table,
        parquet_path,
        compression="snappy"
    )

    parquet_file = pq.ParquetFile(parquet_path)

    print("AWS Parquet conversion successful!")
    print("Total records:", parquet_file.metadata.num_rows)
    print("Total columns:", parquet_file.metadata.num_columns)
    print("File location:", parquet_path)


if __name__ == "_main_":
    generate_aws_data()
    convert_aws_to_parquet()

def generate_large_aws_dataset(num_records=1000000):
    print("\nStarting large-scale AWS data generation...")

    generate_aws_data(num_records)
    convert_aws_to_parquet()

    parquet_path = Path("data/parquet/aws_cur.parquet")
    parquet_file = pq.ParquetFile(parquet_path)

    actual_rows = parquet_file.metadata.num_rows

    print("Expected records:", num_records)
    print("Actual records:", actual_rows)
    print("Total columns:", parquet_file.metadata.num_columns)

    if actual_rows == num_records:
        print("AWS large-scale ingestion successful!")
    else:
        print("AWS record count validation failed.")

if __name__ == "__main__":
    if "--large" in sys.argv:
        generate_large_aws_dataset()
def validate_aws_data_quality():

    parquet_path = Path("data/parquet/aws_cur.parquet")

    if not parquet_path.exists():
        print("AWS Parquet dataset not found.")
        return False

    connection = duckdb.connect()

    try:
        print("\nStarting AWS data quality validation...")

        result = connection.execute("""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT "identity/LineItemId")
                    AS unique_records,
                COUNT(*) FILTER (
                    WHERE "identity/LineItemId" IS NULL
                    OR "lineItem/UsageAccountId" IS NULL
                    OR "lineItem/UsageStartDate" IS NULL
                    OR "lineItem/ProductCode" IS NULL
                    OR "lineItem/UsageType" IS NULL
                    OR "lineItem/UsageAmount" IS NULL
                    OR "lineItem/UnblendedCost" IS NULL
                ) AS missing_records,
                COUNT(*) FILTER (
                    WHERE "lineItem/UnblendedCost" < 0
                    OR "lineItem/UsageAmount" < 0
                ) AS invalid_records,
                ROUND(SUM("lineItem/UnblendedCost"), 2)
                    AS total_cost
            FROM read_parquet('data/parquet/aws_cur.parquet')
        """).fetchone()

        total, unique, missing, invalid, cost = result

        print("Total records:", total)
        print("Unique records:", unique)
        print("Duplicate records:", total - unique)
        print("Missing records:", missing)
        print("Invalid records:", invalid)
        print("Total AWS billing cost:", cost)

        if total == 1000000 and total == unique and missing == 0 and invalid == 0:
            print("AWS data quality validation passed!")
            return True

        print("AWS data quality validation failed.")
        return False

    finally:
        connection.close()


if __name__ == "__main__":
    validate_aws_data_quality()