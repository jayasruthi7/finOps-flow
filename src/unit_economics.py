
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
