-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Lab 03B — Idempotent ingestion with COPY INTO
-- MAGIC Ejecuta primero `03_prepare_files.py`. Ejecuta este notebook dos veces y compara el conteo.

-- COMMAND ----------
USE CATALOG workspace;
USE SCHEMA dea_roadmap;

CREATE TABLE IF NOT EXISTS bronze_copy_orders (
  order_id BIGINT,
  customer_id STRING,
  amount DOUBLE,
  order_date DATE
) USING DELTA;

-- COMMAND ----------
COPY INTO bronze_copy_orders
FROM '/Volumes/workspace/dea_roadmap/course_files/copy_into'
FILEFORMAT = JSON
FORMAT_OPTIONS ('dateFormat' = 'yyyy-MM-dd')
COPY_OPTIONS ('mergeSchema' = 'false');

-- COMMAND ----------
SELECT COUNT(*) AS rows_loaded, COUNT(DISTINCT order_id) AS distinct_orders
FROM bronze_copy_orders;

-- COMMAND ----------
-- COPY INTO tracks previously loaded files. Running it again does not reload unchanged files.
-- To observe an increment, rerun 03_prepare_files.py, then rerun this notebook.
DESCRIBE HISTORY bronze_copy_orders;
