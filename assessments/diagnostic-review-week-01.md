# Revisión razonada del diagnóstico — Week 01

Commit evaluado: `ec776e7`  
Resultado: **19/20 — 95%**  
Aciertos: 19 · Errores: 1

El diagnóstico mide fundamentos, no el nivel final de certificación. La única respuesta incorrecta fue la pregunta 6, relacionada con vocabulario de dependencias en Lakeflow Jobs.

## 1. Filtrado antes de una agregación

**Tu respuesta:** B · **Correcta:** B · ✅

`WHERE` elimina filas antes de que se formen los grupos y se calculen agregaciones.

- **A. `ORDER BY`:** ordena el resultado; no decide qué filas participan en la agregación.
- **B. `WHERE`:** correcta; filtra las filas de entrada.
- **C. `HAVING`:** filtra grupos después de `GROUP BY`, normalmente usando valores agrupados o agregados.
- **D. `SELECT`:** define las expresiones/columnas proyectadas, no es la cláusula de filtrado previa.

Ejemplo:

```sql
SELECT region, SUM(amount)
FROM sales
WHERE status = 'paid'
GROUP BY region
HAVING SUM(amount) > 1000;
```

## 2. Longitud de una lista Python

**Tu respuesta:** B · **Correcta:** B · ✅

`len([10, 20, 30])` devuelve `3` porque la lista contiene tres elementos.

- **A. 2:** podría confundirse con el último índice, que es `2`; longitud e índice no son lo mismo.
- **B. 3:** correcta.
- **C. 30:** es el valor del último elemento.
- **D. Error:** la lista y la llamada a `len` son válidas.

## 3. Join que conserva la izquierda

**Tu respuesta:** C · **Correcta:** C · ✅

Un `LEFT JOIN` conserva todas las filas del lado izquierdo y rellena con `NULL` las columnas derechas cuando no hay coincidencia.

- **A. `INNER`:** devuelve solo coincidencias.
- **B. `CROSS`:** produce el producto cartesiano.
- **C. `LEFT`:** correcta.
- **D. `RIGHT SEMI`:** no expresa conservación de todas las filas izquierdas; además, el semi join habitual de Spark es `LEFT SEMI` y devuelve únicamente filas izquierdas con coincidencia.

## 4. Qué es un DataFrame de PySpark

**Tu respuesta:** A · **Correcta:** A · ✅

Un DataFrame es una estructura tabular distribuida con columnas nombradas y esquema. Spark construye un plan lógico y ejecuta el trabajo sobre compute distribuido.

- **A:** correcta.
- **B:** CSV es un formato/origen; al leerlo puede producirse un DataFrame.
- **C:** una lista Python es local al driver y no equivale a una colección distribuida.
- **D:** un dashboard consume resultados; no es una estructura de procesamiento.

## 5. Conteo de valores distintos en SQL

**Tu respuesta:** C · **Correcta:** C · ✅

En Databricks SQL se utiliza `COUNT(DISTINCT x)`. No cuenta valores `NULL`.

- **A. `SUM`:** suma valores numéricos; no calcula cardinalidad.
- **B. `COUNT_DISTINCT`:** no es la sintaxis SQL pedida. No confundir con funciones de la API PySpark como `count_distinct`.
- **C. `COUNT(DISTINCT x)`:** correcta.
- **D. `UNIQUE`:** no es una función agregada de conteo en Databricks SQL.

## 6. Significado de *upstream task*

**Tu respuesta:** A · **Correcta:** B · ❌

Una tarea *upstream* está antes en el flujo y actúa como dependencia o productora para tareas posteriores. Una tarea *downstream* viene después y consume su resultado o espera su estado.

```text
bronze_ingest  →  silver_transform  →  gold_metrics
    upstream          actual            downstream
```

Desde la perspectiva de `silver_transform`, `bronze_ingest` es upstream y `gold_metrics` es downstream.

