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