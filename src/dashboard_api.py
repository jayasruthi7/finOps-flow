from pathlib import Path

import duckdb

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


DATABASE_PATH = (
    Path(__file__).resolve().parents[1]
    / "finopsflow.duckdb"
)

app = FastAPI(title="FinOpsFlow Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["GET"],
    allow_headers=["*"]
)


@app.get("/api/unit-economics")
def get_unit_economics():

    if not DATABASE_PATH.exists():

        raise HTTPException(
            status_code=503,
            detail="Database not found."
        )

    con = None

    try:

        con = duckdb.connect(
            str(DATABASE_PATH),
            read_only=True
        )

        cursor = con.execute("""
            SELECT
                billing_date,
                billing_currency,
                total_billing_records,
                total_cloud_cost,
                daily_active_users,
                cost_per_active_user,
                cost_per_premium_user
            FROM main.daily_unit_economics
            ORDER BY billing_date
        """)

        columns = [
            col[0]
            for col in cursor.description
        ]

        return {
            "source": "main.daily_unit_economics",
            "data": [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]
        }

    except duckdb.Error as error:

        raise HTTPException(
            status_code=503,
            detail="Unable to query dbt view."
        ) from error

    finally:

        if con is not None:
            con.close()