# FinOpsFlow – Week 3 Development Report

## 1. Project Overview

- **Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine
- **Domain:** FinOps and Cloud Cost Analytics
- **Phase:** Week 3 – Unit Economics Integration and Dashboard Development
- **Team Size:** 4 members
- **Team Leader:** Diddi Jaya Sruthi
- **Scheduled Development Period:** December 24–30, 2026
- **Final Integration and Validation:** January 1, 2027
- **Status:** Technical development and validation completed

## 2. Week 3 Objectives

- Generate and validate business telemetry data.
- Integrate business telemetry with normalized cloud billing data.
- Implement proportional cloud cost allocation.
- Calculate daily unit economics metrics.
- Develop and validate dbt transformation models.
- Reconcile Python and SQL calculation results.
- Develop financial dashboard visualizations.
- Connect a React dashboard to DuckDB through a FastAPI backend.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and unit economics calculations |
| DuckDB | Analytical database |
| Apache Parquet | Columnar data storage |
| dbt | SQL transformations and automated testing |
| Matplotlib | Financial dashboard visualizations |
| FastAPI | Backend API |
| React | Interactive dashboard |
| Recharts | Interactive financial charts |
| Vite | Frontend development and build |
| Git and GitHub | Version control and team collaboration |

## 4. Individual Contributions

### Member 1 – Diddi Jaya Sruthi (Team Leader)

Branch: `sruthi`

- Initialized the unit economics engine.
- Implemented daily cloud cost extraction.
- Developed proportional cloud cost allocation.
- Integrated business telemetry with cloud billing.
- Implemented unit economics calculations and edge-case handling.
- Completed automated testing, team integration and final pipeline validation.

Key files:

- `src/unit_economics.py`
- `tests/test_unit_economics.py`

### Member 2 – Zaki

Branch: `zaki`

- Generated simulated daily business telemetry.
- Implemented data quality and consistency validation.
- Converted telemetry data into Parquet format.
- Generated business telemetry summary metrics.
- Completed automated telemetry quality tests.

Key files:

- `src/business_telemetry.py`
- `tests/test_business_telemetry.py`

### Member 3 – Gurusai

Branch: `gurusai`

- Developed the daily cloud cost base model.
- Implemented business telemetry staging.
- Developed dbt unit economics transformations.
- Implemented financial reconciliation and metric validation.
- Corrected the premium cost allocation formula.
- Validated consistency between Python and SQL calculations.

Key files:

- `dbt_project/models/daily_unit_cost_base.sql`
- `dbt_project/models/stg_business_telemetry.sql`
- `dbt_project/models/daily_unit_economics.sql`
- `tests/compare_unit_economics.py`

### Member 4 – Tanu Rana

Branch: `TanuRana`

- Implemented financial dashboard database connectivity.
- Developed provider, service and daily cloud cost analytics.
- Created financial dashboard visualizations.
- Developed the FastAPI backend.
- Implemented React dashboard scaffolding and interactive charts.
- Connected the dashboard to the dbt unit economics view.

Key files:

- `src/dashboard_connection.py`
- `src/dashboard_visualizations.py`
- `src/dashboard_api.py`
- `dashboard/src/App.jsx`
- `requirements-dashboard.txt`

## 5. System Architecture

```mermaid
flowchart TD
    A[AWS Billing Data] --> C[FOCUS-Inspired Normalization]
    B[Azure Billing Data] --> C
    C --> D[DuckDB Unified Billing Table]
    E[Business Telemetry CSV] --> F[Telemetry Validation and Parquet]
    D --> G[Python Unit Economics Engine]
    F --> G
    D --> H[dbt Transformation Models]
    F --> H
    G --> I[Unit Economics CSV]
    I --> J[Matplotlib Financial Dashboard]
    G --> K[Python and SQL Reconciliation]
    H --> K
    H --> L[FastAPI Backend]
    L --> M[React and Recharts Dashboard]
```

## 6. Business Telemetry Integration

A deterministic simulated business telemetry dataset was generated for December 1–10, 2026.

| Metric | Validated Result |
|---|---:|
| Telemetry records | 10 |
| Unique dates | 10 |
| Total active user-days | 994,669 |
| Premium user-days | 245,240 |
| Free user-days | 749,429 |
| Total API requests | 34,786,489 |
| Missing records or values detected | 0 |
| Invalid records | 0 |
| Inconsistent user counts | 0 |

The validation process confirmed that premium and free user counts reconcile with daily active user counts.

Generated outputs:

- `data/raw/telemetry/daily_active_users.csv`
- `data/parquet/business_telemetry.parquet`
- `data/processed/business_telemetry_summary.parquet`

