-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Lab 10 — Unity Catalog governance
-- MAGIC Ejecuta los bloques básicos. Los comandos que requieren grupos/ownership están comentados.

-- COMMAND ----------
USE CATALOG workspace;
CREATE SCHEMA IF NOT EXISTS dea_roadmap;
USE SCHEMA dea_roadmap;

CREATE OR REPLACE TABLE governed_customers (
  customer_id STRING,
  region STRING,
  email STRING
) USING DELTA;

INSERT INTO governed_customers VALUES
  ('c01', 'north', 'ana@example.com'),
  ('c02', 'south', 'bob@example.com');

SHOW GRANTS ON TABLE governed_customers;

-- COMMAND ----------
-- Privilege chain required to query:
-- GRANT USE CATALOG ON CATALOG workspace TO `analysts`;
-- GRANT USE SCHEMA ON SCHEMA workspace.dea_roadmap TO `analysts`;
-- GRANT SELECT ON TABLE workspace.dea_roadmap.governed_customers TO `analysts`;

-- COMMAND ----------
CREATE OR REPLACE FUNCTION mask_email(email STRING)
RETURN CASE
  WHEN is_account_group_member('data_stewards') THEN email
  ELSE regexp_replace(email, '^[^@]+', '***')
END;

-- Requires ownership/MANAGE and an existing account group:
-- ALTER TABLE governed_customers ALTER COLUMN email SET MASK mask_email;

-- COMMAND ----------
CREATE OR REPLACE FUNCTION filter_region(region STRING)
RETURN region = 'north' OR is_account_group_member('data_stewards');

-- ALTER TABLE governed_customers SET ROW FILTER filter_region ON (region);

-- COMMAND ----------
-- ABAC comparison:
-- Per-table masks are suitable for specific table logic.
-- ABAC policies attach centrally and match governed tags across many assets.
-- In Free Edition, treat unavailable account-level administration as a scenario exercise.

-- COMMAND ----------
DESCRIBE EXTENDED governed_customers;
-- Because no LOCATION was specified, this is managed. DROP removes metadata and managed data.
