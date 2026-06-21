# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 04 — Acceptance checks

# COMMAND ----------
from decimal import Decimal
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "dea_capstone_dev")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")

bronze = spark.table(f"{catalog}.{schema}.bronze_orders")
silver = spark.table(f"{catalog}.{schema}.silver_orders")
daily = spark.table(f"{catalog}.{schema}.gold_daily_sales")

checks = {
    "bronze_count_is_6": bronze.count() == 6,
    "silver_count_is_4": silver.count() == 4,
    "silver_keys_are_unique": silver.count() == silver.select("order_id").distinct().count(),
    "silver_amounts_are_positive": silver.where("amount <= 0 OR amount IS NULL").count() == 0,
    "gold_dimensions_are_present": daily.where("region IS NULL").count() == 0,
    "gold_reconciles_to_silver": daily.agg(F.sum("revenue")).first()[0] == silver.agg(F.sum("amount")).first()[0],
}

failed = [name for name, passed in checks.items() if not passed]
display(spark.createDataFrame([(name, passed) for name, passed in checks.items()], "check STRING, passed BOOLEAN"))
assert not failed, f"Quality checks failed: {failed}"

revenue = silver.agg(F.sum("amount")).first()[0]
assert revenue == Decimal("250.50"), f"Unexpected revenue: {revenue}"

dbutils.jobs.taskValues.set(key="quality_status", value="passed")
print("All capstone checks passed")
