# FinOpsFlow - Week 1 Documentation

## Objective

Implement cloud billing ingestion, Parquet conversion
and DuckDB OLAP database setup.

## Pipeline Architecture

AWS Mock Billing CSV
        |
        v
AWS Parquet Dataset

Azure Mock Billing CSV
        |
        v
Azure Parquet Dataset

Parquet Datasets
        |
        v
DuckDB Analytical Engine
        |
        v
Cost Aggregation and Performance Testing

## Technologies

- Python
- Apache PyArrow
- Apache Parquet
- DuckDB
- SQL
- Git and GitHub

## Dataset Targets

- AWS billing records: 1,000,000
- Azure billing records: 1,000,000
- Combined target: 2,000,000 records

## Validation Checks

- Required column validation
- CSV record count validation
- Parquet schema validation
- CSV and Parquet consistency
- Missing value detection
- Duplicate identifier detection
- Mock billing cost validation
- Query performance benchmarking

## Execution Instructions

Run the following commands from the project root
after all member branches have been integrated:

    python -m pip install -r requirements.txt
    python src/aws_ingestion.py --large
    python src/azure_ingestion.py --large
    python src/database.py
    python setup_project.py

## Integration Status

Final cross-module verification must be performed
after all individual branches are merged.

## Week 2 Plan

- FOCUS schema standardization
- AWS and Azure billing column mapping
- EffectiveCost normalization
- dbt configuration
- SQL transformation models
- Daily, account and service cost aggregation