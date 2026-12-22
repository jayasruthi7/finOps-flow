# FinOpsFlow – Week 2 Development Report

## 1. Project Overview

- **Project Name:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine
- **Domain:** FinOps and Cloud Cost Analytics
- **Organization:** Infotact Solutions
- **Development Phase:** Week 2
- **Development Period:** 17 December – 24 December 2026
- **Team Size:** 4 Members

## 2. Week 2 Objectives

The primary objective of Week 2 was to standardize AWS and Azure billing datasets using a common FOCUS-based schema and implement an efficient data transformation pipeline using DuckDB and dbt.

The major objectives included:

- Implementing AWS and Azure billing normalization.
- Establishing a unified billing schema.
- Validating data consistency and cost accuracy.
- Integrating normalized billing datasets into DuckDB.
- Implementing daily and monthly cost aggregation models.
- Developing automated data quality and reconciliation tests.
- Implementing a large-scale performance benchmark.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and normalization |
| DuckDB | Analytical database and SQL execution |
| Apache Arrow / PyArrow | Parquet data handling |
| Parquet | Columnar data storage |
| dbt Core | Data transformation and testing |
| SQL | Cost aggregation and reconciliation |
| Git | Version control |
| GitHub | Team collaboration and branch integration |
| VS Code | Development environment |

## 4. Team Contributions

### Member 1 – Sruthi

**Module: Unified FOCUS Integration and Performance Optimization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined the common FOCUS billing schema and initialized the DuckDB table |
| Day 2 | Implemented dataset schema and cost validation |
| Day 3 | Integrated normalized AWS and Azure billing datasets |
| Day 4 | Implemented daily, account-wise and service-wise cost aggregation |
| Day 5 | Implemented a 10-million-record performance benchmark |

### Member 2 – Zaki

**Module: AWS FOCUS Normalization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined AWS-to-FOCUS billing column mappings |
| Day 2 | Implemented AWS billing normalization |
| Day 3 | Implemented cost reconciliation and normalization audits |
| Day 4 | Implemented service category, account identifier and currency validation |
| Day 5 | Implemented the final AWS EC2 normalization audit |

### Member 3 – Gurusai

**Module: Azure FOCUS Normalization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined Azure-to-FOCUS billing column mappings |
| Day 2 | Implemented Azure billing normalization |
| Day 3 | Implemented cost reconciliation and normalization audits |
| Day 4 | Implemented service category, account identifier and currency validation |
| Day 5 | Implemented the final Azure Virtual Machine normalization audit |

### Member 4 – Tanu Rana

**Module: dbt Data Transformation and Quality Validation**

| Day | Development Activity |
|---|---|
| Day 1 | Initialized the dbt project and configured the DuckDB connection |
| Day 2 | Implemented daily account-wise and service-wise cost aggregation |
| Day 3 | Implemented monthly cloud cost aggregation |
| Day 4 | Implemented automated cloud cost reconciliation tests |
| Day 5 | Implemented schema validation and final model quality tests |

## 5. System Workflow

```text
AWS Billing Data       Azure Billing Data
        |                       |
        v                       v
AWS Normalization      Azure Normalization
        |                       |
        v                       v
aws_focus.parquet      azure_focus.parquet
        |                       |
        +-----------+-----------+
                    |
                    v
          Unified FOCUS Schema
                    |
                    v
             DuckDB Database
                    |
                    v
          dbt Transformation
                    |
          +---------+---------+
          |                   |
          v                   v
    Daily Cost Model    Monthly Cost Model
          |                   |
          +---------+---------+
                    |
                    v
        Data Quality and Validation
```

## 6. Unified FOCUS Billing Schema

The project implements a common 11-column, FOCUS-inspired billing schema to standardize mock cloud billing datasets.

| Column | Data Type |
|---|---|
| ProviderName | VARCHAR |
| BillingAccountId | VARCHAR |
| SubAccountId | VARCHAR |
| ChargePeriodStart | TIMESTAMP |
| ChargePeriodEnd | TIMESTAMP |
| ServiceName | VARCHAR |
| ServiceCategory | VARCHAR |
| ResourceId | VARCHAR |
| ConsumedQuantity | DOUBLE |
| BillingCurrency | VARCHAR |
| EffectiveCost | DECIMAL(18,2) |

The schema enables consistent cost analysis across multiple cloud providers.

## 7. Billing Data Integration Results

The normalized AWS and Azure datasets were successfully integrated into the DuckDB database.

| Cloud Provider | Total Records | Total Effective Cost (USD) |
|---|---:|---:|
| AWS | 1,000,000 | 6,055,976.59 |
| Azure | 1,000,000 | 7,573,345.03 |
| **Total** | **2,000,000** | **13,629,321.62** |

All financial values represent simulated cloud billing expenditure generated for project development and testing.

## 8. Daily Cloud Cost Analysis

| Billing Date | Total Cost (USD) |
|---|---:|
| 2026-12-01 | 1,362,516.10 |
| 2026-12-02 | 1,363,580.56 |
| 2026-12-03 | 1,361,832.75 |
| 2026-12-04 | 1,363,112.88 |
| 2026-12-05 | 1,363,668.96 |
| 2026-12-06 | 1,363,123.61 |
| 2026-12-07 | 1,361,867.58 |
| 2026-12-08 | 1,366,592.00 |
| 2026-12-09 | 1,363,283.01 |
| 2026-12-10 | 1,359,744.17 |
| **Total** | **13,629,321.62** |

## 9. Account-Wise Cost Analysis

| Provider | Account Identifier | Total Cost (USD) |
|---|---|---:|
| AWS | 123456789012 | 6,055,976.59 |
| Azure | SUB-001 | 7,573,345.03 |

