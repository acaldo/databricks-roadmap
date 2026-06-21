# Mock Exam 02

45 preguntas · 90 minutos · una respuesta por pregunta.

### 1. Un equipo quiere que Databricks gestione almacenamiento, optimización y borrado de datos. ¿Tabla?
A. Managed  B. External  C. Foreign  D. Temporary

### 2. ¿Qué capa aporta transacciones ACID sobre archivos del lakehouse?
A. Delta Lake  B. Git  C. Lakeflow Jobs  D. JDBC

### 3. ¿Qué componente gobierna tablas, volumes, funciones y permisos?
A. Unity Catalog  B. Spark UI  C. Auto Loader  D. Photon only

### 4. Un workload BI necesita endpoints SQL administrados. ¿Compute?
A. SQL warehouse  B. Python dict  C. Volume  D. External location

### 5. ¿Qué afirmación sobre Free Edition es correcta?
A. Usa compute serverless con cuotas  B. Incluye cualquier red privada  C. Tiene SLA productivo  D. Requiere classic compute

### 6. Se cargarán unos miles de archivos, ejecución SQL diaria y esquema estable. ¿Opción simple?
A. `COPY INTO`  B. Cross join  C. ABAC  D. MLflow

### 7. ¿Qué propiedad de `COPY INTO` permite programarlo repetidamente?
A. Idempotencia sobre archivos procesados  B. Siempre sobrescribe tabla  C. No registra archivos  D. Solo lee JDBC

### 8. ¿Qué combinación habilita seguimiento de esquema en Auto Loader?
A. `cloudFiles.schemaLocation`  B. `spark.sql.shuffle.partitions`  C. `USE CATALOG`  D. `max_retries`

### 9. Se procesan dos carpetas independientes con Auto Loader. ¿Diseño correcto?
A. Checkpoint separado por workload  B. Un checkpoint compartido siempre  C. Sin checkpoint  D. Un SQL warehouse por archivo

### 10. Un campo nuevo no debe detener ingesta y debe conservarse para análisis. ¿Modo?
A. Rescue  B. Drop all  C. Broadcast  D. Repair run

### 11. Se requiere importar Salesforce con menor operación posible. ¿Priorizar?
A. Lakeflow Connect managed connector si está disponible  B. Requests manuales en laptop  C. Cross join  D. ZORDER

### 12. Datos anidados JSON llegan a Bronze. ¿Operación útil en Silver?
A. `explode` sobre arrays relevantes  B. `VACUUM` para tipar  C. `GRANT` para aplanar  D. Retry

### 13. Un REST API tiene paginación y debe ejecutarse cada hora. ¿Producción apropiada?
A. Notebook/client REST orquestado por Lakeflow Jobs  B. Copiar a mano  C. Row filter  D. Time travel

### 14. ¿Qué criterio favorece Auto Loader frente a `COPY INTO`?
A. Millones de archivos y evolución frecuente  B. Una tabla sin datos  C. Enmascarado  D. PR review

### 15. Bronze debe optimizar principalmente…
A. Trazabilidad y fidelidad al origen  B. Métricas finales de negocio  C. Enmascarado de cada usuario  D. Dashboards

### 16. Se debe normalizar `" C01 "` a `c01`. ¿Transformación?
A. `lower(trim(col))`  B. `explode(col)`  C. `sum(col)`  D. `broadcast(col)`

### 17. ¿Qué join devuelve solo coincidencias de ambos lados?
A. INNER  B. LEFT  C. FULL  D. CROSS

### 18. Dos datasets compatibles deben conservar duplicados al combinarse. ¿SQL?
A. `UNION ALL`  B. `UNION`  C. `INTERSECT`  D. `MINUS`

### 19. ¿Qué función asigna orden dentro de cada `order_id`?
A. `row_number` con Window  B. `sum` sin group  C. `explode`  D. `coalesce(1)`

### 20. Se exige que emails inválidos no entren a Silver pero se conserven. ¿Diseño?
A. Quarantine table  B. DROP source  C. Ignorarlos sin registro  D. Gold only

### 21. ¿Qué objeto Gold contiene lógica consultada pero no materializa resultados?
A. View  B. Materialized view  C. Managed table  D. Streaming table

### 22. Una tabla Gold debe actualizarse incrementalmente desde un stream. ¿Objeto adecuado?
A. Streaming table  B. Python list  C. Static CSV  D. Row mask

