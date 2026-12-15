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

# Week 1 - Day 3: Parquet export and querying

from pathlib import Path

connection = duckdb.connect("finopsflow.duckdb")

Path("data/parquet").mkdir(
    parents=True,
    exist_ok=True
)

connection.execute("""
    COPY billing_test
    TO 'data/parquet/billing_test.parquet'
    (FORMAT PARQUET)
""")

print("\nBilling test Parquet file created successfully!")

parquet_records = connection.execute("""
    SELECT *
    FROM read_parquet('data/parquet/billing_test.parquet')
""").fetchall()

print("Records from Parquet file:")

for record in parquet_records:
    print(record)

row_count = connection.execute("""
    SELECT COUNT(*)
    FROM read_parquet('data/parquet/billing_test.parquet')
""").fetchone()

print("Total Parquet records:", row_count[0])

parquet_cost = connection.execute("""
    SELECT SUM(cost)
    FROM read_parquet('data/parquet/billing_test.parquet')
""").fetchone()

print("Total cost from Parquet:", parquet_cost[0])

connection.close()

# Week 1 - Day 4: Cloud cost aggregation

connection = duckdb.connect("finopsflow.duckdb")

print("\nProvider-wise cloud cost:")

provider_cost = connection.execute("""
    SELECT provider,
           COUNT(*) AS total_records,
           SUM(cost) AS total_cost
    FROM read_parquet('data/parquet/billing_test.parquet')
    GROUP BY provider
    ORDER BY total_cost DESC
""").fetchall()

for record in provider_cost:
    print(record)

print("\nService-wise cloud cost:")

service_cost = connection.execute("""
    SELECT provider,
           service,
           SUM(cost) AS total_cost
    FROM read_parquet('data/parquet/billing_test.parquet')
    GROUP BY provider, service
    ORDER BY total_cost DESC
""").fetchall()

for record in service_cost:
    print(record)

print("\nAverage cloud service cost:")

average_cost = connection.execute("""
    SELECT ROUND(AVG(cost), 2)
    FROM read_parquet('data/parquet/billing_test.parquet')
""").fetchone()

print("Average cost:", average_cost[0])

print("Cloud cost aggregation completed successfully!")

connection.close()

# Week 1 - Day 5: DuckDB performance benchmarking

import time

connection = duckdb.connect("finopsflow.duckdb")

print("\nStarting DuckDB performance testing...")

connection.execute("""
    CREATE OR REPLACE TABLE billing_benchmark AS
    SELECT
        i AS record_id,
        CASE
            WHEN i % 2 = 0 THEN 'AWS'
            ELSE 'Azure'
        END AS provider,
        CASE
            WHEN i % 3 = 0 THEN 'Compute'
            WHEN i % 3 = 1 THEN 'Storage'
            ELSE 'Database'
        END AS service,
        CAST((i % 1000) / 100.0 AS DECIMAL(12, 2)) AS cost
    FROM range(1000000) AS records(i)
""")

print("Benchmark dataset created successfully!")

record_count = connection.execute("""
    SELECT COUNT(*) FROM billing_benchmark
""").fetchone()[0]

print("Total benchmark records:", record_count)

start_time = time.perf_counter()

results = connection.execute("""
    SELECT
        provider,
        service,
        COUNT(*) AS total_records,
        SUM(cost) AS total_cost
    FROM billing_benchmark
    GROUP BY provider, service
    ORDER BY total_cost DESC
""").fetchall()

end_time = time.perf_counter()

print("\nLarge-scale aggregation results:")

for record in results:
    print(record)

execution_time = end_time - start_time

print("\nQuery execution time:",
      round(execution_time, 4), "seconds")

print("DuckDB performance testing completed!")

connection.close()
