# FinOpsFlow - Week 2 Day 1
# Azure to FOCUS column mapping

from pathlib import Path
import pyarrow.parquet as pq

AZURE_FOCUS_MAPPING = {
    "SubscriptionId": "SubAccountId",
    "Date": "ChargePeriodStart",
    "ResourceId": "ResourceId",
    "ServiceName": "ServiceName",
    "Quantity": "ConsumedQuantity",
    "CostInBillingCurrency": "EffectiveCost"
}

AZURE_PROVIDER = "Azure"

AZURE_PARQUET_PATH = Path(
    "data/parquet/azure_billing.parquet"
)


def validate_azure_mapping():
    print("Azure to FOCUS Column Mapping")
    print("=" * 40)

    for source, target in AZURE_FOCUS_MAPPING.items():
        print(f"{source} -> {target}")

    if not AZURE_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "Azure Parquet dataset not found."
        )

    parquet_file = pq.ParquetFile(AZURE_PARQUET_PATH)
    source_columns = parquet_file.schema_arrow.names

    missing_columns = [
        column for column in AZURE_FOCUS_MAPPING
        if column not in source_columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing Azure columns: {missing_columns}"
        )

    print("\nProvider:", AZURE_PROVIDER)
    print("Total mapped columns:", len(AZURE_FOCUS_MAPPING))
    print("Azure source records:", parquet_file.metadata.num_rows)
    print("Azure mapping validation passed!")


if __name__ == "__main__":
    validate_azure_mapping()