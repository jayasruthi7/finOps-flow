from pathlib import Path
from decimal import Decimal
import csv

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


INPUT_PATH = Path(
    "data/processed/daily_unit_economics.csv"
)

OUTPUT_PATH = Path(
    "data/processed/finopsflow_dashboard.png"
)


def load_unit_economics():

    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            "Daily unit economics CSV not found. "
            "Execute the unit economics engine first."
        )

    with INPUT_PATH.open(
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError(
            "No unit economics records available."
        )

    rows.sort(
        key=lambda row: row["billing_date"]
    )

    dates = [
        row["billing_date"]
        for row in rows
    ]

    if len(dates) != len(set(dates)):
        raise ValueError(
            "Duplicate dashboard billing dates."
        )

    currencies = {
        row["billing_currency"]
        for row in rows
    }

    if len(currencies) != 1:
        raise ValueError(
            "Dashboard requires a single currency."
        )

    return rows


def generate_financial_dashboard():

    rows = load_unit_economics()

    currency = rows[0]["billing_currency"]

    dates = [
        row["billing_date"][5:]
        for row in rows
    ]

    daily_costs = [
        Decimal(row["total_cloud_cost"])
        for row in rows
    ]

    active_users = [
        int(row["daily_active_users"])
        for row in rows
    ]

    premium_users = [
        int(row["premium_users"])
        for row in rows
    ]

    free_users = [
        int(row["free_users"])
        for row in rows
    ]

    api_requests = [
        int(row["api_requests"])
        for row in rows
    ]

    def read_metric(value):

        if value in ("", None):
            return float("nan")

        return float(value)

    cost_per_user = [
        read_metric(row["cost_per_active_user"])
        for row in rows
    ]

    cost_per_premium_user = [
        read_metric(row["cost_per_premium_user"])
        for row in rows
    ]

    cost_per_api = [
        read_metric(row["cost_per_api_request"])
        for row in rows
    ]

    premium_cost = sum(
        Decimal(row["premium_allocated_cost"])
        for row in rows
    )

    free_cost = sum(
        Decimal(row["free_allocated_cost"])
        for row in rows
    )

    unallocated_cost = sum(
        Decimal(row["unallocated_cost"])
        for row in rows
    )

    total_cost = sum(daily_costs)
    total_users = sum(active_users)
    total_premium_users = sum(premium_users)
    total_api_requests = sum(api_requests)

    total_billing_records = sum(
        int(row["billing_records"])
        for row in rows
    )

    if (
        premium_cost
        + free_cost
        + unallocated_cost
        != total_cost
    ):
        raise ValueError(
            "Dashboard cost reconciliation failed."
        )

    weighted_cost_per_user = (
        total_cost / Decimal(total_users)
        if total_users else None
    )

    weighted_premium_cost = (
        premium_cost / Decimal(total_premium_users)
        if total_premium_users else None
    )

    print("\nFinOpsFlow - Financial Dashboard")
    print("=" * 60)

    print(
        f"Total Cloud Cost: "
        f"{currency} {total_cost:,.2f}"
    )

    print(
        f"Total Billing Records: "
        f"{total_billing_records:,}"
    )

    print(
        f"Total Active User-Days: "
        f"{total_users:,}"
    )

    print(
        f"Total Premium User-Days: "
        f"{total_premium_users:,}"
    )

    print(
        f"Total API Requests: "
        f"{total_api_requests:,}"
    )

    if weighted_cost_per_user is not None:

        print(
            f"Weighted Cost per Active User-Day: "
            f"{currency} "
            f"{weighted_cost_per_user:,.6f}"
        )

    if weighted_premium_cost is not None:

        print(
            f"Weighted Cost per Premium User-Day: "
            f"{currency} "
            f"{weighted_premium_cost:,.6f}"
        )

    fig, axes = plt.subplots(
        3,
        2,
        figsize=(16, 13)
    )

    fig.suptitle(
        "FinOpsFlow - Cloud Cost Intelligence",
        fontsize=21,
        fontweight="bold"
    )

    fig.text(
        0.5,
        0.945,
        f"Simulated Cloud Cost: "
        f"{currency} {total_cost:,.2f}"
        f" | Billing Records: "
        f"{total_billing_records:,}"
        f" | Active User-Days: "
        f"{total_users:,}",
        ha="center",
        fontsize=11
    )

    # Chart 1: Daily cloud expenditure

    axes[0, 0].bar(
        dates,
        [float(cost) for cost in daily_costs],
        color="#2563EB"
    )

    axes[0, 0].set_title(
        "Daily Cloud Expenditure"
    )

    axes[0, 0].set_ylabel(currency)

    axes[0, 0].yaxis.set_major_formatter(
        FuncFormatter(
            lambda value, position:
                f"{value / 1000000:.2f}M"
        )
    )

    # Chart 2: Daily active users

    axes[0, 1].plot(
        dates,
        active_users,
        marker="o",
        color="#16A34A"
    )

    axes[0, 1].set_title(
        "Daily Active Users"
    )

    axes[0, 1].set_ylabel("Users")

    # Chart 3: Unit economics

    axes[1, 0].plot(
        dates,
        cost_per_user,
        marker="o",
        label="Active User"
    )

    axes[1, 0].plot(
        dates,
        cost_per_premium_user,
        linestyle="--",
        label="Premium User"
    )

    axes[1, 0].set_title(
        "Daily Cost per User"
    )

    axes[1, 0].set_ylabel(currency)
    axes[1, 0].legend()

    # Chart 4: User distribution

    axes[1, 1].bar(
        dates,
        premium_users,
        label="Premium Users",
        color="#7C3AED"
    )

    axes[1, 1].bar(
        dates,
        free_users,
        bottom=premium_users,
        label="Free Users",
        color="#94A3B8"
    )

    axes[1, 1].set_title(
        "Daily User Distribution"
    )

    axes[1, 1].legend()

    # Chart 5: Cloud cost allocation

    allocation_values = [
        float(premium_cost),
        float(free_cost),
        float(unallocated_cost)
    ]

    if total_cost > 0:

        axes[2, 0].pie(
            allocation_values,
            labels=[
                "Premium",
                "Free",
                "Unallocated"
            ],
            autopct="%1.1f%%",
            startangle=90,
            colors=[
                "#7C3AED",
                "#2563EB",
                "#94A3B8"
            ]
        )

    else:

        axes[2, 0].text(
            0.5,
            0.5,
            "No cloud costs",
            ha="center"
        )

    axes[2, 0].set_title(
        "Cloud Cost Allocation"
    )

    # Chart 6: Cost per API request

    axes[2, 1].plot(
        dates,
        cost_per_api,
        marker="o",
        color="#EA580C"
    )

    axes[2, 1].set_title(
        "Cost per API Request"
    )

    axes[2, 1].set_ylabel(currency)

    for axis in axes.flat:

        if axis is not axes[2, 0]:

            axis.tick_params(
                axis="x",
                rotation=45
            )

            axis.grid(
                axis="y",
                alpha=0.25
            )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fig.tight_layout(
        rect=[0, 0, 1, 0.91]
    )

    fig.savefig(
        OUTPUT_PATH,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("\nDashboard Validation")
    print("=" * 50)

    print("Dashboard records:", len(rows))
    print("Visualizations generated: 6")
    print("Cost reconciliation passed!")
    print("Dashboard file:", OUTPUT_PATH)
    print("Financial Dashboard Day 3 completed!")


if __name__ == "__main__":
    generate_financial_dashboard()