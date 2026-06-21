# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 05 — Bronze to Silver

# COMMAND ----------
from pyspark.sql import functions as F
from pyspark.sql.window import Window

catalog = "workspace"
schema = "dea_roadmap"
bronze = f"{catalog}.{schema}.bronze_orders_lab"
silver = f"{catalog}.{schema}.silver_orders_lab"
quarantine = f"{catalog}.{schema}.quarantine_orders_lab"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")

rows = [
    (1, " C01 ", "2026-06-01", "25.50", "2026-06-01 09:00:00", ["web", "new"]),
    (1, "C01", "2026-06-01", "27.00", "2026-06-01 10:00:00", ["web"]),
    (2, "c02", "bad-date", "10.00", "2026-06-01 10:05:00", ["store"]),
    (3, None, "2026-06-02", "-4.00", "2026-06-02 08:00:00", []),
    (4, "c03", "2026-06-02", "80.00", "2026-06-02 08:30:00", ["store", "vip"]),
]
raw = spark.createDataFrame(
    rows,
    "order_id INT, customer_id STRING, order_date STRING, amount STRING, ingested_at STRING, tags ARRAY<STRING>",
)
raw.write.mode("overwrite").saveAsTable(bronze)

# COMMAND ----------
typed = (
    spark.table(bronze)
    .withColumn("customer_id", F.lower(F.trim("customer_id")))
    .withColumn("order_date", F.try_to_timestamp("order_date", F.lit("yyyy-MM-dd")).cast("date"))
    .withColumn("amount", F.col("amount").cast("decimal(12,2)"))
    .withColumn("ingested_at", F.to_timestamp("ingested_at"))
)

valid_rule = (
    F.col("customer_id").isNotNull()
    & F.col("order_date").isNotNull()
    & (F.col("amount") > 0)
)

typed.where(~valid_rule).write.mode("overwrite").saveAsTable(quarantine)

latest = Window.partitionBy("order_id").orderBy(F.col("ingested_at").desc())
clean = typed.where(valid_rule).withColumn("rn", F.row_number().over(latest)).where("rn = 1").drop("rn")
clean.write.mode("overwrite").saveAsTable(silver)

assert spark.table(silver).select("order_id").distinct().count() == spark.table(silver).count()
assert spark.table(quarantine).count() == 2
display(spark.table(silver).orderBy("order_id"))

# COMMAND ----------
# One order can produce multiple tag rows: explode is a wide-row shaping operation.
display(spark.table(silver).select("order_id", F.explode_outer("tags").alias("tag")))
