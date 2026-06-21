# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 01 — First Delta table
# MAGIC Objetivo: usar SQL y PySpark sobre la misma tabla Delta y comprobar historial.

# COMMAND ----------
from pyspark.sql import functions as F

catalog = "workspace"
schema = "dea_roadmap"
table = f"{catalog}.{schema}.first_orders"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")

orders = [
    (1, "c01", "2026-06-01", 125.50),
    (2, "c02", "2026-06-01", 80.00),
    (3, "c01", "2026-06-02", 44.25),
]

df = spark.createDataFrame(orders, "order_id INT, customer_id STRING, order_date STRING, amount DOUBLE")
clean = df.withColumn("order_date", F.to_date("order_date"))
clean.write.mode("overwrite").saveAsTable(table)

# COMMAND ----------
display(spark.table(table).orderBy("order_id"))

# COMMAND ----------
spark.sql(f"UPDATE {table} SET amount = amount + 10 WHERE order_id = 2")
spark.sql(f"INSERT INTO {table} VALUES (4, 'c03', DATE'2026-06-03', 210.0)")

assert spark.table(table).count() == 4
assert spark.table(table).where("order_id = 2").first().amount == 90.0

# COMMAND ----------
display(spark.sql(f"DESCRIBE HISTORY {table}"))

# COMMAND ----------
# MAGIC %md
# MAGIC **Explain:** Why can SQL and PySpark operate on the same table? Which Delta guarantees matter here?
