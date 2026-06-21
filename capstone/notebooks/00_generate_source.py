# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 00 — Generate deterministic source files

# COMMAND ----------
import json

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "dea_capstone_dev")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
volume = "retail_source"
source = f"/Volumes/{catalog}/{schema}/{volume}/orders"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.{volume}")
dbutils.fs.mkdirs(source)

batches = {
    "orders_001.json": [
        {"order_id": 1, "customer_id": "C01", "order_date": "2026-06-01", "amount": 100.0, "status": "paid", "ingested_at": "2026-06-01T09:00:00Z", "source_file": "orders_001.json"},
        {"order_id": 2, "customer_id": " C02 ", "order_date": "2026-06-01", "amount": 50.0, "status": "paid", "ingested_at": "2026-06-01T09:01:00Z", "source_file": "orders_001.json"},
        {"order_id": 3, "customer_id": "C03", "order_date": "2026-06-02", "amount": -5.0, "status": "paid", "ingested_at": "2026-06-02T10:00:00Z", "source_file": "orders_001.json"},
    ],
    "orders_002.json": [
        {"order_id": 2, "customer_id": "C02", "order_date": "2026-06-01", "amount": 55.0, "status": "corrected", "ingested_at": "2026-06-02T11:00:00Z", "source_file": "orders_002.json"},
        {"order_id": 4, "customer_id": "C01", "order_date": "2026-06-03", "amount": 20.0, "status": "paid", "ingested_at": "2026-06-03T12:00:00Z", "source_file": "orders_002.json"},
        {"order_id": 5, "customer_id": "C04", "order_date": "2026-06-03", "amount": 75.5, "status": "paid", "ingested_at": "2026-06-03T12:05:00Z", "source_file": "orders_002.json"},
    ],
}

for filename, rows in batches.items():
    dbutils.fs.put(f"{source}/{filename}", "\n".join(json.dumps(row) for row in rows), overwrite=True)

assert len(dbutils.fs.ls(source)) >= 2
print(f"Source ready: {source}")
