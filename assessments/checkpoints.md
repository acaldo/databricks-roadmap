# Checkpoints

Cada checkpoint tiene 10 preguntas. Tiempo sugerido: 15 minutos. Umbral: 8/10.

## Checkpoint 1 — Platform

### 1. ¿Qué componente centraliza permisos y lineage?
A. MLflow  B. Unity Catalog  C. Auto Loader  D. Photon

### 2. Una tabla se crea sin `LOCATION`. ¿Qué tipo es por defecto en Unity Catalog?
A. Foreign  B. External  C. Managed  D. Temporary

### 3. ¿Qué almacena Delta Lake para soportar transacciones e historial?
A. Un transaction log  B. Un dashboard  C. Un endpoint REST  D. Una clave SSH

### 4. ¿Qué compute encaja mejor con consultas SQL BI interactivas?
A. SQL warehouse  B. GPU cluster  C. REST client  D. Volume

### 5. ¿Qué permite `DESCRIBE HISTORY`?
A. Ver permisos  B. Ver operaciones/versiones de una tabla Delta  C. Crear un schema  D. Optimizar joins

### 6. ¿Qué ventaja ofrece serverless?
A. Gestión manual total  B. Compute administrado y autoescalado  C. Datos sin gobierno  D. Coste siempre cero

### 7. Al hacer `DROP` de una managed table, Unity Catalog…
A. conserva siempre los archivos  B. elimina metadatos y datos administrados  C. elimina el catálogo  D. convierte a external

### 8. Una external table se diferencia porque…
A. no tiene esquema  B. los archivos y su ciclo de vida los administra el usuario  C. no admite lecturas  D. siempre es temporal

### 9. ¿Qué nombre identifica por completo una tabla UC?
A. table  B. schema.table  C. catalog.schema.table  D. workspace.table

### 10. ¿Qué propiedad NO garantiza que una solución sea adecuada?
A. Cumplir latencia  B. Cumplir gobierno  C. Ser la opción más grande  D. Ajustarse al workload

## Checkpoint 2 — Ingestion

### 1. ¿Qué comando SQL carga archivos incremental e idempotentemente?
A. MERGE SCHEMA  B. COPY INTO  C. CLONE FILE  D. LOAD CACHE

### 2. ¿Qué fuente usa Auto Loader?
A. `cloudFiles`  B. `deltaFiles`  C. `autoStream`  D. `ucFiles`

### 3. ¿Para qué sirve `checkpointLocation`?
A. Guardar credenciales  B. Conservar progreso del stream  C. Crear un cluster  D. Enmascarar columnas

### 4. Millones de archivos y esquema cambiante. ¿Qué elegir?
A. INSERT manual  B. Auto Loader  C. Dashboard refresh  D. VACUUM

### 5. ¿Qué conserva `_rescued_data`?
A. Solo filas válidas  B. Datos inesperados por campo/tipo  C. Passwords  D. Historial de Jobs

### 6. ¿Qué ocurre al repetir `COPY INTO` sobre archivos ya cargados sin forzar recarga?
A. Los duplica  B. Los omite  C. Borra destino  D. Cambia formato

### 7. ¿Qué solución favorece conectores administrados a SaaS/bases empresariales?
A. Lakeflow Connect  B. ZORDER  C. Delta Sharing  D. MLflow

### 8. Dos fuentes Auto Loader independientes deberían…
A. compartir siempre checkpoint  B. usar checkpoints separados  C. no usar esquema  D. escribir CSV local

### 9. ¿Qué patrón carga solo datos nuevos desde la última ejecución?
A. Full overwrite  B. Incremental  C. Cross join  D. Masking

### 10. Antes de elegir ingesta deben compararse…
A. color de UI  B. volumen, frecuencia, tipo y gobierno  C. número de notebooks  D. nombre del equipo

## Checkpoint 3 — Transformations

### 1. ¿En qué capa se tipa y deduplica normalmente?
A. Bronze  B. Silver  C. Gold  D. Source

### 2. ¿Qué join conserva pedidos sin cliente dimensional coincidente?
A. INNER  B. LEFT  C. CROSS  D. LEFT SEMI

### 3. Una dimensión muy pequeña puede optimizarse con…
A. broadcast join  B. cross join  C. collect de facts  D. más nulos

### 4. ¿Qué operación convierte elementos de un array en filas?
A. split  B. explode  C. pivot only  D. cast

### 5. Para conservar la versión más reciente por id de forma determinista se usa…
A. `dropDuplicates` sin orden  B. window + `row_number` ordenada  C. `distinct` global  D. `limit(1)`

### 6. ¿Qué diferencia principal tiene `unionByName`?
A. Une por nombres de columna  B. Hace join por clave  C. Agrega métricas  D. Ordena datos

### 7. ¿Qué objeto Gold persiste físicamente resultados precomputados y se mantiene por plataforma?
A. View  B. Materialized view  C. Temp view  D. UDF

### 8. ¿Cuál es un quality check razonable?
A. `amount > 0` y clave no nula  B. Cambiar todos los ids  C. Eliminar lineage  D. Usar cross join

### 9. ¿Qué agregación estima cardinalidad con menor coste?
A. `approx_count_distinct`  B. `sum`  C. `mean`  D. `collect_list`

