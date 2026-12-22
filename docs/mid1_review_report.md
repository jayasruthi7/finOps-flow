# FinOpsFlow – Mid-Project Review Report

## 1. Project Information

| Parameter | Details |
|---|---|
| Project Name | FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine |
| Project Number | Project 2 |
| Domain | FinOps and Cloud Cost Analytics |
| Organization | Infotact Solutions |
| Team Leader | Diddi Jaya Sruthi |
| Team Size | 4 Members |
| Review Phase | Mid-Project Review |
| Development Coverage | Week 1 and Week 2 |
| Review Date | 22 December 2026 |
| Review Status | Implemented Module Validation Completed |

## 2. Executive Summary

FinOpsFlow is a cloud cost intelligence and unit economics platform designed to address the challenges of analyzing billing data across multiple cloud providers.

During the first two weeks, the team successfully developed the foundational data ingestion, billing normalization, analytical database and data transformation modules.

The system integrates 2 million mock billing records from AWS and Azure into a common FOCUS-inspired schema, representing simulated cloud expenditure of USD 13,629,321.62.

Both AWS EC2 and Azure Virtual Machine normalization audits passed successfully. All three dbt transformation models were created, and all 19 automated dbt quality tests passed.

Financial reconciliation confirmed that both daily and monthly transformation models preserved the complete billing record count and financial totals without any observed discrepancy.

The DuckDB performance benchmark achieved a monthly aggregation query execution time of 0.0676 seconds, meeting the sub-second performance target.

The completed implementation establishes a foundation for unit economics calculations, dashboard development and anomaly detection during the remaining development phases.

## 3. Problem Statement

Enterprises using multiple cloud platforms face significant challenges in understanding and controlling cloud expenditure because each provider maintains different billing formats, naming conventions and reporting structures.

Traditional billing dashboards often focus on infrastructure expenditure without directly connecting cloud costs to business performance metrics.

Organizations require a unified analytical system capable of answering questions such as:

- What is the total cloud expenditure across multiple providers?
- Which cloud services contribute most to infrastructure costs?
- How much does it cost to support an individual customer?
- Which business units generate the highest cloud expenditure?
- Are there unexpected increases in daily infrastructure costs?

FinOpsFlow addresses these challenges through standardized billing data, high-performance analytics and business-oriented cost metrics.

## 4. Project Objectives

- Ingest large-scale billing datasets from multiple cloud providers.
- Normalize provider-specific billing formats using a common FOCUS-based schema.
- Establish a scalable analytical database.
- Implement accurate and consistent cloud cost transformations.
- Integrate cloud expenditure with operational business metrics.
- Calculate unit economics indicators such as cost per active user.
- Develop interactive financial dashboards.
- Identify unexpected cloud expenditure anomalies.

## 5. Team Structure and Responsibilities

| Team Member | Role | Primary Responsibility |
|---|---|---|
| Diddi Jaya Sruthi | Team Leader | Database setup, unified billing integration and performance optimization |
| Zaki | Team Member | AWS billing ingestion and normalization |
| Gurusai | Team Member | Azure billing ingestion and normalization |
| Tanu Rana | Team Member | Data validation, dbt transformation and quality testing |

The team follows an individual branch-based development workflow using Git and GitHub to maintain accountability and preserve development contributions.

## 6. Technology Stack

| Layer | Technology |
|---|---|
| Programming | Python |
| Data Processing | Apache Arrow / PyArrow |
| Data Storage | CSV and Parquet |
| Analytical Database | DuckDB |
| Data Transformation | dbt Core |
| Query Language | SQL |
| Version Control | Git |
| Collaboration | GitHub |
| Development Environment | Visual Studio Code |
| Dashboard Layer | Planned for Week 3 |
| Anomaly Detection | Planned for Week 4 |

## 7. System Architecture

