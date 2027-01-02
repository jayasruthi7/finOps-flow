
from pathlib import Path
from decimal import Decimal
import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = PROJECT_ROOT / "finopsflow.duckdb"


def get_daily_cloud_costs(database_path=DATABASE_PATH):
    """Extract daily cloud expenditure for anomaly detection."""

    if not Path(database_path).exists():
        raise FileNotFoundError("DuckDB database not found.")

    query = """
        SELECT
            CAST(ChargePeriodStart AS DATE) AS billing_date,
            ProviderName AS provider,
            SubAccountId AS account_id,
            ServiceName AS service_name,
            ServiceCategory AS service_category,
            BillingCurrency AS billing_currency,
            COUNT(*) AS billing_records,
            SUM(EffectiveCost) AS daily_cloud_cost
        FROM focus_billing
        GROUP BY 1, 2, 3, 4, 5, 6
        ORDER BY 1, 2, 3, 4, 5, 6
    """

    with duckdb.connect(
        str(database_path), read_only=True
    ) as con:
        result = con.execute(query)
        columns = [column[0] for column in result.description]
        return [
            dict(zip(columns, row))
            for row in result.fetchall()
        ]


def get_resource_coverage(database_path=DATABASE_PATH):
    """Inspect resource identifier availability."""

    query = """
        SELECT
            ProviderName,
            COUNT(*) AS total_records,
            COUNT(ResourceId) AS resource_records,
            COUNT(DISTINCT ResourceId) AS unique_resources
        FROM focus_billing
        GROUP BY ProviderName
        ORDER BY ProviderName
    """

    with duckdb.connect(
        str(database_path), read_only=True
    ) as con:
        return con.execute(query).fetchall()


def get_daily_resource_costs(database_path=DATABASE_PATH):
    """Extract resource-level costs when identifiers exist."""

    query = """
        SELECT
            CAST(ChargePeriodStart AS DATE) AS billing_date,
            ProviderName AS provider,
            SubAccountId AS account_id,
            ServiceName AS service_name,
            ResourceId AS resource_id,
            BillingCurrency AS billing_currency,
            COUNT(*) AS billing_records,
            SUM(EffectiveCost) AS daily_cloud_cost
        FROM focus_billing
        WHERE ResourceId IS NOT NULL
          AND TRIM(ResourceId) <> ''
        GROUP BY 1, 2, 3, 4, 5, 6
        ORDER BY 1, 2, 3, 4, 5, 6
    """

    with duckdb.connect(
        str(database_path), read_only=True
    ) as con:
        return con.execute(query).fetch_arrow_table()


def validate_daily_cloud_costs(
    records, database_path=DATABASE_PATH
):
    """Validate completeness and financial reconciliation."""

    if not records:
        raise ValueError("No daily cloud cost records found.")

    seen = set()
    aggregated = {}

    for row in records:
        key = (
            row["billing_date"],
            row["provider"],
            row["account_id"],
            row["service_name"],
            row["service_category"],
            row["billing_currency"],
        )

        if any(value is None for value in key):
            raise ValueError("Missing required grouping value.")

        if key in seen:
            raise ValueError("Duplicate daily cost group.")

        seen.add(key)

        cost = row["daily_cloud_cost"]

        if cost is None or cost < 0:
            raise ValueError("Invalid daily cloud cost.")

        if row["billing_records"] <= 0:
            raise ValueError("Invalid billing record count.")

        currency = row["billing_currency"]

        count, total = aggregated.get(
            currency, (0, Decimal("0.00"))
        )

        aggregated[currency] = (
            count + row["billing_records"],
            total + cost,
        )

    with duckdb.connect(
        str(database_path), read_only=True
    ) as con:
        source = con.execute("""
            SELECT
                BillingCurrency,
                COUNT(*),
                SUM(EffectiveCost)
            FROM focus_billing
            GROUP BY BillingCurrency
        """).fetchall()

    expected = {
        currency: (count, cost)
        for currency, count, cost in source
    }

    if aggregated != expected:
        raise ValueError("Financial reconciliation failed.")

    return aggregated

