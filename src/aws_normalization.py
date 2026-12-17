from pathlib import Path
import pyarrow.parquet as pq

AWS_FOCUS_MAPPING = {
    "lineItem/UsageAccountId": "SubAccountId",
    "lineItem/UsageStartDate": "ChargePeriodStart",
    "lineItem/ProductCode": "ServiceName",
    "lineItem/UsageAmount": "ConsumedQuantity",
    "lineItem/UnblendedCost": "EffectiveCost"
}

AWS_PROVIDER = "AWS"

AWS_PARQUET_PATH = Path(
    "data/parquet/aws_cur.parquet"
)


def validate_aws_mapping():
    print("AWS to FOCUS Column Mapping")
    print("=" * 40)

    for source, target in AWS_FOCUS_MAPPING.items():
        print(f"{source} -> {target}")

    if not AWS_PARQUET_PATH.exists():
        raise FileNotFoundError(
            "AWS Parquet dataset not found."
        )

    parquet_file = pq.ParquetFile(AWS_PARQUET_PATH)
    source_columns = parquet_file.schema_arrow.names

    missing_columns = [
        column for column in AWS_FOCUS_MAPPING
        if column not in source_columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing AWS columns: {missing_columns}"
        )

    print("\nProvider:", AWS_PROVIDER)
    print("Total mapped columns:", len(AWS_FOCUS_MAPPING))
    print("AWS source records:", parquet_file.metadata.num_rows)
    print("AWS mapping validation passed!")


if __name__ == "__main__":
    validate_aws_mapping()
