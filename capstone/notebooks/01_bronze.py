# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 01 — Bronze ingestion

# COMMAND ----------
dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "dea_capstone_dev")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
table = f"{catalog}.{schema}.bronze_orders"
source = f"/Volumes/{catalog}/{schema}/retail_source/orders"

spark.sql(f"""
CREATE TABLE IF NOT EXISTS {table} (
  order_id BIGINT,
  customer_id STRING,
  order_date STRING,
  amount DOUBLE,
  status STRING,
  ingested_at STRING,
  source_file STRING
) USING DELTA
""")

spark.sql(f"""
COPY INTO {table}
FROM '{source}'
FILEFORMAT = JSON
COPY_OPTIONS ('mergeSchema' = 'false')
""")

count = spark.table(table).count()
assert count == 6, f"Expected 6 Bronze rows, got {count}. Use a fresh schema if old lab data exists."
display(spark.table(table).orderBy("order_id", "ingested_at"))