```text
              CLOUD BILLING SOURCES
              ---------------------

          AWS CUR             Azure Billing
              |                     |
              v                     v
         AWS Ingestion       Azure Ingestion
              |                     |
              v                     v
          Raw Parquet           Raw Parquet
              |                     |
              v                     v
        AWS Normalization   Azure Normalization
              |                     |
              +----------+----------+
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
              +----------+----------+
              |                     |
              v                     v
        Daily Cost Model     Monthly Cost Model
              |                     |
              +----------+----------+
                         |
                         v
              Data Quality Validation
                         |
                         v
              Financial Reconciliation
                         |
             ===== MID-PROJECT =====
                         |
                         v
             Business Telemetry Data
                         |
                         v
              Unit Economics Engine
                         |
                         v
               Financial Dashboard
                         |
                         v
                Anomaly Detection
```

The billing ingestion, normalization, database integration, cost transformation and quality validation layers have been implemented and tested.

The remaining business analytics, dashboard and anomaly detection layers are planned for Weeks 3 and 4.

## 8. Week 1 – Billing Ingestion and OLAP Setup

### Objectives

- Generate large-scale mock AWS and Azure billing datasets.
- Implement billing ingestion pipelines.
- Convert raw billing data into Parquet format.
- Configure the DuckDB analytical database.
- Implement initial data validation and performance testing.

### Development Outcomes

| Module | Outcome |
|---|---|
| AWS billing ingestion | Completed |
| Azure billing ingestion | Completed |
| CSV-to-Parquet conversion | Completed |
| DuckDB database setup | Completed |
| Dataset validation | Completed |
| Initial analytical benchmark | Completed |
| GitHub branch integration | Completed |

### Dataset Generation Results

| Cloud Provider | Generated Records |
|---|---:|
| AWS | 1,000,000 |
| Azure | 1,000,000 |
| **Total** | **2,000,000** |

### Initial Performance Benchmark

| Parameter | Result |
|---|---|
| Database Engine | DuckDB |
| Synthetic Dataset Size | 1,000,000 records |
| Aggregation Query Time | 0.0173 seconds |
| Project Setup Validation Checks | 6/6 Passed |

The Week 1 benchmark demonstrated efficient analytical query execution on a synthetic dataset using DuckDB.

## 9. Week 2 – FOCUS Normalization and Data Transformation

### Objectives

- Establish a common cloud billing schema.
- Normalize AWS and Azure billing datasets.
- Validate provider-specific service mappings.
- Integrate normalized datasets into DuckDB.
- Implement daily and monthly cost aggregation.
- Configure dbt transformation and automated testing.
- Develop and execute a large-scale performance benchmark.

### Development Outcomes

| Module | Outcome |
|---|---|
| Common FOCUS-inspired schema | Completed |
| AWS billing normalization | Completed |
| Azure billing normalization | Completed |
| AWS EC2 normalization audit | Passed |
| Azure VM normalization audit | Passed |
| Unified billing integration | Completed |
| Daily cost aggregation | Completed |
| Account-wise cost aggregation | Completed |
| Service category aggregation | Completed |
| dbt transformation models | 3/3 Passed |
| Automated data quality tests | 19/19 Passed |
| Daily and monthly cost reconciliation | Passed |
| DuckDB performance target | Achieved |

## 10. Mid-Project Requirement 1 – Normalization Audit

The project requires demonstrating that equivalent cloud services from AWS and Azure can be represented using a common billing schema.

### Provider-Specific Column Mapping

| Common Billing Field | AWS Source Field | Azure Source Field |
|---|---|---|
| SubAccountId | lineItem/UsageAccountId | SubscriptionId |
| ChargePeriodStart | lineItem/UsageStartDate | Date |
| ServiceName | lineItem/ProductCode | ServiceName |
| ConsumedQuantity | lineItem/UsageAmount | Quantity |
| EffectiveCost | lineItem/UnblendedCost | CostInBillingCurrency |

### Cross-Cloud Service Standardization

| Service Category | AWS Service | Azure Service |
|---|---|---|
| Compute | Amazon EC2 | Virtual Machines |
| Storage | Amazon S3 | Storage |
| Database | Amazon RDS | SQL Database |

### AWS EC2 and Azure Virtual Machine Comparison

| Standardized Field | AWS EC2 | Azure Virtual Machine |
|---|---|---|
| ProviderName | AWS | Azure |
| ServiceName | AmazonEC2 | Virtual Machines |
| ServiceCategory | Compute | Compute |
| BillingCurrency | USD | USD |
| EffectiveCost Data Type | DECIMAL(18,2) | DECIMAL(18,2) |

