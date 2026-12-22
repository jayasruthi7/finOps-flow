# FinOpsFlow – Week 2 Development Report

## 1. Project Overview

| Parameter | Details |
|---|---|
| Project Name | FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine |
| Project Number | Project 2 |
| Domain | FinOps and Cloud Cost Analytics |
| Organization | Infotact Solutions |
| Development Phase | Week 2 |
| Development Period | 17 December – 24 December 2026 |
| Team Leader | Diddi Jaya Sruthi |
| Team Size | 4 Members |
| Report Date | 22 December 2026 |
| Development Status | Completed |
| Implemented Module Testing | Passed |

## 2. Week 2 Objectives

The primary objective of Week 2 was to standardize AWS and Azure billing datasets using a common FOCUS-inspired schema and implement an efficient analytical transformation pipeline using DuckDB and dbt.

The major objectives included:

- Implement AWS and Azure billing normalization.
- Establish a unified cloud billing schema.
- Validate schema consistency and financial accuracy.
- Integrate normalized datasets into DuckDB.
- Implement daily, account-wise and service-wise cost aggregation.
- Develop daily and monthly dbt transformation models.
- Implement automated data quality and reconciliation tests.
- Evaluate analytical performance using a large-scale synthetic benchmark.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and normalization |
| DuckDB | High-performance analytical database |
| Apache Arrow / PyArrow | Parquet data handling |
| Parquet | Columnar data storage |
| dbt Core | Data transformation and automated testing |
| SQL | Cost aggregation and reconciliation |
| Git | Version control |
| GitHub | Team collaboration and branch integration |
| VS Code | Development environment |

## 4. Team Contributions

### Member 1 – Diddi Jaya Sruthi

**Module: Unified FOCUS Integration and Performance Optimization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined the common FOCUS billing schema and initialized the DuckDB table |
| Day 2 | Implemented dataset schema and cost validation |
| Day 3 | Implemented unified AWS and Azure billing integration |
| Day 4 | Implemented daily, account-wise and service-wise cost aggregation |
| Day 5 | Implemented a 10-million-record synthetic performance benchmark |

### Member 2 – Zaki

**Module: AWS FOCUS Normalization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined AWS-to-FOCUS billing column mappings |
| Day 2 | Implemented AWS billing normalization |
| Day 3 | Implemented AWS cost reconciliation and normalization audits |
| Day 4 | Validated service categories, account identifiers and billing currency |
| Day 5 | Completed the final AWS EC2 normalization audit |

### Member 3 – Gurusai

**Module: Azure FOCUS Normalization**

| Day | Development Activity |
|---|---|
| Day 1 | Defined Azure-to-FOCUS billing column mappings |
| Day 2 | Implemented Azure billing normalization |
| Day 3 | Implemented Azure cost reconciliation and normalization audits |
| Day 4 | Validated service categories, account identifiers and billing currency |
| Day 5 | Completed the final Azure Virtual Machine normalization audit |

### Member 4 – Tanu Rana

**Module: dbt Data Transformation and Quality Validation**

| Day | Development Activity |
|---|---|
| Day 1 | Initialized the dbt project and configured the DuckDB connection |
| Day 2 | Implemented daily account-wise and service-wise cost aggregation |
| Day 3 | Implemented monthly cloud cost aggregation |
| Day 4 | Implemented automated cloud cost reconciliation tests |
| Day 5 | Completed schema validation and final model quality tests |

## 5. System Workflow

```text
AWS Billing Data          Azure Billing Data
        |                         |
        v                         v
AWS Normalization        Azure Normalization
        |                         |
        v                         v
aws_focus.parquet        azure_focus.parquet
        |                         |
        +------------+------------+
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
         Data Quality Validation
                     |
                     v
          Financial Reconciliation
```

## 6. Unified FOCUS Billing Schema

The project implements a common 11-column FOCUS-inspired billing schema to standardize mock cloud billing datasets.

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

This schema enables consistent cross-cloud billing analysis and precise financial aggregation.

## 7. AWS and Azure Normalization Results

Provider-specific billing fields were mapped into a common standardized structure.

| Standardized Field | AWS Source Field | Azure Source Field |
|---|---|---|
| SubAccountId | lineItem/UsageAccountId | SubscriptionId |
| ChargePeriodStart | lineItem/UsageStartDate | Date |
| ServiceName | lineItem/ProductCode | ServiceName |
| ConsumedQuantity | lineItem/UsageAmount | Quantity |
| EffectiveCost | lineItem/UnblendedCost | CostInBillingCurrency |

### Service Category Mapping

| Service Category | AWS Service | Azure Service |
|---|---|---|
| Compute | Amazon EC2 | Virtual Machines |
| Storage | Amazon S3 | Storage |
| Database | Amazon RDS | SQL Database |

