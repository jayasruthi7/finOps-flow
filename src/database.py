import duckdb

connection = duckdb.connect("finopsflow.duckdb")

print("DuckDB connected successfully!")

version = connection.execute(
    "SELECT version()"
).fetchone()

print("DuckDB Version:", version[0])

connection.close()

# Week 1 - Day 2: Database tables and SQL queries

connection = duckdb.connect("finopsflow.duckdb")

connection.execute("""
    CREATE TABLE IF NOT EXISTS billing_test (
        provider VARCHAR,
        service VARCHAR,
        cost DECIMAL(12, 2)
    )
""")

print("Billing test table created successfully!")

connection.execute("DELETE FROM billing_test")

connection.execute("""
    INSERT INTO billing_test VALUES
        ('AWS', 'EC2', 120.50),
        ('AWS', 'S3', 45.25),
        ('Azure', 'Virtual Machines', 150.00),
        ('Azure', 'Storage', 35.75)
""")

records = connection.execute("""
    SELECT * FROM billing_test
""").fetchall()

print("Billing records:")

for record in records:
    print(record)

total_cost = connection.execute("""
    SELECT SUM(cost) FROM billing_test
""").fetchone()

print("Total cloud cost:", total_cost[0])

connection.close()