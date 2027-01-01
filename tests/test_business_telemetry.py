from pathlib import Path
from datetime import date, timedelta
import unittest
import duckdb


CSV_PATH = Path(
    "data/raw/telemetry/daily_active_users.csv"
)

PARQUET_PATH = Path(
    "data/parquet/business_telemetry.parquet"
)

SUMMARY_PATH = Path(
    "data/processed/business_telemetry_summary.parquet"
)


class TestBusinessTelemetry(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        for path in [
            CSV_PATH,
            PARQUET_PATH,
            SUMMARY_PATH
        ]:

            if not path.exists():
                raise FileNotFoundError(path)

        cls.con = duckdb.connect()

        cls.con.read_csv(
            str(CSV_PATH),
            header=True
        ).create_view("telemetry_csv")

        cls.con.read_parquet(
            str(PARQUET_PATH)
        ).create_view("telemetry_parquet")

        cls.con.read_parquet(
            str(SUMMARY_PATH)
        ).create_view("telemetry_summary")

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def test_record_count(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_parquet
        """).fetchone()[0]

        self.assertEqual(result, 10)

    def test_unique_dates(self):

        result = self.con.execute("""
            SELECT COUNT(DISTINCT billing_date)
            FROM telemetry_parquet
        """).fetchone()[0]

        self.assertEqual(result, 10)

    def test_complete_date_coverage(self):

        actual = self.con.execute("""
            SELECT billing_date
            FROM telemetry_parquet
            ORDER BY billing_date
        """).fetchall()

        expected = [
            (date(2026, 12, 1) + timedelta(days=i),)
            for i in range(10)
        ]

        self.assertEqual(actual, expected)

    def test_no_missing_values(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_parquet
            WHERE billing_date IS NULL
               OR daily_active_users IS NULL
               OR premium_users IS NULL
               OR free_users IS NULL
               OR api_requests IS NULL
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_no_negative_values(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_parquet
            WHERE daily_active_users < 0
               OR premium_users < 0
               OR free_users < 0
               OR api_requests < 0
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_daily_user_reconciliation(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_parquet
            WHERE premium_users + free_users
                  != daily_active_users
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_csv_parquet_consistency(self):

        csv_rows = self.con.execute("""
            SELECT
                CAST(billing_date AS DATE),
                daily_active_users,
                premium_users,
                free_users,
                api_requests
            FROM telemetry_csv
            ORDER BY billing_date
        """).fetchall()

        parquet_rows = self.con.execute("""
            SELECT
                billing_date,
                daily_active_users,
                premium_users,
                free_users,
                api_requests
            FROM telemetry_parquet
            ORDER BY billing_date
        """).fetchall()

        self.assertEqual(csv_rows, parquet_rows)

    def test_summary_consistency(self):

        raw_rows = self.con.execute("""
            SELECT
                billing_date,
                daily_active_users,
                premium_users,
                free_users,
                api_requests
            FROM telemetry_parquet
            ORDER BY billing_date
        """).fetchall()

        summary_rows = self.con.execute("""
            SELECT
                billing_date,
                daily_active_users,
                premium_users,
                free_users,
                api_requests
            FROM telemetry_summary
            ORDER BY billing_date
        """).fetchall()

        self.assertEqual(raw_rows, summary_rows)

    def test_premium_percentage(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_summary
            WHERE premium_user_percentage
                  IS DISTINCT FROM
                  ROUND(
                      100.0 * premium_users
                      / NULLIF(daily_active_users, 0),
                      2
                  )
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_api_requests_per_user(self):

        result = self.con.execute("""
            SELECT COUNT(*)
            FROM telemetry_summary
            WHERE api_requests_per_user
                  IS DISTINCT FROM
                  ROUND(
                      1.0 * api_requests
                      / NULLIF(daily_active_users, 0),
                      2
                  )
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_daily_growth(self):

        result = self.con.execute("""
            WITH expected AS (
                SELECT
                    billing_date,
                    daily_active_users,
                    LAG(daily_active_users) OVER (
                        ORDER BY billing_date
                    ) AS previous_users
                FROM telemetry_parquet
            )

            SELECT COUNT(*)

            FROM expected AS e

            JOIN telemetry_summary AS s
                ON e.billing_date = s.billing_date

            WHERE s.daily_user_growth_percentage
                  IS DISTINCT FROM
                  ROUND(
                      100.0 * (
                          e.daily_active_users
                          - e.previous_users
                      )
                      / NULLIF(e.previous_users, 0),
                      2
                  )
        """).fetchone()[0]

        self.assertEqual(result, 0)

    def test_aggregate_reconciliation(self):

        users, premium, free, requests = (
            self.con.execute("""
                SELECT
                    SUM(daily_active_users),
                    SUM(premium_users),
                    SUM(free_users),
                    SUM(api_requests)
                FROM telemetry_parquet
            """).fetchone()
        )

        self.assertEqual(users, premium + free)

        self.assertGreater(users, 0)
        self.assertGreater(requests, 0)

        print("\nFinal Telemetry Summary")
        print("=" * 50)

        print(f"Active user-days: {users:,}")
        print(f"Premium user-days: {premium:,}")
        print(f"Free user-days: {free:,}")
        print(f"Total API requests: {requests:,}")
        print("Aggregate reconciliation passed!")


if __name__ == "__main__":
    unittest.main(verbosity=2)
