# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 04 — Auto Loader
# MAGIC Procesa archivos nuevos con `cloudFiles`, checkpoint y rescued data.

# COMMAND ----------
import json
import uuid

catalog = "workspace"
schema = "dea_roadmap"
volume = "course_files"
target = f"{catalog}.{schema}.bronze_auto_events"
root = f"/Volumes/{catalog}/{schema}/{volume}/auto_loader"
source = f"{root}/input"
schema_path = f"{root}/schema"
checkpoint = f"{root}/checkpoint"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.{volume}")
dbutils.fs.mkdirs(source)

def write_batch(rows):
    path = f"{source}/events_{uuid.uuid4().hex}.json"
    dbutils.fs.put(path, "\n".join(json.dumps(row) for row in rows), overwrite=False)
    return path

write_batch([
    {"event_id": 1, "event_type": "view", "event_ts": "2026-06-12T10:00:00Z"},
    {"event_id": 2, "event_type": "purchase", "event_ts": "2026-06-12T10:05:00Z"},
])

# COMMAND ----------
def ingest_available_files():
    query = (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaLocation", schema_path)
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaEvolutionMode", "rescue")
        .option("rescuedDataColumn", "_rescued_data")
        .load(source)
        .writeStream.option("checkpointLocation", checkpoint)
        .trigger(availableNow=True)
        .toTable(target)
    )
    query.awaitTermination()

ingest_available_files()
display(spark.table(target).orderBy("event_id"))

# COMMAND ----------
# A producer introduces a new field. In rescue mode it is preserved rather than silently lost.
write_batch([
    {"event_id": 3, "event_type": "refund", "event_ts": "2026-06-12T11:00:00Z", "reason": "duplicate"}
])
ingest_available_files()
display(spark.table(target).orderBy("event_id"))

# COMMAND ----------
# MAGIC %md
# MAGIC **Experiment:** use a fresh source/checkpoint and change `schemaEvolutionMode` to
# MAGIC `addNewColumns`. Auto Loader updates the tracked schema and the stream must restart;
# MAGIC this is why production Jobs commonly configure retries.
