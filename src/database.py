import duckdb

connection = duckdb.connect("finopsflow.duckdb")

print("DuckDB connected successfully!")

version = connection.execute(
    "SELECT version()"
).fetchone()

print("DuckDB Version:", version[0])

connection.close()