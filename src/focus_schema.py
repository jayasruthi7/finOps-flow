
# FinOpsFlow - Week 2 Day 1
# Common FOCUS schema definition

import duckdb

FOCUS_SCHEMA = {
    "ProviderName": "VARCHAR",
    "BillingAccountId": "VARCHAR",
    "SubAccountId": "VARCHAR",
    "ChargePeriodStart": "TIMESTAMP",
    "ChargePeriodEnd": "TIMESTAMP",
    "ServiceName": "VARCHAR",
    "ServiceCategory": "VARCHAR",
    "ResourceId": "VARCHAR",
    "ConsumedQuantity": "DOUBLE",
    "BillingCurrency": "VARCHAR",
    "EffectiveCost": "DECIMAL(18, 2)"
}


def create_focus_table():
    connection = duckdb.connect("finopsflow.duckdb")

    columns = ", ".join(
        f'"{name}" {datatype}'
        for name, datatype in FOCUS_SCHEMA.items()
    )

    connection.execute(f"""
        CREATE TABLE IF NOT EXISTS focus_billing (
            {columns}
        )
    """)

    print("FOCUS billing table created successfully!")
    print("\nCommon FOCUS schema:")

    schema = connection.execute(
        "DESCRIBE focus_billing"
    ).fetchall()

    for column in schema:
        print(column[0], "-", column[1])

    print("\nTotal schema columns:", len(FOCUS_SCHEMA))
    print("FOCUS schema initialization completed!")

    connection.close()


if __name__ == "__main__":
    create_focus_table()
