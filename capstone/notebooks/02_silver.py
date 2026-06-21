# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 02 — Silver quality and deduplication

# COMMAND ----------
from pyspark.sql import functions as F
from pyspark.sql.window import Window

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "dea_capstone_dev")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
bronze = f"{catalog}.{schema}.bronze_orders"
silver = f"{catalog}.{schema}.silver_orders"
quarantine = f"{catalog}.{schema}.quarantine_orders"

typed = (
    spark.table(bronze)
    .withColumn("customer_id", F.lower(F.trim("customer_id")))
    .withColumn("order_date", F.to_date("order_date"))
    .withColumn("amount", F.col("amount").cast("decimal(12,2)"))
    .withColumn("ingested_at", F.to_timestamp("ingested_at"))
)

is_valid = (
    F.col("order_id").isNotNull()
    & F.col("customer_id").isNotNull()
    & F.col("order_date").isNotNull()
    & (F.col("amount") > 0)
)

typed.where(~is_valid).write.mode("overwrite").saveAsTable(quarantine)

latest = Window.partitionBy("order_id").orderBy(F.col("ingested_at").desc(), F.col("source_file").desc())
result = typed.where(is_valid).withColumn("_rank", F.row_number().over(latest)).where("_rank = 1").drop("_rank")
result.write.mode("overwrite").saveAsTable(silver)

assert spark.table(silver).count() == 4
assert spark.table(quarantine).count() == 1
assert float(spark.table(silver).where("order_id = 2").first().amount) == 55.0
display(spark.table(silver).orderBy("order_id"))
