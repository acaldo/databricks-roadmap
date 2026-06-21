# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 06 — Gold modeling and joins

# COMMAND ----------
from pyspark.sql import functions as F

catalog = "workspace"
schema = "dea_roadmap"
silver = f"{catalog}.{schema}.silver_orders_lab"
customers_table = f"{catalog}.{schema}.dim_customers_lab"
daily_table = f"{catalog}.{schema}.gold_daily_sales_lab"
customer_table = f"{catalog}.{schema}.gold_customer_sales_lab"

customers = spark.createDataFrame(
    [("c01", "North", "standard"), ("c02", "South", "standard"), ("c03", "North", "premium")],
    "customer_id STRING, region STRING, segment STRING",
)
customers.write.mode("overwrite").saveAsTable(customers_table)

orders = spark.table(silver)
dimension = spark.table(customers_table)

# A tiny dimension is a good broadcast candidate.
enriched = orders.join(F.broadcast(dimension), "customer_id", "left")

daily = enriched.groupBy("order_date", "region").agg(
    F.sum("amount").alias("revenue"),
    F.countDistinct("order_id").alias("orders"),
    F.approx_count_distinct("customer_id").alias("approx_customers"),
)
daily.write.mode("overwrite").saveAsTable(daily_table)

by_customer = enriched.groupBy("customer_id", "segment").agg(
    F.sum("amount").alias("lifetime_value"), F.count("order_id").alias("order_count")
)
by_customer.write.mode("overwrite").saveAsTable(customer_table)

assert daily.agg(F.sum("revenue")).first()[0] == orders.agg(F.sum("amount")).first()[0]
display(daily.orderBy("order_date", "region"))

# COMMAND ----------
enriched.explain("formatted")

# COMMAND ----------
# MAGIC %md
# MAGIC Identify the BroadcastHashJoin in the physical plan. Remove `broadcast` and compare.
