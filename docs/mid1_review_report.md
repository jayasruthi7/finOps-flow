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

## 2. Executive Summary

FinOpsFlow is a cloud cost intelligence and unit economics platform designed to address the challenges of analyzing billing data across multiple cloud providers.

During the first two weeks, the team developed the foundational data ingestion, billing normalization, analytical database and data transformation modules.

The system successfully integrates 2 million mock billing records from AWS and Azure into a common FOCUS-inspired schema and enables consistent cloud expenditure analysis.

The integrated dataset represents simulated cloud expenditure of USD 13,629,321.62. Monthly cost reconciliation has confirmed that the transformed dataset preserves the original billing totals without any observed discrepancy.

The current implementation provides a foundation for unit economics calculations, dashboard development and anomaly detection in subsequent development phases.

## 3. Problem Statement

Enterprises using multiple cloud platforms face significant challenges in understanding and controlling cloud expenditure because each provider maintains different billing formats, naming conventions and reporting structures.

Traditional billing dashboards often focus on infrastructure expenditure without directly connecting cloud costs to business performance metrics.

Organizations require a unified analytical system capable of answering questions such as:

- What is the total cloud expenditure across different providers?
- Which services contribute most to infrastructure costs?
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

```text id="x1m8vd"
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

The billing ingestion, normalization, database integration and cost transformation layers have been implemented. The remaining business analytics and dashboard layers are planned for Weeks 3 and 4.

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
| AWS billing ingestion | Implemented |
| Azure billing ingestion | Implemented |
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
| Validation Checks | 6/6 Passed |

The Week 1 benchmark demonstrated efficient analytical query execution on a synthetic dataset using DuckDB.

## 9. Week 2 – FOCUS Normalization and Data Transformation

### Objectives

- Establish a common cloud billing schema.
- Normalize AWS and Azure billing datasets.
- Validate provider-specific service mappings.
- Integrate normalized datasets into DuckDB.
- Implement daily and monthly cost aggregation.
- Configure dbt transformation and automated testing.
- Develop a 10-million-record performance benchmark.

### Development Outcomes

| Module | Outcome |
|---|---|
| Common FOCUS-inspired schema | Implemented |
| AWS billing normalization | Implemented |
| Azure billing normalization | Implemented |
| Unified billing integration | Completed |
| Daily cost aggregation | Completed |
| Account-wise cost aggregation | Completed |
| Service category aggregation | Completed |
| dbt transformation models | 3/3 Successfully Created |
| Automated data quality tests | 19 Implemented |
| Large-scale benchmark | Implemented; measured result pending verification |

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

The normalization audit scripts have been implemented. Individual final audit execution results remain pending verification.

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

### Configuration

- dbt Core Version: 1.12.8
- DuckDB Adapter Version: 1.12.0
- Python Version: 3.13.17
- Database: finopsflow.duckdb
- Database Schema: main

### Model Execution Results

| Model | Execution Time | Status |
|---|---:|---|
| connection_check | 0.08 seconds | Passed |
| daily_cloud_cost | 0.08 seconds | Passed |
| monthly_cloud_cost | 0.02 seconds | Passed |

### Execution Summary

| Parameter | Result |
|---|---|
| Total Models | 3 |
| Successful Models | 3 |
| Execution Errors | 0 |
| Skipped Models | 0 |
| Total View Creation Time | 0.27 seconds |
| Automated Data Quality Tests | 19 Implemented |

The reported execution time represents SQL view creation rather than the complete analytical query execution time.

Final automated test execution results remain pending verification.

## 14. Financial Cost Reconciliation

The monthly dbt transformation model was validated against the original unified billing dataset.

| Provider | Unified Billing Cost (USD) | Monthly Model Cost (USD) | Difference |
|---|---:|---:|---:|
| AWS | 6,055,976.59 | 6,055,976.59 | 0.00 |
| Azure | 7,573,345.03 | 7,573,345.03 | 0.00 |
| **Total** | **13,629,321.62** | **13,629,321.62** | **0.00** |

The reconciliation confirms that all 2 million billing records and their associated costs were preserved in the monthly transformation model.

## 15. Mid-Project Requirement 2 – Performance Evaluation

The original project requirements specify evaluating monthly EffectiveCost aggregation over 10 million records, targeting query execution below one second using ClickHouse.

The current implementation uses DuckDB as its analytical database.

### Benchmark Comparison

| Parameter | Week 1 Benchmark | Week 2 Benchmark |
|---|---|---|
| Database Engine | DuckDB | DuckDB |
| Synthetic Records | 1,000,000 | 10,000,000 |
| Benchmark Implementation | Completed | Completed |
| Measured Query Time | 0.0173 seconds | Pending verification |
| Week 2 Target | Not applicable | Less than 1 second |

The Week 2 benchmark has been implemented to evaluate analytical performance at a larger scale.

The original ClickHouse-specific performance requirement has not yet been demonstrated. The DuckDB benchmark result will be recorded after execution verification.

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

All four Week 2 development branches have been successfully merged into the main branch, preserving individual development commits.

**Latest Verified Integration Commit:** `8f2cd83`

**Commit Message:** Merge Week 2 - dbt Data Transformation and Quality Validation

## 17. Project Milestone Status

| Milestone | Status |
|---|---|
| AWS billing ingestion | Completed |
| Azure billing ingestion | Completed |
| Parquet dataset generation | Completed |
| DuckDB database configuration | Completed |
| FOCUS-inspired schema development | Completed |
| AWS and Azure normalization | Implemented |
| Unified billing integration | Completed |
| Daily and monthly cost models | Completed |
| Monthly financial reconciliation | Verified |
| Automated data quality tests | Implemented; verification pending |
| Large-scale performance benchmark | Implemented; verification pending |
| Unit economics engine | Planned |
| Business telemetry integration | Planned |
| Financial dashboard | Planned |
| Anomaly detection | Planned |
| Final project demonstration | Planned |

## 18. Challenges and Solutions

### Challenge 1 – Different Cloud Billing Formats

AWS and Azure use different column names and service classifications.

**Solution:** A common billing schema and provider-specific normalization pipelines were implemented.

### Challenge 2 – Large-Scale Data Processing

Processing large billing datasets using conventional row-based approaches can be inefficient.

**Solution:** Parquet storage and DuckDB columnar analytics were adopted.

### Challenge 3 – Financial Accuracy

Floating-point calculations can introduce precision differences in financial data.

**Solution:** EffectiveCost is represented using DECIMAL(18,2), and cost reconciliation checks were implemented.

### Challenge 4 – Team Collaboration

Multiple developers working on separate modules require controlled integration.

**Solution:** Individual Git branches and GitHub merge workflows were used to preserve development contributions.

### Challenge 5 – Dependency and Configuration Compatibility

The dbt environment reported deprecated generic test argument syntax and a global Python dependency conflict involving protobuf.

**Solution:** The dbt models were successfully executed using the installed versions. Dependency isolation and YAML syntax improvements remain recommended future maintenance activities.

## 19. Remaining Development Plan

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

## 20. Current Limitations

- Billing datasets are simulated rather than collected from live enterprise cloud environments.
- The current billing schema is a FOCUS-inspired subset and does not establish full FOCUS 1.0 compliance.
- Missing provider-specific fields require documented assumptions or null values.
- The current analytical database is DuckDB rather than ClickHouse.
- Individual normalization audit results require final verification.
- The 19 automated dbt test execution results require confirmation.
- The 10-million-record benchmark execution time requires confirmation.
- Unit economics, dashboard development and anomaly detection are not yet implemented.

## 21. Mid-Project Conclusion

The first two weeks of FinOpsFlow development have established the foundational cloud billing ingestion, normalization, analytical storage and transformation pipeline.

The system has successfully integrated 2 million simulated AWS and Azure billing records and processed USD 13,629,321.62 in mock cloud expenditure.

The successful creation of three dbt transformation models and verified monthly cost reconciliation demonstrate that the core analytical pipeline is operational.

The next development phase will focus on connecting cloud expenditure with business performance metrics to calculate meaningful unit economics indicators.

The project is ready to progress toward Week 3 development while the remaining mid-project audit, quality testing and performance benchmark results are verified.

---

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

**Organization:** Infotact Solutions

**Prepared by:** Diddi Jaya Sruthi – Team Leader

**Review Phase:** Mid-Project Review

**Report Date:** 22 December 2026