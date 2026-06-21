# Lab 07 — Lakeflow Jobs

## Create the DAG

In **Jobs & Pipelines**, create `dea_retail_pipeline` with three notebook tasks:

```text
bronze_ingest → silver_transform → gold_metrics
```

- Use serverless compute.
- Add one retry to `silver_transform` with a short retry interval.
- Pass `catalog=workspace` and `schema=dea_roadmap` as task parameters where supported.
- Leave the job manual for the first run.

## Failure experiment

1. Temporarily add `raise RuntimeError("planned failure")` to Silver.
2. Run the job and inspect task states and the DAG.
3. Remove the failure.
4. Choose **Repair run** and rerun failed plus dependent tasks.
5. Confirm Bronze did not execute again.

## Trigger decision table

| Requirement | Trigger |
|---|---|
| Execute every weekday at 06:00 | Scheduled |
| Start when a file reaches a UC location | File arrival |
| Start after monitored source tables change | Table update |
| Long-running near-real-time workload | Continuous |
| External orchestrator controls execution | None/manual/API |

## Control-flow exercise

Design, without executing, a fourth task that runs a quality notebook only when `silver_transform` reports `invalid_rows > 0`. Explain when an if/else task is preferable to encoding the branch inside a large notebook.