### Normalization Audit Results

| Validation | Status |
|---|---|
| AWS schema validation | Passed |
| AWS EC2 normalization audit | Passed |
| Azure schema validation | Passed |
| Azure Virtual Machine normalization audit | Passed |
| AWS Week 2 module execution | Completed |
| Azure Week 2 module execution | Completed |

Both provider normalization modules completed successfully.

## 8. Unified Billing Integration Results

The normalized AWS and Azure billing datasets were integrated into the `focus_billing` table within DuckDB.

| Cloud Provider | Total Records | Total Effective Cost (USD) |
|---|---:|---:|
| AWS | 1,000,000 | 6,055,976.59 |
| Azure | 1,000,000 | 7,573,345.03 |
| **Total** | **2,000,000** | **13,629,321.62** |

All financial values represent simulated cloud expenditure generated for development and testing purposes.

## 9. Daily Cloud Cost Analysis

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

## 10. Account-Wise Cloud Cost Analysis

| Provider | Account Identifier | Total Cost (USD) |
|---|---|---:|
| AWS | 123456789012 | 6,055,976.59 |
| Azure | SUB-001 | 7,573,345.03 |
| **Total** | | **13,629,321.62** |

## 11. Service Category-Wise Cloud Cost Analysis

| Service Category | Total Records | Total Cost (USD) |
|---|---:|---:|
| Compute | 665,274 | 4,534,168.62 |
| Database | 667,503 | 4,547,770.37 |
| Storage | 667,223 | 4,547,382.63 |
| **Total** | **2,000,000** | **13,629,321.62** |

## 12. dbt Data Transformation

The dbt project was successfully configured and connected to the DuckDB database.

### Environment Configuration

| Parameter | Value |
|---|---|
| dbt Core | 1.12.8 |
| dbt DuckDB Adapter | 1.12.0 |
| Python | 3.13.17 |
| Database | finopsflow.duckdb |
| Schema | main |

### Model Execution Results

| Model | Execution Time | Status |
|---|---:|---|
| connection_check | 0.08 seconds | Passed |
| daily_cloud_cost | 0.08 seconds | Passed |
| monthly_cloud_cost | 0.02 seconds | Passed |

### Execution Summary

```text
PASS=3
WARN=0
ERROR=0
SKIP=0
TOTAL=3
```

Total model creation time: **0.27 seconds**.

The reported execution time represents SQL view creation rather than full analytical query execution.

## 13. Automated dbt Quality Testing

All 19 automated dbt data quality tests were executed successfully using the unified billing dataset.

### Test Execution Summary

```text
Done. PASS=19 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=19
```

| Metric | Result |
|---|---:|
| Total Tests | 19 |
| Passed Tests | 19 |
| Failed Tests | 0 |
| Skipped Tests | 0 |
| Test Warnings | 0 |
| Test Pass Rate | 100% |

The successful execution confirms that the implemented data quality and reconciliation tests passed.

A separate dbt deprecation notice concerning generic test argument syntax was observed during model parsing. It did not prevent successful execution.

## 14. Final Financial Reconciliation

The unified billing dataset was compared against both daily and monthly dbt transformation models.

| Dataset | Total Records | Total Effective Cost (USD) |
|---|---:|---:|
| Unified Billing Table | 2,000,000 | 13,629,321.62 |
| Daily dbt Model | 2,000,000 | 13,629,321.62 |
| Monthly dbt Model | 2,000,000 | 13,629,321.62 |

### Provider-Wise Monthly Reconciliation

| Provider | Unified Cost (USD) | Monthly Cost (USD) | Difference |
|---|---:|---:|---:|
| AWS | 6,055,976.59 | 6,055,976.59 | 0.00 |
| Azure | 7,573,345.03 | 7,573,345.03 | 0.00 |
| **Total** | **13,629,321.62** | **13,629,321.62** | **0.00** |

### Verified Terminal Output

```text
Daily: [(2000000, Decimal('13629321.62'))]
Monthly: [(2000000, Decimal('13629321.62'))]
```

The transformation pipeline preserved all 2 million billing records and the complete billing cost without any observed discrepancy.

## 15. Performance Benchmark

A synthetic performance benchmark was implemented to evaluate the scalability of the DuckDB analytical engine.

| Parameter | Result |
|---|---|
| Database Engine | DuckDB |
| Designed Benchmark Dataset | 10,000,000 synthetic records |
| Benchmark Operation | Monthly cost aggregation |
| Monthly Groups | 12 |
| Target Query Time | Less than 1 second |
| Actual Query Time | 0.0676 seconds |
| Query Latency | 67.6 milliseconds |
| Time Below Target | 93.24% |
| Performance Target | Achieved |

