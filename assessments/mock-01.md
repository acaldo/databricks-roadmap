# Mock Exam 01

45 preguntas · 90 minutos · una respuesta por pregunta.

### 1. Una tabla UC se crea sin `LOCATION`. ¿Quién administra sus archivos y ciclo de vida?
A. El cliente JDBC  B. Unity Catalog  C. Git  D. El dashboard

### 2. Analistas ejecutan SQL interactivo con concurrencia variable. ¿Qué compute encaja mejor?
A. SQL warehouse serverless  B. Un Volume  C. Auto Loader  D. REST client local

### 3. Se necesita consultar una tabla Delta antes de un `UPDATE`. ¿Qué capacidad usar?
A. Repair run  B. Time travel  C. Row mask  D. File arrival

### 4. Una tabla de solo lectura referencia datos en un sistema externo mediante federation. ¿Tipo?
A. Managed  B. External  C. Foreign  D. Temporary

### 5. ¿Qué ventaja describe serverless compute?
A. El usuario configura nodos  B. Databricks administra provisioning y scaling  C. No consume recursos  D. Omite UC

### 6. `COPY INTO` se ejecuta dos veces sobre los mismos archivos. ¿Resultado esperado?
A. Duplicados  B. Los archivos ya cargados se omiten  C. DROP del destino  D. Conversión a CSV

### 7. Llegarán millones de archivos y habrá evolución frecuente de esquema. ¿Qué herramienta priorizar?
A. Auto Loader  B. INSERT manual  C. Dashboard task  D. VACUUM

### 8. Un campo JSON tiene un tipo inesperado y se configuró rescued data. ¿Dónde queda?
A. Se pierde  B. `_rescued_data`  C. Job history  D. Transaction log solamente

### 9. ¿Qué impide que un stream reprocesse desde cero tras reiniciar?
A. `checkpointLocation`  B. `ORDER BY`  C. GRANT  D. Broadcast

### 10. Auto Loader con `addNewColumns` descubre una columna. ¿Qué patrón operativo es apropiado?
A. Eliminar UC  B. Permitir retry/restart tras actualizar esquema  C. Hacer cross join  D. Desactivar checkpoint

### 11. Se requiere un conector administrado desde una aplicación empresarial. ¿Opción principal?
A. Lakeflow Connect managed connector  B. Liquid Clustering  C. Delta Sharing  D. MLflow

### 12. Un notebook usa JDBC para traer datos cada noche. ¿Cómo producirlo?
A. Programarlo en Lakeflow Jobs  B. Abrirlo manualmente  C. Ejecutar OPTIMIZE  D. Crear mask

### 13. Un sistema entrega un fichero diario completo y pequeño. ¿Patrón inicial razonable?
A. Batch ingestion  B. Continuous streaming obligatorio  C. ABAC  D. Cross join

### 14. ¿Qué modo de Auto Loader reduce listados repetidos usando eventos del almacenamiento?
A. File notification  B. Broadcast  C. Time travel  D. Table update trigger

### 15. ¿Qué expresión elimina filas con `customer_id` nulo?
A. `filter(col("customer_id").isNotNull())`  B. `drop("customer_id")`  C. `fill(0)`  D. `select()`

### 16. Hay varias versiones por `order_id`. Se debe conservar la de mayor `updated_at`. ¿Solución?
A. `distinct()`  B. Window + `row_number` descendente  C. `limit(1)` global  D. Cross join

### 17. Se deben conservar todos los pedidos aunque falte la dimensión cliente. ¿Join?
A. INNER  B. LEFT desde pedidos  C. CROSS  D. LEFT SEMI

### 18. Una dimensión de 500 filas se une a 500 millones de hechos. ¿Optimización probable?
A. Broadcast dimension  B. Collect facts  C. Cross join  D. Repartition(1)

### 19. Dos DataFrames tienen mismas columnas en distinto orden. ¿Operación segura?
A. `unionByName`  B. `join` sin clave  C. `subtract`  D. `groupBy`

### 20. ¿Qué función convierte un array `items` en una fila por elemento?
A. `split`  B. `explode`  C. `coalesce`  D. `rank`

### 21. Se acepta una estimación de clientes únicos para reducir coste. ¿Función?
A. `approx_count_distinct`  B. `sum`  C. `collect_set` obligatorio  D. `mean`

