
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


def main():
    print("=" * 65)
    print("FINOPSFLOW - CLOUD COST ANOMALY DETECTION")
    print("Week 4 - Day 1 Initialization")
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

    print("\nWeek 4 Day 1 initialization completed!")
    print("=" * 65)


if __name__ == "__main__":
    main()
