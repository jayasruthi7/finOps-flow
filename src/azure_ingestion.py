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


if __name__ == "__main__":
    print("Azure Billing Dataset Columns:")

    for column in AZURE_COLUMNS:
        print(column)

    generate_azure_data()
    convert_azure_to_parquet()