- **A. Tarea posterior:** incorrecta; eso describe *downstream*.
- **B. Tarea antecesora:** correcta.
- **C. Tarea manual:** manual/programada describe cómo se dispara, no su posición en el DAG.
- **D. Tarea eliminada:** no guarda relación con upstream/downstream.

**Regla de memoria:** el agua baja (*downstream*) después de pasar por la parte alta (*upstream*).

## 7. División SQL

**Tu respuesta:** B · **Correcta:** B · ✅

`SELECT 10 / 2` calcula `5`.

- **A. 2:** es el divisor, no el cociente.
- **B. 5:** correcta.
- **C. 10:** es el dividendo.
- **D. `NULL`:** aparecería ante determinados operandos nulos o errores tratados, no en esta división válida.

El tipo de presentación puede variar (`5` o un valor decimal equivalente), pero la opción numéricamente correcta sigue siendo B.

## 8. Asociación clave–valor en Python

**Tu respuesta:** C · **Correcta:** C · ✅

Un `dict` almacena pares clave–valor: `{"customer_id": "c01"}`.

- **A. `tuple`:** secuencia ordenada e inmutable.
- **B. `set`:** colección de elementos únicos sin asociación clave–valor.
- **C. `dict`:** correcta.
- **D. `range`:** secuencia eficiente de enteros.

## 9. Operación que suele producir shuffle

**Tu respuesta:** C · **Correcta:** C · ✅

`groupBy` necesita reunir en la misma partición las filas con igual clave, por lo que normalmente redistribuye datos mediante shuffle.

- **A. `select` simple:** suele ser una transformación estrecha sin redistribución.
- **B. `filter`:** normalmente filtra dentro de cada partición existente.
- **C. `groupBy`:** correcta.
- **D. `withColumn` con literal:** normalmente calcula localmente por partición.

“Suele” es importante: el plan físico y las optimizaciones pueden cambiar detalles; se confirma con `explain()` y Spark UI.

## 10. Significado de ETL

**Tu respuesta:** B · **Correcta:** B · ✅

ETL significa **Extract, Transform, Load**: extraer desde fuentes, transformar conforme a reglas y cargar al destino.

- **A, C y D:** son expansiones inventadas y no corresponden al término de data engineering.
- **B:** correcta.

Existe también ELT, donde primero se carga y luego se transforma dentro de la plataforma destino.

## 11. Clave primaria lógica

**Tu respuesta:** B · **Correcta:** B · ✅

Una clave primaria lógica debe identificar una fila: ser única y no nula.

- **A. Siempre nula:** impediría identificar registros.
- **B. Única y no nula:** correcta.
- **C. String obligatoriamente:** puede ser entera, string, UUID o compuesta.
- **D. Secreta:** una clave no es una credencial.

Matiz Databricks: ciertas constraints declaradas pueden ser informativas y no sustituir controles de calidad que verifiquen unicidad.

## 12. `dropDuplicates(["id"])`

**Tu respuesta:** B · **Correcta:** B · ✅

Devuelve un DataFrame con una sola fila por valor/combinación del subconjunto `id`.

- **A:** `drop("id")` sería la operación que elimina la columna.
- **B:** correcta.
- **C:** no garantiza orden.
- **D:** no cuenta valores.

Matiz esencial: si las filas duplicadas difieren en otras columnas, esta operación no define cuál conservar. Para “la versión más reciente”, usa Window + `row_number` con un orden determinista.

## 13. Carga idempotente

**Tu respuesta:** B · **Correcta:** B · ✅

Una operación idempotente puede repetirse sin multiplicar el efecto final. Por ejemplo, `COPY INTO` omite normalmente archivos que ya registró como procesados.

- **A:** puede ejecutarse muchas veces; justamente busca que sea seguro hacerlo.
- **B:** correcta.
- **C:** idempotencia aplica a batch y streaming.
- **D:** no implica ausencia de esquema.

## 14. Formato semiestructurado

**Tu respuesta:** A · **Correcta:** A · ✅

JSON representa campos, arrays y objetos anidados con estructura flexible.

