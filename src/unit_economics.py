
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
