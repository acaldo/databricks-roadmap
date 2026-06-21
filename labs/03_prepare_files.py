# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 03A — Prepare files for COPY INTO

# COMMAND ----------
import json
import uuid
from time import time_ns

catalog = "workspace"
schema = "dea_roadmap"
volume = "course_files"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.{volume}")

source = f"/Volumes/{catalog}/{schema}/{volume}/copy_into"
dbutils.fs.mkdirs(source)

batch_id = time_ns() // 1_000
batch = [
    {"order_id": batch_id, "customer_id": "c01", "amount": 19.95, "order_date": "2026-06-10"},
    {"order_id": batch_id + 1, "customer_id": "c02", "amount": 48.00, "order_date": "2026-06-10"},
]
path = f"{source}/orders_{uuid.uuid4().hex}.json"
dbutils.fs.put(path, "\n".join(json.dumps(row) for row in batch), overwrite=False)
print(f"Created {path}")

# COMMAND ----------
display(dbutils.fs.ls(source))
