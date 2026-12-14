from pathlib import Path

folders = [
    "data/raw/aws",
    "data/raw/azure",
    "data/parquet",
    "src",
    "sql",
    "tests",
    "docs"
]

for folder in folders:
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)

    placeholder = path / ".gitkeep"
    placeholder.touch(exist_ok=True)

print("Project folders created successfully!")

# Week 1 - Day 2: Pipeline readiness and file validation

import csv

def validate_billing_file(file_path, required_columns):
    path = Path(file_path)

    if not path.exists():
        print(f"Waiting for dataset: {path.name}")
        return False

    with path.open("r", newline="") as file:
        reader = csv.DictReader(file)

        missing_columns = [
            column for column in required_columns
            if column not in (reader.fieldnames or [])
        ]

        if missing_columns:
            print("Missing columns:", missing_columns)
            return False

        row_count = sum(1 for row in reader)

    if row_count == 0:
        print(f"Empty dataset: {path.name}")
        return False

    print(f"Validation successful: {path.name}")
    print("Total records:", row_count)
    return True


print("\nChecking billing pipeline readiness...")

aws_valid = validate_billing_file(
    "data/raw/aws/aws_cur.csv",
    [
        "lineItem/ProductCode",
        "lineItem/UsageAmount",
        "lineItem/UnblendedCost"
    ]
)

azure_valid = validate_billing_file(
    "data/raw/azure/azure_billing.csv",
    [
        "ServiceName",
        "Quantity",
        "CostInBillingCurrency"
    ]
)

if aws_valid and azure_valid:
    print("Both datasets are ready for ingestion.")
else:
    print("Pipeline waiting for valid billing datasets.")


# Week 1 - Day 3: Parquet file validation

import pyarrow.parquet as pq

def validate_parquet_file(file_path, expected_columns):
    path = Path(file_path)

    if not path.exists():
        print(f"Waiting for Parquet file: {path.name}")
        return False

    try:
        parquet_file = pq.ParquetFile(path)

        rows = parquet_file.metadata.num_rows
        columns = parquet_file.schema_arrow.names

        missing = [
            column for column in expected_columns
            if column not in columns
        ]

        if rows == 0 or missing:
            print(f"Invalid Parquet file: {path.name}")
            print("Missing columns:", missing)
            return False

        print(f"Parquet validation successful: {path.name}")
        print("Total records:", rows)
        print("Total columns:", len(columns))
        return True

    except Exception as error:
        print("Parquet validation error:", error)
        return False


print("\nChecking Parquet pipeline readiness...")

aws_parquet_valid = validate_parquet_file(
    "data/parquet/aws_cur.parquet",
    [
        "identity/LineItemId",
        "lineItem/UsageAccountId",
        "lineItem/UsageStartDate",
        "lineItem/ProductCode",
        "lineItem/UsageType",
        "lineItem/UsageAmount",
        "lineItem/UnblendedCost"
    ]
)

azure_parquet_valid = validate_parquet_file(
    "data/parquet/azure_billing.parquet",
    [
        "SubscriptionId",
        "Date",
        "ResourceId",
        "ResourceGroup",
        "ServiceName",
        "MeterCategory",
        "Quantity",
        "CostInBillingCurrency"
    ]
)

if aws_parquet_valid and azure_parquet_valid:
    print("Parquet pipeline is ready.")
else:
    print("Parquet pipeline validation pending.")