### 10. Para validar revenue Gold se debería…
A. confiar en UI  B. reconciliar con suma Silver  C. comparar nombres de tabla  D. aumentar particiones

## Checkpoint 4 — Jobs and CI/CD

### 1. ¿Qué representa una dependencia en un DAG?
A. Orden requerido entre tareas  B. Tipo de dato  C. Privilegio  D. Formato

### 2. Tras arreglar una task fallida, ¿qué evita repetir tareas exitosas?
A. Full rerun  B. Repair run  C. VACUUM  D. Clone

### 3. ¿Qué controla fallos transitorios?
A. Retries  B. ZORDER  C. Masking  D. Catalog binding

### 4. ¿Qué trigger responde a archivos en una ubicación UC?
A. Scheduled  B. File arrival  C. Table update  D. Continuous

### 5. ¿Qué trigger responde a cambios en tablas fuente?
A. Table update  B. Manual  C. File arrival  D. Cron únicamente

### 6. ¿Qué comando comprueba configuración de un Bundle?
A. `databricks bundle validate`  B. `git validate`  C. `spark bundle test`  D. `dbfs deploy`

### 7. ¿Dónde se definen recursos declarativos del Bundle?
A. YAML  B. PNG  C. Parquet  D. JVM bytecode

### 8. ¿Qué permite un target?
A. Configurar entorno dev/prod  B. Cambiar un LEFT a INNER  C. Crear JSON  D. Leer Spark UI

### 9. ¿Qué secuencia es correcta?
A. deploy→validate→init  B. validate→deploy→run  C. run→destroy→validate  D. commit→VACUUM→mask

### 10. ¿Qué relación existe entre Git push y Bundle deploy?
A. Son idénticos  B. Versionar código y desplegar recursos son acciones distintas  C. Deploy borra Git  D. Git crea compute

## Checkpoint 5 — Optimization

### 1. ¿Qué métrica suele delatar skew?
A. Tareas con duraciones muy desiguales  B. Todas iguales  C. Cero filas  D. Nombre largo

### 2. ¿Qué es spilling?
A. Escritura temporal a disco por presión de memoria  B. Enmascarado  C. Lineage  D. Un trigger

### 3. ¿Qué acción reduce shuffle al unir dimensión pequeña?
A. Broadcast  B. Cross join  C. Repartition(1) siempre  D. Collect facts

### 4. ¿Dónde se inspeccionan stages y task metrics?
A. Spark UI  B. Catalog Explorer únicamente  C. Git history  D. SQL syntax help

### 5. Liquid Clustering reemplaza principalmente…
A. particionamiento/ZORDER como estrategia de layout  B. Unity Catalog  C. Lakeflow Jobs  D. SQL

### 6. Predictive optimization puede administrar…
A. OPTIMIZE de managed tables  B. contraseñas  C. PR approvals  D. Python syntax

### 7. Tras un cambio de rendimiento se debe…
A. medir otra vez  B. asumir mejora  C. ocultar métricas  D. duplicar datos

### 8. ¿Qué parámetro influye en particiones de shuffle SQL?
A. `spark.sql.shuffle.partitions`  B. `cloudFiles.format`  C. `USE CATALOG`  D. `max_retries`

### 9. Un OOM puede relacionarse con…
A. particiones enormes o collect indebido  B. un GRANT SELECT  C. lineage  D. nombre de schema

### 10. ¿Qué NO arregla por sí solo Liquid Clustering?
A. Un join cartesiano accidental  B. Layout de archivos  C. Data skipping  D. Organización por claves

## Checkpoint 6 — Governance

### 1. ¿Cuál es un principal?
A. Grupo  B. Columna  C. Delta log  D. Checkpoint

### 2. Para consultar `catalog.schema.table` suelen requerirse…
A. USE CATALOG, USE SCHEMA y SELECT  B. MODIFY solo  C. CREATE CATALOG  D. OWN en metastore

### 3. ¿Qué comando concede privilegios?
A. GRANT  B. MERGE  C. OPTIMIZE  D. REPAIR

### 4. ¿Qué control restringe filas en query time?
A. Row filter  B. Column rename  C. Cluster policy  D. Checkpoint

### 5. ¿Qué control oculta valores sensibles de una columna?
A. Column mask  B. Auto Loader  C. Trigger  D. Broadcast

### 6. ¿Cuándo se prefiere ABAC?
A. Reglas centrales basadas en tags sobre muchos activos  B. Un filtro ad hoc local  C. Ordenar DataFrame  D. Ingerir archivos

### 7. Al eliminar una external table, normalmente…
A. se conservan archivos subyacentes  B. se borran siempre archivos  C. se borra el metastore  D. se crea un volume

### 8. ¿Qué muestra origen y destinos de datos?
A. Lineage  B. Retry  C. Spill  D. Cron

### 9. `DENY` sirve para…
A. denegar explícitamente un privilegio  B. agregar filas  C. crear dashboard  D. evolucionar esquema

### 10. Para compartir una vista curada sin base directa puede usarse…
A. Dynamic view  B. Cross join  C. Driver log  D. Checkpoint
