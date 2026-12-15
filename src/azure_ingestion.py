# Week 1 - Day 1: Azure billing schema
AZURE_COLUMNS = [
    "SubscriptionId",
    "Date",
    "ResourceId",
    "ResourceGroup",
    "ServiceName",
    "MeterCategory",
    "Quantity",
    "CostInBillingCurrency"
]

# Week 1 - Day 2: Mock Azure billing data generation
import csv
import random
from pathlib import Path
from datetime import date, timedelta

# Week 1 - Day 3: Azure CSV to Parquet conversion
import pyarrow.csv as arrow_csv
import pyarrow.parquet as pq

# Week 1 - Day 4: Large-scale Azure billing ingestion
import sys

# Week 1 - Day 5: Azure billing data quality validation
import duckdb


def generate_azure_data(num_records=10000):
    random.seed(43)

    output_path = Path("data/raw/azure/azure_billing.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    services = ["Virtual Machines", "Storage", "SQL Database"]

    with output_path.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(AZURE_COLUMNS)

        for i in range(num_records):
            service = random.choice(services)
            quantity = round(random.uniform(1, 100), 2)
            cost = round(quantity * 0.15, 2)

            writer.writerow([
                "SUB-001",
                date(2026, 12, 1) + timedelta(days=i % 10),
                f"RESOURCE-{i + 1}",
                "FinOps-Resources",
                service,
                service,
                quantity,
                cost
            ])

    print("Azure billing dataset generated successfully!")
    print("Total records:", num_records)
    print("File location:", output_path)


def convert_azure_to_parquet():
    csv_path = Path("data/raw/azure/azure_billing.csv")
    parquet_path = Path("data/parquet/azure_billing.parquet")

    parquet_path.parent.mkdir(parents=True, exist_ok=True)

    if not csv_path.exists():
        print("Azure CSV file not found.")
        return

    table = arrow_csv.read_csv(csv_path)

    pq.write_table(
        table,
        parquet_path,
        compression="snappy"
    )

    parquet_file = pq.ParquetFile(parquet_path)

    print("Azure Parquet conversion successful!")
    print("Total records:", parquet_file.metadata.num_rows)
    print("Total columns:", parquet_file.metadata.num_columns)
    print("File location:", parquet_path)


def generate_large_azure_dataset(num_records=1000000):
    print("\nStarting large-scale Azure data generation...")

    generate_azure_data(num_records)
    convert_azure_to_parquet()

    parquet_path = Path("data/parquet/azure_billing.parquet")
    parquet_file = pq.ParquetFile(parquet_path)

    actual_rows = parquet_file.metadata.num_rows

    print("Expected records:", num_records)
    print("Actual records:", actual_rows)
    print("Total columns:", parquet_file.metadata.num_columns)

    if actual_rows == num_records:
        print("Azure large-scale ingestion successful!")
    else:
        print("Azure record count validation failed.")


def validate_azure_data_quality():
    parquet_path = Path("data/parquet/azure_billing.parquet")

    if not parquet_path.exists():
        print("Azure Parquet dataset not found.")
        return False

    connection = duckdb.connect()

    try:
        print("\nStarting Azure data quality validation...")

        result = connection.execute("""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT ResourceId)
                    AS unique_records,
                COUNT(*) FILTER (
                    WHERE SubscriptionId IS NULL
                    OR Date IS NULL
                    OR ResourceId IS NULL
                    OR ResourceGroup IS NULL
                    OR ServiceName IS NULL
                    OR MeterCategory IS NULL
                    OR Quantity IS NULL
                    OR CostInBillingCurrency IS NULL
                ) AS missing_records,
                COUNT(*) FILTER (
                    WHERE CostInBillingCurrency < 0
                    OR Quantity < 0
                ) AS invalid_records,
                ROUND(SUM(CostInBillingCurrency), 2)
                    AS total_cost
            FROM read_parquet(
                'data/parquet/azure_billing.parquet'
            )
        """).fetchone()

        total, unique, missing, invalid, cost = result

        print("Total records:", total)
        print("Unique records:", unique)
        print("Duplicate records:", total - unique)
        print("Missing records:", missing)
        print("Invalid records:", invalid)
        print("Total Azure billing cost:", cost)

        if total == 1000000 and total == unique and missing == 0 and invalid == 0:
            print("Azure data quality validation passed!")
            return True

        print("Azure data quality validation failed.")
        return False

    finally:
        connection.close()


if __name__ == "__main__":
    if "--large" in sys.argv:
        generate_large_azure_dataset()
        validate_azure_data_quality()
    else:
        print("Azure Billing Dataset Columns:")
        for column in AZURE_COLUMNS:
            print(column)

        generate_azure_data()
        convert_azure_to_parquet()
        