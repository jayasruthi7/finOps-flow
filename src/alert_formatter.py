from decimal import Decimal, ROUND_HALF_UP
from datetime import date
import json


def classify_severity(percentage):
    percentage = Decimal(str(percentage))

    if not percentage.is_finite():
        raise ValueError("Invalid percentage.")

    if percentage >= 100:
        return "CRITICAL"

    if percentage >= 40:
        return "HIGH"

    if percentage >= 30:
        return "MEDIUM"

    return "LOW"


def generate_alert(anomaly):
    required_fields = [
        "billing_date",
        "provider",
        "account_id",
        "service_name",
        "billing_currency",
        "actual_cost",
        "expected_cost",
    ]

    for field in required_fields:
        if field not in anomaly or anomaly[field] is None:
            raise ValueError(f"Missing field: {field}")

    actual = Decimal(str(anomaly["actual_cost"]))
    expected = Decimal(str(anomaly["expected_cost"]))

    if not actual.is_finite() or not expected.is_finite():
        raise ValueError("Costs must be finite.")

    if actual < 0 or expected <= 0:
        raise ValueError("Invalid actual or expected cost.")

    difference = actual - expected

    percentage = (
        difference / expected
    ) * Decimal("100")

    severity = classify_severity(percentage)

    def rounded(value):
        return str(value.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        ))

    return {
        "alert_type": "CLOUD_COST_ANOMALY",
        "billing_date": str(anomaly["billing_date"]),
        "provider": anomaly["provider"],
        "account_id": anomaly["account_id"],
        "service_name": anomaly["service_name"],
        "billing_currency": anomaly["billing_currency"],
        "actual_cost": rounded(actual),
        "expected_cost": rounded(expected),
        "cost_difference": rounded(difference),
        "percentage_increase": rounded(percentage),
        "severity": severity,
        "status": "DETECTED",
    }


def format_alert_message(alert):
    currency = alert["billing_currency"]

    return (
        f"[{alert['severity']}] Cloud Cost Anomaly\n"
        f"Date: {alert['billing_date']}\n"
        f"Provider: {alert['provider']}\n"
        f"Account: {alert['account_id']}\n"
        f"Service: {alert['service_name']}\n"
        f"Expected cost: {currency} "
        f"{alert['expected_cost']}\n"
        f"Actual cost: {currency} "
        f"{alert['actual_cost']}\n"
        f"Cost difference: {currency} "
        f"{alert['cost_difference']}\n"
        f"Cost increase: "
        f"{alert['percentage_increase']}%"
    )


def generate_alert_batch(anomalies):
    return [
        generate_alert(anomaly)
        for anomaly in anomalies
    ]


def main():
    print("=" * 60)
    print("FINOPSFLOW - ANOMALY ALERT FORMATTING")
    print("Week 4 - Day 2")
    print("=" * 60)

    sample = {
        "billing_date": date(2026, 12, 4),
        "provider": "AWS",
        "account_id": "TEST-ACCOUNT",
        "service_name": "AmazonEC2",
        "billing_currency": "USD",
        "actual_cost": Decimal("1400"),
        "expected_cost": Decimal("1000"),
    }

    alerts = generate_alert_batch([sample])
    alert = alerts[0]

    print("\nFormatted Alert:")
    print(format_alert_message(alert))

    print("\nJSON Alert Payload:")
    print(json.dumps(alert, indent=4))

    assert alert["severity"] == "HIGH"
    assert alert["cost_difference"] == "400.00"
    assert alert["percentage_increase"] == "40.00"

    assert classify_severity(29) == "LOW"
    assert classify_severity(30) == "MEDIUM"
    assert classify_severity(40) == "HIGH"
    assert classify_severity(100) == "CRITICAL"

    assert generate_alert_batch([]) == []

    print("\nSeverity classification: PASSED")
    print("Alert formatting: PASSED")
    print("JSON serialization: PASSED")
    print("Empty batch handling: PASSED")
    print("\nWeek 4 Day 2 completed!")


if __name__ == "__main__":
    main()
