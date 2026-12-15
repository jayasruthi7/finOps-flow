AZURE_COLUMNS = [
    "SubscriptionId",
    "Date",
    "ResourceId",
    "ResourceGroup",
    "ServiceName",
    "MeterCategory",
    "Quantity",
    "CostInBillingCurrency"
]

if __name__ == "__main__":
    print("Azure Billing Dataset Columns:")

    for column in AZURE_COLUMNS:
        print(column)