# Plan de 12 semanas

## Método de avance

Cada semana sigue el ciclo **Learn → Build → Explain → Test → Review**. El checkpoint se aprueba con 80%. Si no se alcanza, revisa el registro de errores, repite únicamente los laboratorios relacionados y vuelve a intentar el checkpoint 48 horas después.

| Semana | Dominio | Resultado observable | Laboratorio principal |
|---:|---|---|---|
| 1 | Punto cero | Crear tablas Delta con SQL y PySpark y medir el nivel inicial | `labs/01_first_delta.py` |
| 2 | Plataforma | Elegir compute y explicar Delta Lake/Unity Catalog | `labs/02_platform_and_delta.sql` |
| 3 | Ingesta batch | Cargar archivos idempotentemente con `COPY INTO` | `labs/03_copy_into.sql` |
| 4 | Ingesta incremental | Procesar archivos con Auto Loader y evolución de esquema | `labs/04_auto_loader.py` |
| 5 | Silver | Limpiar, tipar, deduplicar y validar datos | `labs/05_silver_transformations.py` |
| 6 | Gold | Construir joins, métricas y objetos para BI | `labs/06_gold_modeling.py` |
| 7 | Lakeflow Jobs | Diseñar un DAG con dependencias, retries y triggers | `labs/07_jobs_design.md` |
| 8 | CI/CD | Validar un Declarative Automation Bundle dev/prod | `capstone/databricks.yml` |
| 9 | Rendimiento | Diagnosticar shuffle, skew y spilling con Spark UI | `labs/09_performance.py` |
| 10 | Gobierno | Aplicar privilegios, row filters y column masks | `labs/10_governance.sql` |
| 11 | Capstone | Ejecutar un pipeline Bronze → Silver → Gold | `capstone/README.md` |
| 12 | Examen | Completar dos simulacros en 90 minutos | `assessments/README.md` |

## Distribución recomendada

- **Lunes (60 min):** objetivos y lectura oficial.
- **Miércoles (90 min):** notas y ejemplos guiados.
- **Viernes (120 min):** laboratorio sin interrupciones.
- **Sábado (90–150 min):** checkpoint, corrección y flashcards.
- **Domingo (30 min):** explicar en voz alta tres conceptos en inglés.

## Proyecto transversal

El caso de estudio representa ventas de una tienda. Los datos llegan como JSON/CSV, se conservan en Bronze, se limpian y deduplican en Silver y terminan en tablas Gold de ventas diarias y clientes. El mismo caso reaparece durante todo el recorrido para evitar laboratorios aislados sin contexto.

## Regla de fuentes

En caso de contradicción, prevalecen: (1) exam guide vigente, (2) documentación oficial actual, (3) materiales de Databricks Academy, (4) este repositorio. Consulta [docs/resources.md](docs/resources.md).
