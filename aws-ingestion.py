AWS_COLUMNS = [
    "identity/LineItemId",
    "lineItem/UsageAccountId",
    "lineItem/UsageStartDate",
    "lineItem/ProductCode",
    "lineItem/UsageType",
    "lineItem/UsageAmount",
    "lineItem/UnblendedCost"
]

if __name__ == "__main__":
    print("AWS Billing Dataset Columns:")

    for column in AWS_COLUMNS:
        print(column)
