
import sys
import unittest
from pathlib import Path
from decimal import Decimal

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from src.unit_economics import (
    calculate_unit_economics,
    integrate_daily_unit_economics
)


class TestUnitEconomics(unittest.TestCase):

    def test_normal_calculation(self):

        result = calculate_unit_economics(
            100000, 10000, 3000, 7000, 500000
        )

        self.assertEqual(
            result["cost_per_active_user"],
            Decimal("10.000000")
        )

        self.assertEqual(
            result["cost_per_premium_user"],
            Decimal("10.000000")
        )

        self.assertEqual(
            result["cost_per_api_request"],
            Decimal("0.200000")
        )

    def test_cost_allocation(self):

        result = calculate_unit_economics(
            100000, 10000, 3000, 7000, 500000
        )

        self.assertEqual(
            result["premium_allocated_cost"],
            Decimal("30000.00")
        )

        self.assertEqual(
            result["free_allocated_cost"],
            Decimal("70000.00")
        )

    def test_rounding_reconciliation(self):

        result = calculate_unit_economics(
            "100.01", 3, 1, 2, 100
        )

        allocated = (
            result["premium_allocated_cost"]
            + result["free_allocated_cost"]
            + result["unallocated_cost"]
        )

        self.assertEqual(
            allocated,
            Decimal("100.01")
        )

    def test_zero_users(self):

        result = calculate_unit_economics(
            1000, 0, 0, 0, 100
        )

        self.assertIsNone(
            result["cost_per_active_user"]
        )

        self.assertEqual(
            result["unallocated_cost"],
            Decimal("1000")
        )

    def test_zero_premium_users(self):

        result = calculate_unit_economics(
            1000, 100, 0, 100, 1000
        )

        self.assertIsNone(
            result["cost_per_premium_user"]
        )

        self.assertEqual(
            result["free_allocated_cost"],
            Decimal("1000")
        )

    def test_zero_free_users(self):

        result = calculate_unit_economics(
            1000, 100, 100, 0, 1000
        )

        self.assertIsNone(
            result["cost_per_free_user"]
        )

        self.assertEqual(
            result["premium_allocated_cost"],
            Decimal("1000")
        )

    def test_zero_api_requests(self):

        result = calculate_unit_economics(
            1000, 100, 30, 70, 0
        )

        self.assertIsNone(
            result["cost_per_api_request"]
        )

    def test_negative_cost(self):

        with self.assertRaises(ValueError):

            calculate_unit_economics(
                -1000, 100, 30, 70, 1000
            )

    def test_negative_user_count(self):

        with self.assertRaises(ValueError):

            calculate_unit_economics(
                1000, 100, -10, 110, 1000
            )

    def test_inconsistent_user_counts(self):

        with self.assertRaises(ValueError):

            calculate_unit_economics(
                1000, 100, 30, 60, 1000
            )

    def test_non_integer_user_count(self):

        with self.assertRaises(ValueError):

            calculate_unit_economics(
                1000, 100.5, 30, 70, 1000
            )

    def test_complete_pipeline(self):

        rows = integrate_daily_unit_economics()

        self.assertEqual(len(rows), 10)

        self.assertEqual(
            sum(row["billing_records"] for row in rows),
            2000000
        )

        total_cost = sum(
            row["total_cloud_cost"]
            for row in rows
        )

        total_allocated = sum(
            row["premium_allocated_cost"]
            + row["free_allocated_cost"]
            + row["unallocated_cost"]
            for row in rows
        )

        self.assertEqual(
            total_cost,
            Decimal("13629321.62")
        )

        self.assertEqual(
            total_cost,
            total_allocated
        )

        self.assertEqual(
            len({
                (
                    row["billing_date"],
                    row["billing_currency"]
                )
                for row in rows
            }),
            10
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
