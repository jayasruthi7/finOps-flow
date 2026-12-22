-- FinOpsFlow - Week 2 Day 1
-- Verify dbt and DuckDB connectivity

SELECT
    'FinOpsFlow' AS project_name,
    'DuckDB' AS database_engine,
    'Week 2 Day 1' AS development_stage,
    'Connection Successful' AS connection_status,
    CURRENT_TIMESTAMP AS verified_at