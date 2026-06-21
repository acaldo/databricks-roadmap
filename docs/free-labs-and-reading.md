# Laboratorios gratuitos y lecturas complementarias

Selección revisada el **21 de junio de 2026**. Prioriza siempre el material marcado como esencial; lo opcional sirve para profundizar, no para retrasar el roadmap.

## Leyenda

- ✅ **Free Edition:** ejecutable normalmente con el workspace gratuito.
- ⚠️ **Parcial/variable:** alguna pantalla, permiso o servicio puede estar limitado; realiza las secciones disponibles.
- 📖 **Lectura:** conocimiento conceptual o referencia, sin necesidad de ejecutar.

Free Edition utiliza compute serverless, tiene cuotas y no soporta R ni Scala. Cuando un tutorial muestre varios lenguajes, utiliza **Python/PySpark o SQL**.

## Semana 1 — Workspace, notebooks y DataFrames

- ✅ [Query and visualize data from a notebook](https://docs.databricks.com/aws/en/getting-started/quick-start): consulta `samples.nyctaxi.trips` y crea una visualización.
- ✅ [Load and transform data using PySpark DataFrames](https://docs.databricks.com/aws/en/getting-started/dataframes): carga un CSV a un Volume, transforma y guarda una tabla. Para Free Edition sube el CSV desde la UI.
- 📖 [Databricks notebooks](https://docs.databricks.com/aws/en/notebooks/): navegación, celdas, lenguajes y visualizaciones.
- **Evidencia:** notebook propio con una consulta SQL, la misma consulta en PySpark y una captura/nota de diferencias.

## Semana 2 — Delta Lake y Unity Catalog

- ✅ [Create and manage Delta Lake tables](https://docs.databricks.com/aws/en/delta/tutorial): creación, escritura, update, merge, history y optimización.
- ✅ [Get started with Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/get-started): conceptos y recorrido inicial; omite administración de cuenta no disponible.
- 📖 [Unity Catalog table types](https://docs.databricks.com/aws/en/tables/delta-table): managed, external y foreign.
- 📖 [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/): control de acceso, auditoría, discovery y lineage.
- **Evidencia:** tabla comparativa managed/external/foreign y ejecución de `DESCRIBE DETAIL` + `DESCRIBE HISTORY`.

## Semana 3 — `COPY INTO`

- ✅ [`COPY INTO` tutorial/reference](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into): carga idempotente desde Volumes u object storage.
- 📖 [Choose between Auto Loader and `COPY INTO`](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/): compara escala, coste y evolución de esquema.
- ✅ Repite `labs/03_copy_into.sql` tres veces: dos sin nuevos archivos y una tras generar un archivo nuevo.
- **Evidencia:** tabla con conteos antes/después y explicación de por qué no aparecen duplicados de archivo.

## Semana 4 — Auto Loader y Lakeflow Connect

- ✅ [What is Auto Loader?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader): arquitectura y fuente `cloudFiles`.
- ✅ [Schema inference and evolution](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema): schema location, hints, evolution y rescued data.
- ⚠️ [Lakeflow Connect documentation](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/): lee el overview y explora conectores visibles en tu workspace; no configures una fuente empresarial real.
- **Evidencia:** un lote con columna inesperada, resultado observado y matriz de decisión entre cuatro métodos de ingesta.

## Semana 5 — Limpieza y calidad Silver

- ✅ [Clean and validate data](https://docs.databricks.com/aws/en/data-engineering/best-practices): entra desde la sección de best practices a limpieza batch/stream.
- 📖 [PySpark DataFrame API](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/dataframe.html): referencia primaria de transformaciones.
- 📖 [PySpark functions](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html): tipos, nulos, arrays, strings y fechas.
- **Evidencia:** contrato Silver escrito con cinco reglas, tabla de quarantine y deduplicación determinista.

## Semana 6 — Modelado Gold

- 📖 [Databricks data engineering best practices](https://docs.databricks.com/aws/en/data-engineering/best-practices): joins, modelado y validación.
- 📖 [Spark SQL performance tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html): caching, partitions y join strategies.
- ⚠️ [Lakeflow Spark Declarative Pipelines tutorials](https://docs.databricks.com/aws/en/ldp/tutorials): realiza “Create your first pipeline” si Jobs & Pipelines permite crear el recurso.
- **Evidencia:** dos tablas Gold, reconciliación con Silver y explicación de view/materialized view/streaming table.

## Semana 7 — Lakeflow Jobs

- ✅ [Configure Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-job): crea job, tasks y dependencias desde UI.
- ✅ [Schedules and triggers](https://docs.databricks.com/aws/en/jobs/triggers): scheduled, file arrival, table update, continuous y manual.
- ✅ [Troubleshoot and repair failures](https://docs.databricks.com/aws/en/jobs/repair-job-failures): inspección y repair run.
- ✅ [Schedule a notebook job](https://docs.databricks.com/aws/en/notebooks/schedule-notebook-jobs): versión corta para empezar desde un notebook.
- **Evidencia:** captura o diagrama del DAG, fallo planificado y anotación de qué tareas ejecutó el repair run.

## Semana 8 — Git y Declarative Automation Bundles

- ⚠️ [Bundle tutorials](https://docs.databricks.com/aws/en/dev-tools/bundles/tutorials): sigue “Develop a job with Declarative Automation Bundles”. Requiere CLI y autenticación.
- 📖 [What are Declarative Automation Bundles?](https://docs.databricks.com/aws/en/dev-tools/bundles): modelo mental y ciclo de vida.
- 📖 [Bundle command group](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands): `validate`, `deploy`, `run`, `summary` y `destroy`.
- ⚠️ [Git folders](https://docs.databricks.com/aws/en/repos/): practica branch, commit y pull si conectas un repositorio personal.
- **Evidencia:** salida de `bundle validate -t dev`, diff entre targets dev/prod y un commit local.

## Semana 9 — Spark UI y optimización

- ✅ [Spark UI guide](https://docs.databricks.com/aws/en/compute/spark-ui-guide/): jobs, stages, tasks, SQL DAG y métricas.
- ✅ [Delta optimization tutorial](https://docs.databricks.com/aws/en/delta/tutorial): sección `OPTIMIZE` y clustering.
- 📖 [Liquid Clustering](https://docs.databricks.com/aws/en/delta/clustering): selección de claves, `CLUSTER BY AUTO` y relación con predictive optimization.
- 📖 [Optimize data file layout](https://docs.databricks.com/aws/en/delta/optimize): compaction y recomendaciones actuales.
- **Evidencia:** diagnóstico con formato síntoma → métrica → causa → cambio → nueva medición.

## Semana 10 — Governance & Security

- ✅ [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference): jerarquía y privilegios mínimos.
- ⚠️ [Row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks): ejecuta funciones/máscaras solo si tienes permisos y grupos adecuados.
- 📖 [Unity Catalog best practices](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices): aislamiento, ownership y least privilege.
- ✅ [Data lineage](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-lineage): observa lineage generado por tus tablas del curso.
- **Evidencia:** matriz de privilegios, lineage Bronze→Silver→Gold y comparación ABAC/mask/dynamic view.

## Semana 11 — Capstone y pipeline declarativo opcional

- ✅ Ejecuta `capstone/README.md` de principio a fin.
- ⚠️ [Build an ETL pipeline with Lakeflow Spark Declarative Pipelines](https://docs.databricks.com/aws/en/ldp/tutorials): replica una parte del capstone como pipeline administrado.
- 📖 [Data engineering best practices](https://docs.databricks.com/aws/en/data-engineering/best-practices): contrasta tu solución con observability, quality y production considerations.
- **Evidencia:** acceptance checks, segunda ejecución idempotente y retrospectiva técnica.

## Semana 12 — Repaso y examen

- 📖 [Certification page](https://www.databricks.com/learn/certification/data-engineer-associate): formato, idiomas y registro.
- 📖 [Current exam guide](https://www.databricks.com/sites/default/files/2026-03/databricks-certified-data-engineer-associate-exam-guide-may-4-2026.pdf): vuelve a descargarla dos semanas antes del examen.
- ✅ Resuelve únicamente las sample questions incluidas en la guía oficial y nuestros dos mocks.
- **Evidencia:** dos mocks ≥80%, ningún dominio <75% y vocabulario técnico explicado en inglés.

## Formación gratuita en Databricks Academy

Databricks ofrece cursos gratuitos, webinars grabados y sesiones de roadmap mediante [Databricks Academy](https://customer-academy.databricks.com/). Crea/inicia sesión con tu cuenta y busca exactamente:

1. **Data Ingestion with Lakeflow Connect**
2. **Deploy Workloads with Lakeflow Jobs**
3. **Build Data Pipelines with Lakeflow Spark Declarative Pipelines**
4. **Data Management and Governance with Unity Catalog**
5. **DevOps Essentials for Data Engineering**
6. **Data Interoperability with Unity Catalog**

La disponibilidad y el nombre visible pueden variar por perfil o renovación del catálogo. Si un curso no aparece, usa la lectura oficial equivalente de esta guía y continúa; no bloquees una semana por ello.

## Demos opcionales

- ⚠️ [Databricks dbdemos](https://github.com/databricks-demos/dbdemos) instala demos end-to-end. No es parte del camino mínimo: algunas demos crean recursos, necesitan permisos no presentes en Free Edition y pueden consumir cuota.
- 📖 [Databricks Demos on GitHub](https://github.com/databricks-demos) sirve para leer arquitecturas y notebooks, no para memorizar APIs antiguas.

No instales una demo a ciegas. Revisa qué recursos crea, qué compute requiere y si tiene limpieza documentada.
