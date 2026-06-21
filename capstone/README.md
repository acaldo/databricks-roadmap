# Capstone — Retail Medallion Pipeline

Pipeline reproducible que carga pedidos JSON, conserva Bronze, crea una Silver tipada/deduplicada y publica dos tablas Gold.

## Arquitectura

```text
JSON in Unity Catalog Volume
        │
        ▼
bronze_orders (COPY INTO, idempotent)
        │
        ▼
silver_orders (quality + deterministic deduplication)
        │
        ├───────────────┐
        ▼               ▼
gold_daily_sales   gold_customer_sales
        └───────┬───────┘
                ▼
          quality checks
```

## Ejecución manual

Importa y ejecuta en orden:

1. `notebooks/00_generate_source.py`
2. `notebooks/01_bronze.py`
3. `notebooks/02_silver.py`
4. `notebooks/03_gold.py`
5. `notebooks/04_quality.py`

Todos aceptan widgets `catalog` y `schema`, con defaults `workspace` y `dea_capstone_dev`.

## Ejecución como Bundle

Requiere Databricks CLI 0.218.0 o posterior y autenticación configurada.

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev retail_pipeline
```

El job omite definición de cluster para utilizar serverless compute. El target `dev` usa prefijo del usuario y esquema de desarrollo; `prod` usa modo producción y un esquema independiente. No despliegues a `prod` desde una cuenta de aprendizaje.

## Prueba de idempotencia

Ejecuta el pipeline dos veces. Los archivos conservan nombres estables y `COPY INTO` omite los ya procesados. Las capas Silver/Gold se recalculan de forma determinista. Los conteos y métricas deben permanecer iguales.

## Acceptance criteria

- Bronze contiene 6 registros fuente.
- Silver contiene 4 pedidos válidos y únicos.
- Un pedido duplicado conserva la versión más reciente.
- Un pedido con importe negativo queda fuera de Silver.
- La suma Gold coincide con la suma Silver.
- Las tablas Gold no contienen claves dimensionales nulas.
- Una segunda ejecución no cambia conteos ni revenue.

## Ejercicio final

Sin modificar la solución base, diseña en papel:

- un trigger por llegada de archivos;
- una rama que notifique cuando haya filas inválidas;
- un control `SELECT` para un grupo `analysts`;
- la estrategia para promover exactamente el mismo código a prod.