Both services are represented using the same standardized schema and service category, enabling consistent cross-cloud cost analysis.

### Final Normalization Audit Output

```text
AWS schema validation passed!
AWS EC2 normalization audit passed!
AWS Week 2 tasks completed!

Azure schema validation passed!
Azure VM normalization audit passed!
Azure Week 2 tasks completed!
```

### Audit Summary

| Validation | Result |
|---|---|
| AWS Schema Validation | Passed |
| AWS EC2 Normalization Audit | Passed |
| Azure Schema Validation | Passed |
| Azure VM Normalization Audit | Passed |
| Implemented Cross-Cloud Normalization | Successful |

The normalization audit objective has been achieved for the implemented common billing schema.

The current implementation uses an 11-column FOCUS-inspired schema rather than complete FOCUS 1.0 specification compliance.

## 11. Unified Billing Integration Results

The normalized AWS and Azure datasets were integrated into a common DuckDB billing table named `focus_billing`.

| Provider | Records | Effective Cost (USD) | Cost Share |
|---|---:|---:|---:|
| AWS | 1,000,000 | 6,055,976.59 | 44.43% |
| Azure | 1,000,000 | 7,573,345.03 | 55.57% |
| **Total** | **2,000,000** | **13,629,321.62** | **100%** |

The billing data covers the period from 1 December to 10 December 2026.

All financial values represent simulated cloud expenditure generated for development and testing purposes.

## 12. Service Category Analysis

| Service Category | Records | Effective Cost (USD) |
|---|---:|---:|
| Compute | 665,274 | 4,534,168.62 |
| Database | 667,503 | 4,547,770.37 |
| Storage | 667,223 | 4,547,382.63 |
| **Total** | **2,000,000** | **13,629,321.62** |

The standardized service categories allow infrastructure costs from different cloud providers to be analyzed consistently.

## 13. dbt Transformation and Validation

The dbt project was configured to connect directly to the DuckDB analytical database.

### Environment Configuration

| Parameter | Value |
|---|---|
| dbt Core Version | 1.12.8 |
| DuckDB Adapter Version | 1.12.0 |
| Python Version | 3.13.17 |
| Database | finopsflow.duckdb |
| Database Schema | main |

### Model Execution Results

| Model | Execution Time | Status |
|---|---:|---|
| connection_check | 0.08 seconds | Passed |
| daily_cloud_cost | 0.08 seconds | Passed |
| monthly_cloud_cost | 0.02 seconds | Passed |

### Model Execution Summary

```text
PASS=3 WARN=0 ERROR=0 SKIP=0 TOTAL=3
```

Total view creation time: **0.27 seconds**.

The reported execution time represents SQL view creation rather than full analytical query execution.

### Automated Quality Test Results

```text
Done. PASS=19 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=19
```

| Parameter | Result |
|---|---:|
| Total Tests | 19 |
| Passed Tests | 19 |
| Failed Tests | 0 |
| Skipped Tests | 0 |
| Test Warnings | 0 |
| Test Pass Rate | 100% |

All implemented automated dbt quality tests passed successfully using the unified billing dataset.

## 14. Financial Cost Reconciliation

The daily and monthly dbt transformation models were validated against the original unified billing dataset.

| Dataset | Records | Effective Cost (USD) |
|---|---:|---:|
| Unified Billing Table | 2,000,000 | 13,629,321.62 |
| Daily dbt Model | 2,000,000 | 13,629,321.62 |
| Monthly dbt Model | 2,000,000 | 13,629,321.62 |

### Provider-Wise Monthly Reconciliation

| Provider | Unified Billing Cost (USD) | Monthly Model Cost (USD) | Difference |
|---|---:|---:|---:|
| AWS | 6,055,976.59 | 6,055,976.59 | 0.00 |
| Azure | 7,573,345.03 | 7,573,345.03 | 0.00 |
| **Total** | **13,629,321.62** | **13,629,321.62** | **0.00** |

### Verified Terminal Output

```text
Daily: [(2000000, Decimal('13629321.62'))]
Monthly: [(2000000, Decimal('13629321.62'))]
```

