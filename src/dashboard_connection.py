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