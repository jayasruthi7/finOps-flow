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
