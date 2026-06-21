# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 03 — Gold metrics

# COMMAND ----------
from pyspark.sql import functions as F

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "dea_capstone_dev")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
silver = f"{catalog}.{schema}.silver_orders"
dim_table = f"{catalog}.{schema}.dim_customers"
daily_table = f"{catalog}.{schema}.gold_daily_sales"
customer_table = f"{catalog}.{schema}.gold_customer_sales"

dimension = spark.createDataFrame(
    [("c01", "north", "standard"), ("c02", "south", "premium"), ("c04", "north", "standard")],
    "customer_id STRING, region STRING, segment STRING",
)
dimension.write.mode("overwrite").saveAsTable(dim_table)

enriched = spark.table(silver).join(F.broadcast(dimension), "customer_id", "left")
assert enriched.where("region IS NULL").count() == 0

daily = enriched.groupBy("order_date", "region").agg(
    F.sum("amount").alias("revenue"),
    F.countDistinct("order_id").alias("orders"),
    F.countDistinct("customer_id").alias("customers"),
)
daily.write.mode("overwrite").saveAsTable(daily_table)

by_customer = enriched.groupBy("customer_id", "segment").agg(
    F.sum("amount").alias("lifetime_value"),
    F.countDistinct("order_id").alias("order_count"),
)
by_customer.write.mode("overwrite").saveAsTable(customer_table)

display(daily.orderBy("order_date", "region"))
