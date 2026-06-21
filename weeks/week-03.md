# Week 03 — Batch ingestion

## Learn

Batch vs incremental, idempotencia, archivos en Unity Catalog Volumes, formatos y `COPY INTO`.

## Build

Ejecuta `labs/03_copy_into.sql` dos veces y demuestra que la segunda ejecución no duplica archivos ya cargados. Compara `COPY INTO` con un `INSERT INTO` manual.

## Explain

“Why is `COPY INTO` idempotent, and when is it a good choice?”

## Done when

Puedes reconocer la sintaxis correcta y explicar qué metadatos necesita una carga repetible.
