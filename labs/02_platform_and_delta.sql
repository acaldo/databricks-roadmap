-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Lab 02 — Platform and Delta Lake
-- MAGIC Predice el resultado de cada bloque antes de ejecutarlo.

-- COMMAND ----------
CREATE SCHEMA IF NOT EXISTS workspace.dea_roadmap;
USE CATALOG workspace;
USE SCHEMA dea_roadmap;

CREATE OR REPLACE TABLE platform_events (
  event_id BIGINT,
  event_type STRING,
  event_time TIMESTAMP
) USING DELTA;

INSERT INTO platform_events VALUES
  (1, 'created', TIMESTAMP'2026-06-01 10:00:00'),
  (2, 'updated', TIMESTAMP'2026-06-01 10:05:00');

-- COMMAND ----------
DESCRIBE DETAIL platform_events;

-- COMMAND ----------
DESCRIBE HISTORY platform_events;

-- COMMAND ----------
UPDATE platform_events SET event_type = 'corrected' WHERE event_id = 2;
SELECT * FROM platform_events VERSION AS OF 1 ORDER BY event_id;

-- COMMAND ----------
-- Managed table: no LOCATION clause, so Unity Catalog manages metadata and data lifecycle.
SHOW CREATE TABLE platform_events;

-- COMMAND ----------
-- Reflection:
-- 1. Which operation produced each history version?
-- 2. What would DROP TABLE mean for a managed table?
-- 3. Why is a SQL warehouse appropriate for interactive BI queries?
