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


# Week 1 - Day 4: Pipeline consistency testing

def compare_billing_records(provider, csv_file, parquet_file):
    csv_path = Path(csv_file)
    parquet_path = Path(parquet_file)

    print(f"\nChecking {provider} pipeline consistency...")

    if not csv_path.exists() or not parquet_path.exists():
        print(f"{provider} consistency check pending.")
        print("Required billing files are not available.")
        return False

    try:
        with csv_path.open("r", newline="") as file:
            reader = csv.DictReader(file)
            csv_rows = sum(1 for row in reader)

        parquet_data = pq.ParquetFile(parquet_path)
        parquet_rows = parquet_data.metadata.num_rows

        print("CSV records:", csv_rows)
        print("Parquet records:", parquet_rows)

        if csv_rows == parquet_rows and csv_rows > 0:
            print(f"{provider} consistency check passed!")
            return True

        print(f"{provider} consistency check failed!")
        return False

    except Exception as error:
        print("Pipeline testing error:", error)
        return False


aws_consistency = compare_billing_records(
    "AWS",
    "data/raw/aws/aws_cur.csv",
    "data/parquet/aws_cur.parquet"
)

azure_consistency = compare_billing_records(
    "Azure",
    "data/raw/azure/azure_billing.csv",
    "data/parquet/azure_billing.parquet"
)

if aws_consistency and azure_consistency:
    print("\nBilling pipeline consistency checks passed!")
else:
    print("\nBilling pipeline checks pending or unsuccessful.")


# Week 1 - Day 5: Final pipeline readiness report

def generate_pipeline_report():

    print("\nFinOpsFlow - Week 1 Pipeline Report")
    print("=" * 45)

    checks = {
        "AWS CSV validation": aws_valid,
        "Azure CSV validation": azure_valid,
        "AWS Parquet validation": aws_parquet_valid,
        "Azure Parquet validation": azure_parquet_valid,
        "AWS consistency validation": aws_consistency,
        "Azure consistency validation": azure_consistency
    }

    passed_checks = 0

    for check, status in checks.items():

        if status:
            print(f"{check}: PASSED")
            passed_checks += 1
        else:
            print(f"{check}: PENDING OR FAILED")

    print("\nTotal checks:", len(checks))
    print("Passed checks:", passed_checks)
    print("Remaining checks:", len(checks) - passed_checks)

    if all(checks.values()):
        print("Week 1 billing pipeline checks passed!")
    else:
        print("Full pipeline verification is pending.")


generate_pipeline_report()