The reconciliation confirms that all 2 million billing records and their associated costs were preserved across the implemented transformation models.

**Observed financial discrepancy: USD 0.00.**

## 15. Mid-Project Requirement 2 – Performance Evaluation

The original project requirements specify evaluating monthly EffectiveCost aggregation over 10 million records, targeting query execution below one second using ClickHouse.

The current implementation uses DuckDB as its analytical database.

### Benchmark Results

| Parameter | Week 1 Benchmark | Week 2 Benchmark |
|---|---|---|
| Database Engine | DuckDB | DuckDB |
| Designed Synthetic Dataset Size | 1,000,000 | 10,000,000 |
| Measured Query Time | 0.0173 seconds | 0.0676 seconds |
| Week 2 Performance Target | Not applicable | Less than 1 second |
| Performance Target Status | Not applicable | Achieved |

### Week 2 Benchmark Output

```text
Monthly groups: 12
Aggregation query time: 0.0676 seconds
Performance target achieved!
FOCUS performance benchmark completed!
```

### Performance Evaluation Summary

| Metric | Result |
|---|---|
| Target Query Time | 1.0000 seconds |
| Actual Query Time | 0.0676 seconds |
| Actual Query Latency | 67.6 milliseconds |
| Time Below Target | 93.24% |
| Monthly Aggregation Groups | 12 |
| DuckDB Performance Target | Achieved |

The measured DuckDB query execution time is substantially below the one-second performance threshold.

The Week 2 benchmark was designed for 10 million synthetic records. The supplied final benchmark output confirms query execution time and monthly groups but does not independently display the generated record count.

The original ClickHouse-specific benchmark requirement has not been demonstrated because the current implementation uses DuckDB.

The Week 1 and Week 2 benchmarks use different synthetic workloads and are not treated as a controlled speed-improvement comparison.

## 16. GitHub Collaboration and Development Management

The team follows a structured GitHub collaboration workflow.

### Branch Management

| Branch | Purpose |
|---|---|
| main | Integrated production development |
| sruthi | Unified integration and database development |
| zaki | AWS billing development |
| gurusai | Azure billing development |
| TanuRana | Data validation and transformation development |

### Week 2 Contribution Summary

| Team Member | Development Commits | Merge Status |
|---|---:|---|
| Sruthi | 5 | Merged |
| Zaki | 5 | Merged |
| Gurusai | 5 | Merged |
| Tanu Rana | 5 | Merged |
| **Total** | **20** | **Completed** |

All four Week 2 development branches were successfully merged into the main branch, preserving individual development contributions.

**Week 2 Development Integration Commit:** `8f2cd83`

**Commit Message:** Merge Week 2 - dbt Data Transformation and Quality Validation

Development and documentation updates are maintained through separate Git commits and pull requests.

## 17. Final Mid-Project Validation Status

| Validation | Final Status |
|---|---|
| AWS billing ingestion | Passed |
| Azure billing ingestion | Passed |
| Parquet dataset generation | Passed |
| DuckDB database configuration | Passed |
| AWS schema validation | Passed |
| Azure schema validation | Passed |
| AWS EC2 normalization audit | Passed |
| Azure VM normalization audit | Passed |
| Unified billing integration | Passed |
| Daily cost aggregation | Passed |
| Account-wise cost aggregation | Passed |
| Service category aggregation | Passed |
| dbt database connection | Passed |
| dbt transformation models | 3/3 Passed |
| Automated dbt quality tests | 19/19 Passed |
| Daily financial reconciliation | Passed |
| Monthly financial reconciliation | Passed |
| DuckDB performance target | Achieved |

All reported execution tests for the implemented mid-project modules completed successfully.

## 18. Key Mid-Project Achievements

| Achievement | Verified Result |
|---|---|
| Cloud Providers Integrated | 2 |
| Unified Billing Records | 2,000,000 |
| Standardized Schema Columns | 11 |
| Simulated Cloud Expenditure | USD 13,629,321.62 |
| Billing Period | 10 Days |
| Normalization Audits | AWS EC2 and Azure VM Passed |
| dbt Transformation Models | 3/3 Passed |
| Automated Quality Tests | 19/19 Passed |
| Automated Test Pass Rate | 100% |
| Observed Financial Discrepancy | USD 0.00 |
| DuckDB Benchmark Query Time | 0.0676 Seconds |
| Week 2 Development Commits | 20 |
| Team Members | 4 |