## 10. Service Category-Wise Cost Analysis

| Service Category | Total Records | Total Cost (USD) |
|---|---:|---:|
| Compute | 665,274 | 4,534,168.62 |
| Database | 667,503 | 4,547,770.37 |
| Storage | 667,223 | 4,547,382.63 |
| **Total** | **2,000,000** | **13,629,321.62** |

## 11. dbt Data Transformation

The dbt project was successfully configured and connected to the DuckDB database.

### Environment Configuration

- dbt Core: 1.12.8
- dbt DuckDB Adapter: 1.12.0
- Python: 3.13.17
- Database: finopsflow.duckdb
- Schema: main

### Model Execution Results

| Model | Execution Time | Status |
|---|---:|---|
| connection_check | 0.08 seconds | Passed |
| daily_cloud_cost | 0.08 seconds | Passed |
| monthly_cloud_cost | 0.02 seconds | Passed |

### Execution Summary

- Total models: 3
- Successful models: 3
- Execution errors: 0
- Skipped models: 0
- Total model creation time: 0.27 seconds

The reported execution time represents SQL view creation and does not represent the full analytical query execution time.

## 12. Monthly Cost Reconciliation

The monthly dbt model was validated against the unified billing dataset.

| Provider | Unified Cost (USD) | Monthly Model Cost (USD) | Difference |
|---|---:|---:|---:|
| AWS | 6,055,976.59 | 6,055,976.59 | 0.00 |
| Azure | 7,573,345.03 | 7,573,345.03 | 0.00 |
| **Total** | **13,629,321.62** | **13,629,321.62** | **0.00** |

The monthly model successfully preserved all 2 million billing records without any observed cost discrepancy.

## 13. Performance Benchmark

A synthetic performance benchmark was implemented to evaluate the scalability of the analytical engine.

| Parameter | Description |
|---|---|
| Database Engine | DuckDB |
| Benchmark Dataset | 10,000,000 synthetic records |
| Operation | Monthly cost aggregation |
| Target Query Time | Less than 1 second |
| Implementation Status | Completed |
| Measured Execution Time | Pending verification |

The benchmark dataset is separate from the 2-million-record integrated billing dataset.

## 14. Testing and Validation Status

| Test | Status |
|---|---|
| AWS normalized Parquet generation | Passed |
| Azure normalized Parquet generation | Passed |
| Unified billing integration | Passed |
| Daily cost aggregation | Passed |
| Account-wise cost aggregation | Passed |
| Service category aggregation | Passed |
| DuckDB database connection | Passed |
| dbt configuration validation | Passed |
| dbt model execution | 3/3 Passed |
| Monthly cost reconciliation | Passed |
| Automated dbt quality tests | 19 tests implemented; execution results pending verification |
| Individual AWS normalization audit | Results pending verification |
| Individual Azure normalization audit | Results pending verification |
| 10-million-record benchmark | Results pending verification |

## 15. GitHub Collaboration

All four team members completed their assigned Week 2 development activities using individual Git branches.

| Team Member | Branch | Development Commits | Merge Status |
|---|---|---:|---|
| Sruthi | sruthi | 5 | Merged |
| Zaki | zaki | 5 | Merged |
| Gurusai | gurusai | 5 | Merged |
| Tanu Rana | TanuRana | 5 | Merged |
| **Total** | **4 member branches** | **20** | **Completed** |

All individual development commits were preserved during integration into the main branch.

**Verified Week 2 Integration Commit:** `8f2cd83`

**Commit Message:** Merge Week 2 - dbt Data Transformation and Quality Validation

## 16. Key Achievements

- Established a unified 11-column FOCUS-inspired billing schema.
- Integrated 2 million mock cloud billing records.
- Standardized billing data from AWS and Azure.
- Processed simulated cloud expenditure of USD 13,629,321.62.
- Implemented daily, account-wise and service-wise cost analytics.
- Successfully created all three dbt transformation models.
- Achieved zero observed cost discrepancy in monthly billing reconciliation.
- Implemented 19 automated dbt data quality tests.
- Developed a 10-million-record synthetic performance benchmark.
- Successfully integrated 20 development commits from four team members.

## 17. Current Limitations and Improvements

- The billing datasets are simulated and do not represent actual enterprise cloud expenditure.
- The current schema implements a FOCUS-inspired subset rather than complete FOCUS 1.0 compliance.
- Certain unavailable source fields are represented using null values or documented mock-data assumptions.
- The current analytical implementation uses DuckDB instead of ClickHouse.
- Deprecated dbt generic test argument syntax requires a future configuration update.
- Final audit, automated test and benchmark execution results require verification.

## 18. Week 3 Development Plan

The next development phase will focus on unit economics and dashboard development.

Planned activities include:

- Generating daily active user and operational telemetry datasets.
- Integrating business usage data with standardized cloud billing data.
- Implementing cost-per-user and cost-per-unit calculations.
- Developing unit economics transformation models using dbt.
- Establishing dashboard connectivity with the analytical database.
- Developing interactive cloud cost and business performance visualizations.

## 19. Conclusion

Week 2 established the core data standardization, integration and transformation foundation of FinOpsFlow.

The system successfully integrates and analyzes 2 million mock billing records from AWS and Azure, with verified monthly cost reconciliation and successful dbt model creation.

The completed implementation provides a foundation for Week 3 unit economics calculations and dashboard development. Final quality test and performance benchmark results will be incorporated after verification.

---

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Prepared by:** Diddi Jaya Sruthi – Team Leader

**Development Phase:** Week 2

**Report Date:** 22 December 2026