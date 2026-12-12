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