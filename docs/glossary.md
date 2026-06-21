# Glosario bilingüe

| English term | Español / idea clave |
|---|---|
| Data Intelligence Platform | Plataforma unificada para datos, analítica, IA y gobierno |
| Lakehouse | Combina flexibilidad de data lake con capacidades de warehouse |
| Delta Lake | Capa de tablas con transacciones ACID, historial y evolución de esquema |
| Unity Catalog | Gobierno central de datos y otros activos mediante jerarquía de securables |
| catalog / schema / table | catálogo / esquema / tabla: jerarquía habitual de nombres |
| managed table | Unity Catalog administra metadatos, archivos y ciclo de vida |
| external table | Unity Catalog gobierna metadatos; el propietario administra los archivos |
| foreign table | Referencia de solo lectura a un sistema externo mediante federation |
| batch | Procesamiento de un conjunto acotado de datos |
| streaming | Procesamiento continuo o incremental de datos nuevos |
| idempotent | Repetir la operación no duplica su efecto |
| schema enforcement | Rechazar o rescatar datos que no cumplen el esquema |
| schema evolution | Adaptar el destino a cambios permitidos del esquema |
| rescued data column | Columna que conserva campos o tipos inesperados para revisión |
| checkpoint | Estado persistente que permite continuar un stream sin reprocesar |
| Auto Loader | Fuente `cloudFiles` para ingesta incremental escalable de archivos |
| `COPY INTO` | Carga SQL incremental e idempotente de archivos a Delta |
| Lakeflow Connect | Conectores administrados/estándar para ingesta de fuentes empresariales |
| Bronze | Datos crudos, trazables y con mínima transformación |
| Silver | Datos limpios, tipados, validados y deduplicados |
| Gold | Datos modelados y agregados para consumo de negocio |
| DataFrame | Colección distribuida con esquema y API declarativa |
| narrow transformation | Transformación que no exige redistribuir datos entre particiones |
| wide transformation | Transformación que normalmente provoca shuffle |
| shuffle | Redistribución de datos entre ejecutores/particiones |
| data skew | Algunas particiones concentran mucho más trabajo que otras |
| spilling | Escritura temporal a disco por presión de memoria |
| broadcast join | Copiar una relación pequeña a ejecutores para evitar gran shuffle |
| Liquid Clustering | Organización incremental y adaptable de datos mediante claves de clustering |
| predictive optimization | Mantenimiento administrado que decide y ejecuta optimizaciones |
| task / job / run | unidad de trabajo / definición orquestada / ejecución concreta |
| DAG | Grafo dirigido de tareas y dependencias |
| retry | Repetición automática de una tarea fallida |
| repair run | Reejecución de tareas fallidas/omitidas sin repetir todo el job |
| trigger | Condición que inicia un job: tiempo, archivo, tabla, continuo o manual |
| Declarative Automation Bundle | Definición como código de recursos y despliegues Databricks |
| target | Configuración de despliegue como dev o prod |
| principal | Usuario, grupo o service principal que recibe privilegios |
| securable | Objeto gobernable al que se aplican privilegios |
| row filter | UDF que restringe filas visibles en tiempo de consulta |
| column mask | UDF que transforma valores sensibles visibles |
| ABAC | Políticas centralizadas basadas en atributos/tags |
| lineage | Trazabilidad de orígenes, transformaciones y destinos |

Para cada término, practica dos frases: una definición en inglés y un escenario donde lo elegirías.