## 7. Unit Economics Engine

The Python unit economics engine integrates daily cloud billing costs with business telemetry.

### Implemented Metrics

- Cost per active user
- Cost per premium user
- Cost per free user
- Cost per API request
- Premium allocated cost
- Free allocated cost
- Unallocated cloud cost

### Calculation Methodology

```text
Cost per Active User =
Total Cloud Cost / Daily Active Users

Premium Allocated Cost =
Total Cloud Cost × (Premium Users / Daily Active Users)

Free Allocated Cost =
Total Cloud Cost - Premium Allocated Cost

Cost per Premium User =
Premium Allocated Cost / Premium Users

Cost per Free User =
Free Allocated Cost / Free Users

Cost per API Request =
Total Cloud Cost / API Requests
```

The engine handles zero denominators, invalid inputs, duplicate telemetry dates and mismatched billing dates.

When the active user count is zero, the cloud cost is classified as unallocated.

Financial allocations are rounded to two decimal places, while unit cost metrics are calculated to six decimal places.

## 8. Cloud Billing Integration Results

| Metric | Validated Result |
|---|---:|
| Total billing records | 2,000,000 |
| AWS billing records | 1,000,000 |
| Azure billing records | 1,000,000 |
| AWS cloud cost | $6,055,976.59 |
| Azure cloud cost | $7,573,345.03 |
| Total cloud cost | $13,629,321.62 |
| Total reconciled cloud cost | $13,629,321.62 |
| Financial discrepancy | $0.00 |
| Daily unit economics groups | 10 |

All financial values represent simulated cloud billing data.

### Provider Cost Distribution

| Provider | Cost | Share |
|---|---:|---:|
| AWS | $6,055,976.59 | 44.43% |
| Azure | $7,573,345.03 | 55.57% |
| Total | $13,629,321.62 | 100% |

### Service Category Distribution

| Service Category | Records | Total Cost |
|---|---:|---:|
| Compute | 665,274 | $4,534,168.62 |
| Database | 667,503 | $4,547,770.37 |
| Storage | 667,223 | $4,547,382.63 |
| Total | 2,000,000 | $13,629,321.62 |

## 9. dbt Transformation Models

The dbt pipeline was successfully executed using the integrated cloud billing dataset.

| Model | Status |
|---|---|
| `connection_check` | Passed |
| `daily_cloud_cost` | Passed |
| `monthly_cloud_cost` | Passed |
| `daily_unit_cost_base` | Passed |
| `stg_business_telemetry` | Passed |
| `daily_unit_economics` | Passed |

Execution summary:

- Total models: 6
- Successfully created views: 6
- Failed models: 0
- Model execution time: approximately 6 seconds

The execution time represents dbt view creation rather than analytical query latency.

## 10. Python and SQL Reconciliation

The Python unit economics engine was compared against the dbt SQL implementation.

| Validation | Result |
|---|---|
| Date and currency groups | 10 |
| Field comparisons | 130 |
| Billing record reconciliation | Passed |
| Cloud cost reconciliation | Passed |
| Cost allocation reconciliation | Passed |
| Unit economics metric comparison | Passed |
| Financial discrepancy | $0.00 |

All 130 field comparisons passed within the applicable comparison tolerances.

## 11. Financial Dashboard Development

A financial dashboard was developed using Matplotlib with six visualizations:

1. Daily cloud expenditure
2. Daily active users
3. Daily cost per user
4. Daily user distribution
5. Cloud cost allocation
6. Cost per API request

### Dashboard Preview

![FinOpsFlow Week 3 Financial Dashboard](images/week3_financial_dashboard.png)

### Key Financial Indicators

| KPI | Value |
|---|---:|
| Total simulated cloud cost | $13,629,321.62 |
| Total billing records | 2,000,000 |
| Weighted cost per active user-day | $13.702369 |
| Weighted cost per premium user-day | $13.783547 |

## 12. Interactive React Dashboard

An interactive financial dashboard was developed using React, Recharts and Vite.

The dashboard retrieves data from the FastAPI backend, which queries the optimized DuckDB dbt view.

Data source:

`main.daily_unit_economics`

API endpoint:

`http://127.0.0.1:8000/api/unit-economics`

Frontend URL:

`http://127.0.0.1:5173/`

### Implemented Features

- Total cloud cost KPI
- Total billing records KPI
- Weighted cost per active user KPI
- Interactive daily cloud expenditure chart
- Daily active and premium user unit cost comparison
- Interactive chart tooltips
- Direct integration with the dbt unit economics view

### Frontend and Backend Validation

