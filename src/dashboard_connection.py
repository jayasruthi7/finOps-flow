from pathlib import Path
import duckdb


DATABASE_PATH = Path("finopsflow.duckdb")


def connect_dashboard_database(
    database_path=DATABASE_PATH
):
    if not Path(database_path).exists():
        raise FileNotFoundError(
            "DuckDB database not found. "
            "Complete the Week 2 billing pipeline first."
        )

    connection = duckdb.connect(
        str(database_path),
        read_only=True
    )

    print("Dashboard database connected successfully!")

    return connection


def get_dashboard_kpis(connection):

    query = """
        SELECT
            BillingCurrency AS billing_currency,

            COUNT(*) AS total_billing_records,

            SUM(EffectiveCost) AS total_cloud_cost,

            COUNT(
                DISTINCT ProviderName
            ) AS total_cloud_providers,

            COUNT(
                DISTINCT ServiceCategory
            ) AS total_service_categories,

            COUNT(
                DISTINCT CAST(
                    ChargePeriodStart AS DATE
                )
            ) AS total_billing_days

        FROM focus_billing

        GROUP BY BillingCurrency

        ORDER BY BillingCurrency
    """

    results = connection.execute(
        query
    ).fetchall()

    if not results:
        raise ValueError(
            "No billing data available for dashboard."
        )

    return results


def display_dashboard_kpis(results):

    print("\nFinOpsFlow - Financial Dashboard")
    print("=" * 50)

    for row in results:

        (
            currency,
            records,
            total_cost,
            providers,
            categories,
            billing_days
        ) = row

        print("Billing Currency:", currency)

        print(
            f"Total Billing Records: {records:,}"
        )

        print(
            f"Total Cloud Cost: "
            f"{currency} {total_cost:,.2f}"
        )

        print(
            "Total Cloud Providers:",
            providers
        )

        print(
            "Total Service Categories:",
            categories
        )

        print(
            "Total Billing Days:",
            billing_days
        )

        print("-" * 50)

    print("Dashboard KPI extraction completed!")


def initialize_dashboard():

    connection = connect_dashboard_database()

    try:
        results = get_dashboard_kpis(connection)

        display_dashboard_kpis(results)

    finally:
        connection.close()

        print("Database connection closed safely.")


if __name__ == "__main__":
    initialize_dashboard()

# Week3- Day2

def get_provider_cost_breakdown(connection):

    query = """
        SELECT
            BillingCurrency AS currency,
            ProviderName AS provider,
            COUNT(*) AS billing_records,
            SUM(EffectiveCost) AS total_cost

        FROM focus_billing

        GROUP BY
            BillingCurrency,
            ProviderName

        ORDER BY
            currency,
            total_cost DESC
    """

    return connection.execute(query).fetchall()


def get_service_cost_breakdown(connection):

    query = """
        SELECT
            BillingCurrency AS currency,
            ServiceCategory AS service_category,
            COUNT(*) AS billing_records,
            SUM(EffectiveCost) AS total_cost

        FROM focus_billing

        GROUP BY
            BillingCurrency,
            ServiceCategory

        ORDER BY
            currency,
            total_cost DESC
    """

    return connection.execute(query).fetchall()


def get_daily_cost_trend(connection):

    query = """
        SELECT
            CAST(ChargePeriodStart AS DATE)
                AS billing_date,

            BillingCurrency AS currency,

            SUM(EffectiveCost)
                AS daily_cloud_cost

        FROM focus_billing

        GROUP BY
            billing_date,
            currency

        ORDER BY
            billing_date,
            currency
    """

    return connection.execute(query).fetchall()


def validate_dashboard_analytics(connection):

    from collections import defaultdict
    from decimal import Decimal

    provider_data = get_provider_cost_breakdown(
        connection
    )

    service_data = get_service_cost_breakdown(
        connection
    )

    daily_data = get_daily_cost_trend(
        connection
    )

    if not provider_data or not service_data or not daily_data:
        raise ValueError("Dashboard data is empty.")

    provider_totals = defaultdict(Decimal)
    service_totals = defaultdict(Decimal)
    daily_totals = defaultdict(Decimal)

    print("\nProvider-Wise Cloud Cost")
    print("=" * 50)

    for currency, provider, records, cost in provider_data:

        print(
            f"{provider} | {records:,} records | "
            f"{currency} {cost:,.2f}"
        )

        provider_totals[currency] += cost

    print("\nService-Wise Cloud Cost")
    print("=" * 50)

    for currency, service, records, cost in service_data:

        print(
            f"{service} | {records:,} records | "
            f"{currency} {cost:,.2f}"
        )

        service_totals[currency] += cost

    print("\nDaily Cloud Cost Trend")
    print("=" * 50)

    for billing_date, currency, cost in daily_data:

        print(
            f"{billing_date} | "
            f"{currency} {cost:,.2f}"
        )

        daily_totals[currency] += cost

    if not (
        provider_totals
        == service_totals
        == daily_totals
    ):
        raise ValueError(
            "Dashboard cost reconciliation failed!"
        )

    print("\nDashboard Reconciliation")

    for currency, total in provider_totals.items():

        print(
            f"Reconciled total: "
            f"{currency} {total:,.2f}"
        )

    print("Provider groups:", len(provider_data))
    print("Service groups:", len(service_data))
    print("Daily groups:", len(daily_data))

    print("Dashboard cost reconciliation passed!")
    print("Financial Dashboard Day 2 completed!")


def run_dashboard_analytics():

    connection = connect_dashboard_database()

    try:
        validate_dashboard_analytics(connection)

    finally:
        connection.close()


if __name__ == "__main__":
    run_dashboard_analytics()