def detect_anomalies(
    records,
    window_size=3,
    threshold_percentage=30
):
    """Detect cloud cost spikes using historical averages."""

    if window_size < 2:
        raise ValueError("Window size must be at least 2.")

    threshold = Decimal(str(threshold_percentage))

    if not threshold.is_finite() or threshold <= 0:
        raise ValueError("Threshold must be positive.")

    grouped = {}
    anomalies = []

    for row in records:
        key = (
            row["provider"],
            row["account_id"],
            row["service_name"],
            row["service_category"],
            row["billing_currency"],
        )

        grouped.setdefault(key, []).append(row)

    for key, group in grouped.items():

        group.sort(key=lambda row: row["billing_date"])

        for index in range(window_size, len(group)):

            current = group[index]

            history = group[index - window_size:index]

            expected_cost = sum(
                (
                    Decimal(str(row["daily_cloud_cost"]))
                    for row in history
                ),
                Decimal("0")
            ) / Decimal(window_size)

            actual_cost = Decimal(
                str(current["daily_cloud_cost"])
            )

            if expected_cost <= 0:
                continue

            cost_difference = actual_cost - expected_cost

            percentage_increase = (
                cost_difference / expected_cost
            ) * Decimal("100")

            if percentage_increase >= threshold:

                anomalies.append({
                    "billing_date": current["billing_date"],
                    "provider": key[0],
                    "account_id": key[1],
                    "service_name": key[2],
                    "service_category": key[3],
                    "billing_currency": key[4],
                    "actual_cost": actual_cost.quantize(
                        Decimal("0.01")
                    ),
                    "expected_cost": expected_cost.quantize(
                        Decimal("0.01")
                    ),
                    "cost_difference": cost_difference.quantize(
                        Decimal("0.01")
                    ),
                    "percentage_increase":
                        percentage_increase.quantize(
                            Decimal("0.01")
                        ),
                })

    return sorted(
        anomalies,
        key=lambda row: row["percentage_increase"],
        reverse=True
    )


def test_anomaly_detection():
    """Validate detection using a controlled cost spike."""

    from datetime import date, timedelta

    sample_records = []

    for index, cost in enumerate(
        [1000, 1000, 1000, 1400]
    ):
        sample_records.append({
            "billing_date": date(2026, 12, 1)
                            + timedelta(days=index),
            "provider": "AWS",
            "account_id": "TEST-ACCOUNT",
            "service_name": "AmazonEC2",
            "service_category": "Compute",
            "billing_currency": "USD",
            "daily_cloud_cost": Decimal(str(cost)),
        })

    anomalies = detect_anomalies(sample_records)

    assert len(anomalies) == 1
    assert anomalies[0]["actual_cost"] == Decimal("1400.00")
    assert anomalies[0]["expected_cost"] == Decimal("1000.00")
    assert anomalies[0]["cost_difference"] == Decimal("400.00")
    assert anomalies[0]["percentage_increase"] == Decimal("40.00")

    print("\nControlled anomaly detection test: PASSED")
    print("Expected cost: 1,000.00")
    print("Actual cost: 1,400.00")
    print("Cost increase: 40.00%")
def main():
    print("=" * 65)
    print("FINOPSFLOW - CLOUD COST ANOMALY DETECTION")
    print("Week 4 - Day 2 Anomaly Detection")
    print("=" * 65)

    print("\nResource Identifier Coverage:")

    for provider, total, available, unique in get_resource_coverage():
        print(f"\nProvider: {provider}")
        print(f"Total records: {total:,}")
        print(f"Resource IDs available: {available:,}")
        print(f"Unique resource IDs: {unique:,}")

    records = get_daily_cloud_costs()
    totals = validate_daily_cloud_costs(records)

    print("\nDaily Cloud Cost Extraction")
    print(f"Daily cost groups: {len(records):,}")

    dates = {row["billing_date"] for row in records}
    providers = {row["provider"] for row in records}

    print(f"Unique billing dates: {len(dates)}")
    print(f"Cloud providers: {len(providers)}")

    for currency, (count, cost) in sorted(totals.items()):
        print(f"\nCurrency: {currency}")
        print(f"Total billing records: {count:,}")
        print(f"Total cloud cost: {cost:,.2f}")

    print("\nSample Daily Cost Records:")

    for row in records[:6]:
        print(
            f"{row['billing_date']} | "
            f"{row['provider']} | "
            f"{row['service_name']} | "
            f"{row['billing_currency']} "
            f"{row['daily_cloud_cost']:,.2f}"
        )

    print("\nDuplicate group validation: PASSED")
    print("Daily cost validation: PASSED")
    print("Financial reconciliation: PASSED")

    print("\nDetection granularity:")
    print("Provider, account and service level")
    print("Resource-level extraction available for future use.")

    print("\nRunning Cloud Cost Anomaly Detection")

    anomalies = detect_anomalies(
        records,
        window_size=3,
        threshold_percentage=30
    )

    print("Historical baseline: 3 previous observations")
    print("Anomaly threshold: 30%")
    print(f"Detected anomalies: {len(anomalies)}")

    for anomaly in anomalies[:10]:
        print(
            f"{anomaly['billing_date']} | "
            f"{anomaly['provider']} | "
            f"{anomaly['service_name']} | "
            f"Increase: "
            f"{anomaly['percentage_increase']}%"
        )

    if not anomalies:
        print("No significant cost spikes detected.")

    test_anomaly_detection()

    print("\nWeek 4 Day 2 anomaly detection completed!")
    print("=" * 65)

if __name__ == "__main__":
    main()