### 23. ¿Qué join puede generar explosión cartesiana?
A. CROSS  B. LEFT SEMI  C. INNER con clave única  D. Broadcast por sí mismo

### 24. ¿Qué validación detecta duplicados de negocio?
A. `count(*)` frente a `count(distinct business_key)`  B. `DESCRIBE HISTORY` solo  C. `SHOW CATALOGS`  D. `OPTIMIZE`

### 25. Una task debe ejecutarse aunque su upstream falle para limpiar recursos. ¿Qué se debe configurar?
A. Run-if/dependency condition apropiada  B. Column mask  C. Auto Loader rescue  D. Liquid Clustering

### 26. ¿Qué vista ayuda a comparar duración actual con historial?
A. Job run history  B. Catalog comments  C. Git diff únicamente  D. Volume browser

### 27. Una task agotó retries y fue corregida. ¿Qué conserva resultados exitosos previos?
A. Repair run  B. Full rerun  C. DELETE job  D. DROP schema

### 28. ¿Qué trigger es puramente temporal?
A. Scheduled  B. File arrival  C. Table update  D. Continuous event loop

### 29. Para ejecutar una task por cada tabla de una lista se usa…
A. For each  B. Row filter  C. COPY INTO  D. Time travel

### 30. ¿Qué permite el grafo DAG en la UI?
A. Detectar bloqueos/dependencias upstream  B. Cambiar tipos Delta  C. Crear grupos UC  D. Enmascarar datos

### 31. ¿Qué archivo es obligatorio en la raíz de un Bundle?
A. `databricks.yml`  B. `requirements.lock` siempre  C. `Dockerfile`  D. `spark.xml`

### 32. ¿Qué comando despliega recursos declarados?
A. `databricks bundle deploy`  B. `databricks bundle explain`  C. `git run`  D. `spark grant`

### 33. El target prod debe reutilizar código pero cambiar esquema. ¿Cómo?
A. Override de variable en target  B. Editar notebook desplegado  C. Duplicar repo  D. Renombrar columnas

### 34. ¿Qué práctica evita cambios directos sin revisión?
A. Pull request  B. Repair run  C. COPY INTO  D. VACUUM

### 35. ¿Qué ventaja aporta IaC con Bundles?
A. Recursos versionables y despliegues repetibles  B. Elimina necesidad de permisos  C. Cero tests  D. Datos sin catálogo

### 36. Spark UI muestra gran shuffle tras join. La dimensión cabe en memoria. ¿Primer experimento?
A. Broadcast dimension y volver a medir  B. Cross join  C. Collect facts  D. Más archivos pequeños

### 37. Unas pocas keys concentran 90% de filas. ¿Problema?
A. Skew  B. Masking  C. Lineage  D. Idempotence

### 38. ¿Qué métrica apoya diagnóstico de OOM?
A. Tamaño de particiones y memoria/spill  B. Nombre del notebook  C. Número de grants  D. Edad del catalog

### 39. ¿Qué hace `OPTIMIZE` en una tabla con Liquid Clustering?
A. Reorganiza incrementalmente archivos según clustering keys  B. Cambia permisos  C. Inicia Jobs  D. Crea checkpoint

### 40. Con predictive optimization habilitada, ¿qué evitar normalmente?
A. Jobs `OPTIMIZE` redundantes programados  B. Managed tables  C. Unity Catalog  D. SQL queries

### 41. Un usuario tiene SELECT pero no `USE SCHEMA`. ¿Resultado?
A. No puede resolver/consultar el objeto  B. SELECT implica todo  C. Se vuelve owner  D. Se crea dynamic view

### 42. ¿Qué principal es apropiado para automatización no humana?
A. Service principal  B. Column  C. Volume  D. DataFrame

### 43. Una regla debe mostrar solo la región del usuario. ¿Control?
A. Row filter  B. Column rename  C. File trigger  D. Broadcast

### 44. Se comparte una versión transformada sin acceso a tablas base. ¿Objeto útil?
A. Dynamic view  B. Checkpoint  C. Spark stage  D. Git branch

### 45. ¿Por qué usar ABAC con governed tags?
A. Aplicación central y automática a activos coincidentes  B. Cargar JSON  C. Reducir shuffle  D. Reintentar tasks
