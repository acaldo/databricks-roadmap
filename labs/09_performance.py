# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 09 — Performance diagnosis

# COMMAND ----------
from pyspark.sql import functions as F

# Generate enough data to inspect plans without exhausting Free Edition quotas.
facts = (
    spark.range(0, 200_000)
    .withColumn("customer_id", F.when(F.col("id") < 150_000, F.lit(1)).otherwise((F.col("id") % 1000).cast("long")))
    .withColumn("amount", (F.col("id") % 100).cast("double"))
)
dimensions = spark.range(0, 1000).withColumnRenamed("id", "customer_id").withColumn("segment", F.concat(F.lit("s"), F.col("customer_id") % 5))

# COMMAND ----------
normal_join = facts.join(dimensions, "customer_id").groupBy("segment").agg(F.sum("amount").alias("revenue"))
normal_join.explain("formatted")

# COMMAND ----------
broadcast_join = facts.join(F.broadcast(dimensions), "customer_id").groupBy("segment").agg(F.sum("amount").alias("revenue"))
broadcast_join.explain("formatted")
display(broadcast_join)

# COMMAND ----------
# Inspect the Spark UI for:
# - uneven task durations caused by customer_id=1 skew;
# - Exchange nodes / shuffle read and write;
# - spill to memory/disk (it may remain zero at this small scale).

print("shuffle partitions:", spark.conf.get("spark.sql.shuffle.partitions"))
print("auto broadcast threshold:", spark.conf.get("spark.sql.autoBroadcastJoinThreshold"))

# COMMAND ----------
# MAGIC %md
# MAGIC **Diagnosis template:** symptom → Spark UI evidence → likely cause → smallest safe change → re-measure.
# MAGIC Liquid Clustering changes file layout; it does not repair every poorly written join.
