
from pathlib import Path
import duckdb


DATABASE_PATH = Path("finopsflow.duckdb")


def get_daily_cloud_cost(database_path=DATABASE_PATH):

    if not Path(database_path).exists():
        raise FileNotFoundError(
            "DuckDB database not found. "
            "Complete the Week 2 pipeline first."
        )

    connection = duckdb.connect(
        str(database_path),
        read_only=True
    )

    try:
        query = """
            SELECT
                CAST(ChargePeriodStart AS DATE) AS billing_date,
                BillingCurrency AS currency,
                COUNT(*) AS billing_records,
                SUM(EffectiveCost) AS total_cloud_cost
            FROM focus_billing
            GROUP BY billing_date, currency
            ORDER BY billing_date, currency
        """

        results = connection.execute(query).fetchall()

        if not results:
            raise ValueError("No billing records available.")

        print("\nFinOpsFlow - Unit Economics Engine")
        print("-" * 65)

        for date, currency, records, cost in results:
            print(
                f"{date} | {currency} | "
                f"Records: {records:,} | Cost: {cost:,.2f}"
            )

        print("\nDaily billing groups:", len(results))
        print("Unit Economics Engine initialized successfully!")

        return results

    finally:
        connection.close()

if __name__ == "__main__":
    get_daily_cloud_cost()


from decimal import Decimal, ROUND_HALF_UP


