from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation
import hashlib
import json


def validate_anomaly(anomaly):
    required = (
        "billing_date",
        "provider",
        "account_id",
        "service_name",
        "billing_currency",
        "daily_cloud_cost",
        "expected_cost",
        "severity",
    )

    for field in required:
        if field not in anomaly or anomaly[field] is None:
            raise ValueError(f"Missing field: {field}")

    date.fromisoformat(str(anomaly["billing_date"]))

    for field in (
        "provider",
        "account_id",
        "service_name",
        "billing_currency",
    ):
        if not str(anomaly[field]).strip():
            raise ValueError(f"Empty field: {field}")

    for field in ("daily_cloud_cost", "expected_cost"):
        try:
            value = Decimal(str(anomaly[field]))
        except InvalidOperation:
            raise ValueError(f"Invalid cost: {field}")

        if not value.is_finite() or value < 0:
            raise ValueError(f"Invalid cost: {field}")

    if anomaly["severity"] not in (
        "LOW", "MEDIUM", "HIGH", "CRITICAL"
    ):
        raise ValueError("Invalid severity.")

    return True


def create_alert(anomaly):
    validate_anomaly(anomaly)

    actual = Decimal(str(anomaly["daily_cloud_cost"]))
    expected = Decimal(str(anomaly["expected_cost"]))

    difference = actual - expected

    percentage = (
        round(difference / expected * 100, 2)
        if expected > 0 else None
    )

    identity = json.dumps(
        [
            str(anomaly["billing_date"]),
            anomaly["provider"],
            anomaly["account_id"],
            anomaly["service_name"],
            anomaly["billing_currency"],
        ]
    )

    alert_id = hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()[:20]

    return {
        "alert_id": alert_id,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "billing_date": str(anomaly["billing_date"]),
        "provider": anomaly["provider"],
        "account_id": anomaly["account_id"],
        "service_name": anomaly["service_name"],
        "currency": anomaly["billing_currency"],
        "actual_cost": str(actual),
        "expected_cost": str(expected),
        "cost_difference": str(difference),
        "percentage_change": (
            str(percentage)
            if percentage is not None else None
        ),
        "severity": anomaly["severity"],
        "status": "PENDING",
        "message": (
            f"Cloud cost anomaly detected for "
            f"{anomaly['provider']} - "
            f"{anomaly['service_name']}"
        ),
    }


def main():
    print("=" * 60)
    print("FINOPSFLOW - ANOMALY ALERT FRAMEWORK")
    print("Week 4 - Day 1")
    print("=" * 60)

    sample = {
        "billing_date": "2026-12-10",
        "provider": "AWS",
        "account_id": "123456789012",
        "service_name": "AmazonEC2",
        "billing_currency": "USD",
        "daily_cloud_cost": "1400.00",
        "expected_cost": "1000.00",
        "severity": "HIGH",
    }

    alert = create_alert(sample)

    assert alert["cost_difference"] == "400.00"
    assert alert["percentage_change"] == "40.00"
    assert alert["status"] == "PENDING"

    print("\nSimulated alert:")
    print(json.dumps(alert, indent=4))

    invalid = dict(sample)
    invalid["daily_cloud_cost"] = "-100"

    try:
        create_alert(invalid)
    except ValueError:
        print("\nInvalid cost rejection: PASSED")
    else:
        raise AssertionError("Invalid cost accepted.")

    zero_baseline = dict(sample)
    zero_baseline["expected_cost"] = "0"

    assert create_alert(
        zero_baseline
    )["percentage_change"] is None

    print("Zero baseline handling: PASSED")
    print("Alert creation validation: PASSED")
    print("Week 4 Day 1 completed!")


if __name__ == "__main__":
    main()