### Verified Benchmark Output

```text
Monthly groups: 12
Aggregation query time: 0.0676 seconds
Performance target achieved!
FOCUS performance benchmark completed!
```

The measured query execution time successfully meets the sub-second performance target using DuckDB.

The benchmark is designed for 10 million synthetic records. The supplied final benchmark output confirms the execution time and monthly groups but does not independently display the generated record count.

The synthetic benchmark dataset is separate from the 2-million-record integrated billing dataset.

## 16. Final Testing and Validation Status

| Test | Final Status |
|---|---|
| AWS normalized Parquet generation | Passed |
| Azure normalized Parquet generation | Passed |
| AWS schema validation | Passed |
| Azure schema validation | Passed |
| AWS EC2 normalization audit | Passed |
| Azure VM normalization audit | Passed |
| Unified billing integration | Passed |
| Daily cost aggregation | Passed |
| Account-wise cost aggregation | Passed |
| Service category aggregation | Passed |
| DuckDB database connection | Passed |
| dbt configuration validation | Passed |
| dbt model execution | 3/3 Passed |
| Automated dbt quality tests | 19/19 Passed |
| Daily cost reconciliation | Passed |
| Monthly cost reconciliation | Passed |
| DuckDB performance target | Achieved |

All reported execution checks for the implemented Week 2 modules completed successfully.

## 17. GitHub Collaboration

All four team members completed their assigned Week 2 development activities using individual Git branches.

| Team Member | Branch | Development Commits | Merge Status |
|---|---|---:|---|
| Sruthi | sruthi | 5 | Merged |
| Zaki | zaki | 5 | Merged |
| Gurusai | gurusai | 5 | Merged |
| Tanu Rana | TanuRana | 5 | Merged |
| **Total** | **4 Member Branches** | **20** | **Completed** |

All individual development commits were preserved during integration into the main branch.

**Week 2 Development Integration Commit:** `8f2cd83`

**Commit Message:** Merge Week 2 - dbt Data Transformation and Quality Validation

Additional documentation commits are maintained separately from the original development contributions.

## 18. Key Achievements

- Implemented an 11-column FOCUS-inspired billing schema.
- Integrated 2 million mock AWS and Azure billing records.
- Analyzed USD 13,629,321.62 in simulated cloud expenditure.
- Successfully completed AWS EC2 and Azure VM normalization audits.
- Implemented daily, account-wise and service-wise cost analytics.
- Successfully created all three dbt transformation models.
- Passed all 19 automated dbt quality tests.
- Achieved a 100% dbt data test pass rate.
- Verified zero observed cost discrepancy across daily and monthly transformations.
- Achieved a DuckDB benchmark query execution time of 0.0676 seconds.
- Successfully integrated 20 development commits from four team members.

## 19. Current Limitations and Future Improvements

- The billing datasets are simulated and do not represent actual enterprise cloud expenditure.
- The current schema implements a FOCUS-inspired subset rather than complete FOCUS 1.0 compliance.
- Certain unavailable source fields are represented using null values or documented mock-data assumptions.
- The analytical implementation uses DuckDB rather than ClickHouse.
- The benchmark record count requires independent confirmation from the complete benchmark output.
- Deprecated dbt generic test argument syntax can be updated in future maintenance.
- The global Python dependency conflict involving protobuf remains a recommended environment maintenance item.

## 20. Week 3 Development Plan

The next development phase will focus on unit economics and dashboard development.

Planned activities include:

- Generate daily active user and operational telemetry datasets.
- Integrate business usage data with standardized cloud billing data.
- Implement cost-per-user and cost-per-unit calculations.
- Develop unit economics transformation models using dbt.
- Establish dashboard connectivity with the analytical database.
- Develop interactive cloud cost and business performance visualizations.

## 21. Conclusion

Week 2 successfully established the core data standardization, integration and transformation foundation of FinOpsFlow.

The system integrates and analyzes 2 million mock billing records from AWS and Azure, representing USD 13,629,321.62 in simulated cloud expenditure.

Both provider normalization audits passed, all three dbt models were created successfully, and all 19 automated dbt quality tests passed.

The daily and monthly transformation models preserved the complete billing record count and financial totals with zero observed cost discrepancy.

The DuckDB performance benchmark achieved a query execution time of 0.0676 seconds, successfully meeting the sub-second performance target.

The implemented Week 2 modules have completed their reported execution tests and provide a foundation for Week 3 unit economics and dashboard development.

---

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Organization:** Infotact Solutions

**Prepared by:** Diddi Jaya Sruthi – Team Leader

**Development Phase:** Week 2

**Report Date:** 22 December 2026

**Status:** Development Completed – Reported Validation Tests Passed