def calculate_unit_economics(
    total_cloud_cost,
    daily_active_users,
    premium_users,
    free_users,
    api_requests
):
    total_cloud_cost = Decimal(str(total_cloud_cost))

    if not total_cloud_cost.is_finite() or total_cloud_cost < 0:
        raise ValueError("Invalid cloud cost.")

    metrics = [
        daily_active_users,
        premium_users,
        free_users,
        api_requests
    ]

    if any(
        type(value) is not int or value < 0
        for value in metrics
    ):
        raise ValueError("Invalid business metrics.")

    if premium_users + free_users != daily_active_users:
        raise ValueError("User counts do not reconcile.")

    def safe_divide(cost, quantity):
        if quantity == 0:
            return None

        return (cost / Decimal(quantity)).quantize(
            Decimal("0.000001"),
            rounding=ROUND_HALF_UP
        )

    if daily_active_users > 0:
        premium_allocated_cost = (
            total_cloud_cost
            * Decimal(premium_users)
            / Decimal(daily_active_users)
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        free_allocated_cost = (
            total_cloud_cost - premium_allocated_cost
        )

        unallocated_cost = Decimal("0.00")

    else:
        premium_allocated_cost = Decimal("0.00")
        free_allocated_cost = Decimal("0.00")
        unallocated_cost = total_cloud_cost

    return {
        "total_cloud_cost": total_cloud_cost,
        "daily_active_users": daily_active_users,
        "premium_users": premium_users,
        "free_users": free_users,
        "api_requests": api_requests,

        "premium_allocated_cost":
            premium_allocated_cost,

        "free_allocated_cost":
            free_allocated_cost,

        "unallocated_cost":
            unallocated_cost,

        "cost_per_active_user":
            safe_divide(
                total_cloud_cost,
                daily_active_users
            ),

        "cost_per_premium_user":
            safe_divide(
                premium_allocated_cost,
                premium_users
            ),

        "cost_per_free_user":
            safe_divide(
                free_allocated_cost,
                free_users
            ),

        "cost_per_api_request":
            safe_divide(
                total_cloud_cost,
                api_requests
            )
    }


def test_unit_economics():

    print("\nFinOpsFlow - Unit Economics Calculation")
    print("=" * 55)

    results = calculate_unit_economics(
        total_cloud_cost="100000.00",
        daily_active_users=10000,
        premium_users=3000,
        free_users=7000,
        api_requests=500000
    )

    for key, value in results.items():
        print(f"{key}: {value}")

    assert results["cost_per_active_user"] == Decimal("10")
    assert results["cost_per_premium_user"] == Decimal("10")
    assert results["cost_per_free_user"] == Decimal("10")
    assert results["cost_per_api_request"] == Decimal("0.2")

    assert (
        results["premium_allocated_cost"]
        + results["free_allocated_cost"]
        + results["unallocated_cost"]
        == results["total_cloud_cost"]
    )

    zero_users = calculate_unit_economics(
        "1000.00", 0, 0, 0, 0
    )

    assert zero_users["cost_per_active_user"] is None
    assert zero_users["unallocated_cost"] == Decimal("1000")

    print("\nCost allocation validation passed!")
    print("Zero-denominator validation passed!")
    print("Unit Economics Day 2 completed successfully!")


if __name__ == "__main__":
    test_unit_economics()


import csv


TELEMETRY_PATH = Path(
    "data/parquet/business_telemetry.parquet"
)

UNIT_ECONOMICS_OUTPUT = Path(
    "data/processed/daily_unit_economics.csv"
)


def integrate_daily_unit_economics():

    if not TELEMETRY_PATH.exists():
        raise FileNotFoundError(
            "Business telemetry Parquet file not found."
        )

    daily_costs = get_daily_cloud_cost()

    connection = duckdb.connect()

    try:
        telemetry_rows = connection.execute("""
            SELECT
                billing_date,
                daily_active_users,
                premium_users,
                free_users,
                api_requests
            FROM read_parquet(?)
            ORDER BY billing_date
        """, [str(TELEMETRY_PATH)]).fetchall()

    finally:
        connection.close()

    telemetry = {}

    for row in telemetry_rows:

        billing_date = row[0]

        if billing_date is None:
            raise ValueError("Missing telemetry date.")

        if billing_date in telemetry:
            raise ValueError(
                f"Duplicate telemetry date: {billing_date}"
            )

        telemetry[billing_date] = row[1:]

    billing_dates = {
        row[0] for row in daily_costs
    }

    if billing_dates != set(telemetry):
        raise ValueError(
            "Billing and telemetry dates do not match."
        )

    results = []

    print("\nFinOpsFlow - Daily Unit Economics")
    print("=" * 70)

    for date, currency, records, cost in daily_costs:

        metrics = calculate_unit_economics(
            cost,
            *telemetry[date]
        )

        allocated_cost = (
            metrics["premium_allocated_cost"]
            + metrics["free_allocated_cost"]
            + metrics["unallocated_cost"]
        )

        if allocated_cost != cost:
            raise ValueError(
                f"Cost reconciliation failed: {date}"
            )

        result = {
            "billing_date": date.isoformat(),
            "billing_currency": currency,
            "billing_records": records,
            **metrics
        }

        results.append(result)

        print(
            f"{date} | {currency} | "
            f"Users: {metrics['daily_active_users']:,} | "
            f"Cost/User: "
            f"{metrics['cost_per_active_user']} | "
            f"Cost/Premium User: "
            f"{metrics['cost_per_premium_user']}"
        )

    UNIT_ECONOMICS_OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with UNIT_ECONOMICS_OUTPUT.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nIntegration Summary")
    print("=" * 50)

    print("Integrated daily records:", len(results))

    print(
        "Total billing records:",
        sum(row["billing_records"] for row in results)
    )

    currencies = sorted({
        row["billing_currency"] for row in results
    })

    for currency in currencies:

        currency_rows = [
            row for row in results
            if row["billing_currency"] == currency
        ]

        total_cost = sum(
            row["total_cloud_cost"]
            for row in currency_rows
        )

        total_allocated = sum(
            row["premium_allocated_cost"]
            + row["free_allocated_cost"]
            + row["unallocated_cost"]
            for row in currency_rows
        )

        print(
            f"Total cloud cost: "
            f"{currency} {total_cost:,.2f}"
        )

        print(
            f"Total allocated and unallocated cost: "
            f"{currency} {total_allocated:,.2f}"
        )

        print(
            f"Cost discrepancy: "
            f"{total_cost - total_allocated:,.2f}"
        )

    print("Date alignment validation passed!")
    print("Duplicate date validation passed!")
    print("Cost reconciliation passed!")
    print("Output file:", UNIT_ECONOMICS_OUTPUT)
    print("Unit Economics Day 3 completed successfully!")

    return results


if __name__ == "__main__":
    integrate_daily_unit_economics()