- **A. JSON:** correcta.
- **B. PNG** y **C. MP3:** formatos binarios de imagen/audio.
- **D. EXE:** formato ejecutable, no formato de intercambio de datos semiestructurados.

## 15. Capa de datos crudos

**Tu respuesta:** C · **Correcta:** C · ✅

Bronze conserva datos de origen con transformaciones mínimas para mantener trazabilidad y permitir reprocesamiento.

- **A. Gold:** métricas/modelos listos para consumo.
- **B. Silver:** datos limpios, tipados, validados y deduplicados.
- **C. Bronze:** correcta.
- **D. Platinum:** no forma parte del patrón Medallion estándar de tres capas.

## 16. Distribución desigual de datos

**Tu respuesta:** B · **Correcta:** B · ✅

*Data skew* ocurre cuando algunas claves/particiones concentran mucho más volumen y trabajo que otras.

- **A. Spill:** datos intermedios escritos a disco por presión de memoria.
- **B. Skew:** correcta.
- **C. Lineage:** trazabilidad del flujo de datos.
- **D. Grant:** concesión de privilegios.

Skew puede provocar una o pocas tasks extremadamente lentas y, a su vez, contribuir a spilling.

## 17. Agregar filas con SQL

**Tu respuesta:** A · **Correcta:** A · ✅

`INSERT INTO table VALUES (...)` agrega filas a una tabla existente.

- **A. `INSERT INTO`:** correcta.
- **B. `DESCRIBE`:** inspecciona metadatos.
- **C. `REVOKE`:** retira privilegios.
- **D. `DROP VIEW`:** elimina una vista.

No confundir `INSERT INTO` con `INSERT OVERWRITE`, que reemplaza el conjunto afectado.

## 18. Detección de nulos en PySpark

**Tu respuesta:** A · **Correcta:** A · ✅

`col("x").isNull()` construye la expresión Spark explícita para comprobar `NULL`.

- **A:** correcta.
- **B. `col("x") == None`:** no es la forma fiable; en semántica SQL, comparar con `NULL` produce resultado desconocido en lugar de `TRUE`.
- **C. `NULL(x)`:** no es una función válida para este propósito.
- **D. `is_missing(x)`:** no es la API PySpark estándar.

Para lo contrario utiliza `isNotNull()`.

## 19. DAG

**Tu respuesta:** B · **Correcta:** B · ✅

DAG significa **Directed Acyclic Graph**: un grafo dirigido sin ciclos que representa tasks y dependencias.

- **A:** no es un formato de archivo.
- **B:** correcta.
- **C:** no es un privilegio de Unity Catalog.
- **D:** no es un tipo de compute.

El DAG permite ver qué tarea está bloqueada por una dependencia upstream y cuáles pueden ejecutarse en paralelo.

## 20. Aprender de un error

**Tu respuesta:** C · **Correcta:** C · ✅

Explicar por qué la correcta funciona y por qué falla cada distractor transforma un acierto/error aislado en un modelo mental reutilizable.

- **A:** memorizar letras falla cuando cambia el orden o el escenario.
- **B:** ignorar el error conserva la confusión.
- **C:** correcta.
- **D:** adivinar no produce evidencia de comprensión.

## Diagnóstico final

Tu base de SQL, Python y PySpark es sólida para comenzar. El punto de mejora inmediato no es técnico sino de **vocabulario de orquestación en inglés**:

- upstream = anterior/productor/dependencia;
- downstream = posterior/consumidor/dependiente;
- retry = repetir automáticamente una task fallida;
- rerun = nueva ejecución;
- repair run = reejecutar la parte fallida/dependiente conservando éxitos previos.

## Fuentes para repasar

- [Databricks SQL language reference](https://docs.databricks.com/aws/en/sql/language-manual)
- [`HAVING` clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-having)
- [`COUNT` aggregate function](https://docs.databricks.com/aws/en/sql/language-manual/functions/count)
- [PySpark DataFrame API](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/dataframe.html)
- [Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/)
- [Medallion architecture](https://docs.databricks.com/aws/en/lakehouse/medallion)