### 22. Un resultado Gold precomputado debe refrescarse y acelerar BI. ¿Objeto?
A. Materialized view  B. Python list  C. Temp view  D. Checkpoint

### 23. ¿Qué contenido corresponde mejor a Gold?
A. JSON crudo  B. Ventas diarias por región listas para BI  C. Filas inválidas sin tratar  D. Credenciales

### 24. ¿Cuál es la mejor validación de una métrica Gold?
A. Reconciliar totales con Silver  B. Comprobar solo el nombre  C. Ver que tenga columnas  D. Aumentar compute

### 25. Dos tasks dependen de Bronze pero no entre sí. ¿Cómo puede ejecutarlas el DAG?
A. En paralelo tras Bronze  B. Solo secuencial siempre  C. Antes de Bronze  D. Como máscaras

### 26. Una task falla por un error de red transitorio. ¿Configuración útil?
A. Retry  B. Row filter  C. ZORDER  D. Revoke

### 27. Bronze y Silver terminaron; Gold falló. Tras corregir Gold, ¿acción eficiente?
A. Repair run  B. Borrar job  C. Full refresh obligatorio  D. Crear catálogo

### 28. Un job debe iniciar al llegar ficheros a un Volume UC. ¿Trigger?
A. File arrival  B. Scheduled  C. Table update  D. Continuous

### 29. Un job debe iniciar al cambiar una tabla fuente observada. ¿Trigger?
A. Table update  B. File arrival  C. Cron  D. Manual only

### 30. Se necesita ejecutar alerting solo si `invalid_rows > 0`. ¿Control flow?
A. If/else task  B. Cross join  C. OPTIMIZE  D. Column mask

### 31. La misma task debe ejecutarse para una lista de regiones. ¿Control flow?
A. For each  B. Repair only  C. Time travel  D. GRANT

### 32. ¿Qué concepto Bundle diferencia valores de dev y prod?
A. Target  B. DataFrame  C. Checkpoint  D. Spill

### 33. ¿Qué comando debe ejecutarse antes de desplegar?
A. `databricks bundle validate`  B. `databricks tables drop`  C. `git vacuum`  D. `spark deploy`

### 34. ¿Cómo promover el mismo código entre entornos?
A. Variables/overrides por target  B. Copiar notebooks y editar a mano  C. Hardcodear prod  D. Omitir Git

### 35. ¿Qué flujo favorece revisión antes de integrar código?
A. Branch + commit + pull request  B. Editar prod directamente  C. VACUUM + OPTIMIZE  D. Repair run

### 36. En un Bundle, una notebook task sin definición de cluster puede usar…
A. Serverless compute  B. Solo GPU  C. Un Volume como compute  D. Nada

### 37. En Spark UI una task tarda 20× más que las demás y lee casi todos los datos. ¿Causa probable?
A. Data skew  B. Column mask  C. Lineage  D. Retry

### 38. Un stage muestra muchos bytes escritos a disco durante shuffle. ¿Fenómeno?
A. Spilling  B. Delta Sharing  C. Federation  D. Branching

### 39. ¿Qué configuración controla el número inicial de particiones de shuffle SQL?
A. `spark.sql.shuffle.partitions`  B. `cloudFiles.format`  C. `bundle.target`  D. `USE SCHEMA`

### 40. Se necesita cambiar claves de organización sin redefinir particiones completas. ¿Feature?
A. Liquid Clustering  B. Static partition only  C. Column mask  D. Job queue

### 41. ¿Qué feature ejecuta mantenimiento como `OPTIMIZE` en managed tables?
A. Predictive optimization  B. Auto Loader  C. Git folders  D. Lakeflow Connect

### 42. Un grupo ya tiene `SELECT`, pero no puede resolver la tabla. ¿Qué puede faltar?
A. `USE CATALOG` y `USE SCHEMA`  B. MODIFY  C. CREATE METASTORE  D. OWN VOLUME

### 43. ¿Qué queda al hacer DROP de una external table?
A. Normalmente los archivos externos  B. Nada siempre  C. El job solamente  D. El checkpoint únicamente

### 44. Se debe ocultar email salvo a stewards. ¿Control específico?
A. Column mask  B. Row filter por región  C. File trigger  D. Broadcast

### 45. Una política central debe aplicar máscaras a futuras columnas etiquetadas como sensibles. ¿Enfoque?
A. ABAC  B. Máscara manual en cada consulta  C. COPY INTO  D. Time travel