## 19. Project Milestone Status

| Milestone | Status |
|---|---|
| Week 1 – Billing Ingestion and OLAP Setup | Completed |
| Week 2 – FOCUS Normalization and Transformation | Completed |
| Implemented Mid-Project Module Testing | Completed |
| Mid-Project Documentation | Prepared |
| Week 3 – Unit Economics and Dashboard | Planned |
| Week 4 – Anomaly Detection and Refinement | Planned |
| Final Project Demonstration | Planned |

## 20. Challenges and Solutions

### Challenge 1 – Different Cloud Billing Formats

AWS and Azure use different column names and service classifications.

**Solution:** A common billing schema and provider-specific normalization pipelines were implemented.

### Challenge 2 – Large-Scale Data Processing

Processing large billing datasets using conventional row-based approaches can be inefficient.

**Solution:** Parquet storage and DuckDB columnar analytics were adopted.

### Challenge 3 – Financial Accuracy

Floating-point calculations can introduce precision differences in financial data.

**Solution:** EffectiveCost is represented using DECIMAL(18,2), and cost reconciliation checks were implemented.

The final daily and monthly reconciliation confirmed zero observed cost discrepancy.

### Challenge 4 – Team Collaboration

Multiple developers working on separate modules require controlled integration.

**Solution:** Individual Git branches and GitHub merge workflows were used to preserve development contributions.

### Challenge 5 – Dependency and Configuration Compatibility

The dbt environment reported deprecated generic test argument syntax and a global Python dependency conflict involving protobuf.

**Solution:** All three dbt models and all 19 automated quality tests executed successfully using the installed versions.

Dependency isolation and YAML syntax improvements remain recommended future maintenance activities.

## 21. Remaining Development Plan

### Week 3 – Unit Economics and Dashboard Development

- Generate daily active user and business telemetry datasets.
- Integrate operational metrics with normalized cloud billing data.
- Implement cost-per-user and cost-per-unit calculations.
- Develop dbt unit economics transformation models.
- Configure dashboard connectivity.
- Develop financial and operational visualizations.

### Week 4 – Anomaly Detection and Final Refinement

- Implement cloud expenditure anomaly detection.
- Identify unexpected daily or resource-level cost increases.
- Develop alerting functionality.
- Create cloud cost allocation visualizations.
- Implement Sankey and waterfall charts.
- Optimize analytical queries and dashboard performance.
- Complete final testing and documentation.
- Prepare the final project demonstration.

## 22. Current Limitations

- Billing datasets are simulated rather than collected from live enterprise cloud environments.
- The current billing schema is a FOCUS-inspired subset and does not establish full FOCUS 1.0 compliance.
- Missing provider-specific fields require documented assumptions or null values.
- The current analytical database is DuckDB rather than ClickHouse.
- The complete benchmark output is required to independently confirm the synthetic record count.
- Unit economics, dashboard development and anomaly detection are planned for subsequent development phases.

## 23. Mid-Project Conclusion

The first two weeks of FinOpsFlow development have successfully established the foundational cloud billing ingestion, normalization, analytical storage and transformation pipeline.

The system integrates 2 million simulated AWS and Azure billing records and analyzes USD 13,629,321.62 in mock cloud expenditure.

Both AWS EC2 and Azure Virtual Machine normalization audits passed successfully.

All three dbt transformation models were created successfully, and all 19 automated dbt data quality tests passed with zero execution errors.

The daily and monthly transformation models preserved the complete billing record count and financial totals without any observed discrepancy.

The DuckDB performance benchmark achieved a query execution time of 0.0676 seconds, meeting the sub-second performance target.

The implemented mid-project modules have completed their reported validation tests. The project is ready to progress toward unit economics calculations, dashboard development and anomaly detection.

---

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Organization:** Infotact Solutions

**Prepared by:** Diddi Jaya Sruthi – Team Leader

**Review Phase:** Mid-Project Review

**Report Date:** 22 December 2026

**Status:** Implemented Mid-Project Modules Successfully Tested