| Validation | Result |
|---|---|
| FastAPI server startup | Successful |
| API data retrieval | Successful |
| Daily API records | 10 |
| React frontend startup | Successful |
| Vite development startup | 235 ms |
| Production build | Successful |
| npm audit | 0 reported vulnerabilities |
| Python dependency check | Passed |

A non-blocking frontend bundle-size warning was identified during the production build. Bundle optimization is recommended during Week 4.

## 13. Automated Testing Summary

| Test Category | Passed | Failed |
|---|---:|---:|
| Business telemetry Python tests | 12 | 0 |
| Unit economics Python tests | 12 | 0 |
| dbt automated tests | 22 | 0 |
| Total automated tests | 46 | 0 |

Additionally, all 130 Python and SQL field comparisons passed.

Validation covered:

- Data completeness
- Duplicate detection
- User count consistency
- Invalid input handling
- Zero-denominator handling
- Billing date alignment
- Financial reconciliation
- Cost allocation accuracy
- Unit economics metric consistency

## 14. GitHub Collaboration

All four development branches were successfully integrated into the main branch.

| Member | Development Commits | Integration Status |
|---|---:|---|
| Diddi Jaya Sruthi | 4 | Merged |
| Zaki | 4 | Merged |
| Gurusai | 5 | Merged |
| Tanu Rana | 4 | Merged |
| Total | 17 | Completed |

All 16 planned individual development tasks were completed, with one additional corrective development commit.

The final technical integration was verified on January 1, 2027.

Technical integration commit:

`efeb024 – Merge Week 3 - Financial Dashboard and Direct dbt View Integration`

Generated datasets, database files and frontend dependencies are excluded from version control. The dashboard preview is retained separately as documentation.

## 15. Reproduction Instructions

From the project root, ensure that the Week 2 normalized billing datasets and integrated DuckDB database are available.

Install Python dependencies:

```bash
python -m pip install -r requirements.txt -r requirements-dashboard.txt
```

Generate business telemetry:

```bash
python src/business_telemetry.py
```

Execute the unit economics engine:

```bash
python src/unit_economics.py
```

Run Python tests:

```bash
python tests/test_business_telemetry.py
python tests/test_unit_economics.py
```

Build and test dbt models:

```bash
dbt run --project-dir dbt_project --profiles-dir dbt_project --vars "{use_live_focus: true}"

dbt test --project-dir dbt_project --profiles-dir dbt_project --vars "{use_live_focus: true}"
```

Compare Python and SQL results:

```bash
python tests/compare_unit_economics.py
```

Generate the financial dashboard:

```bash
python src/dashboard_connection.py
python src/dashboard_visualizations.py
```

Start the FastAPI backend:

```bash
python -m uvicorn src.dashboard_api:app --host 127.0.0.1 --port 8000
```

In a separate terminal, start the React frontend:

```bash
cd dashboard
npm ci
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Open the frontend URL in a browser.

## 16. Current Limitations

- Cloud billing and business telemetry datasets are simulated.
- The normalization engine implements a FOCUS-inspired schema subset rather than complete FOCUS specification compliance.
- Cost allocation is proportional to user counts rather than measured individual resource consumption.
- Daily active user totals represent user-days, not unique users across the entire period.
- Revenue and profitability calculations are outside the current implementation.
- The dashboard and API currently operate in a local development environment.
- Frontend bundle-size optimization remains pending.
- Anomaly detection, webhook notifications and Sankey visualizations are planned for Week 4.

## 17. Week 4 Development Roadmap

- Implement cloud cost anomaly detection.
- Identify unusual cloud resource expenditure.
- Develop anomaly notification and webhook functionality.
- Implement Sankey diagrams for cloud cost allocation.
- Develop waterfall visualizations for financial analysis.
- Refine the interactive financial dashboard.
- Optimize frontend performance.
- Complete end-to-end testing and final project documentation.

## 18. Conclusion

Week 3 successfully extended FinOpsFlow from a multi-cloud billing analytics pipeline into an integrated cloud cost intelligence and unit economics system.

The platform processed 2 million simulated cloud billing records, integrated 10 days of business telemetry and reconciled $13,629,321.62 in simulated cloud expenditure with zero financial discrepancy.

All six dbt models executed successfully, all 46 automated tests passed and all 130 Python and SQL field comparisons were validated.

The Matplotlib financial dashboard and interactive React dashboard were successfully implemented and verified.

The completed Week 3 implementation establishes the foundation for Week 4 anomaly detection, advanced financial visualization and final project refinement.

**Week 3 Technical Status: Completed**

**Next Phase: Week 4 – Anomaly Detection and Dashboard Refinement**