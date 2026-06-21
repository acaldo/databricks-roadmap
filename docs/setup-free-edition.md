# Configurar Databricks Free Edition

## 1. Crear el entorno

1. Abre la [página oficial de registro](https://docs.databricks.com/aws/en/getting-started/ce-migration).
2. Regístrate con una cuenta personal y entra al workspace creado automáticamente.
3. Confirma que puedes abrir **Workspace**, **Catalog**, **SQL Editor** y **Jobs & Pipelines**.
4. En Catalog Explorer localiza un catálogo donde tengas `USE CATALOG`, `CREATE SCHEMA` y `CREATE TABLE`. En Free Edition suele ser `workspace`.

Free Edition es serverless-only y aplica cuotas de uso. No uses datos personales, sensibles ni empresariales. Consulta las [limitaciones vigentes](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).

## 2. Crear el área del curso

Ejecuta en SQL Editor:

```sql
CREATE SCHEMA IF NOT EXISTS workspace.dea_roadmap;
USE CATALOG workspace;
USE SCHEMA dea_roadmap;

CREATE OR REPLACE TABLE hello_delta AS
SELECT 1 AS id, 'ready' AS status, current_timestamp() AS created_at;

SELECT * FROM hello_delta;
```

Si `workspace` no es escribible, sustituye el catálogo en todos los notebooks.

## 3. Importar notebooks

Los `.py` de `labs/` y `capstone/notebooks/` usan el formato Databricks source. En el workspace, usa **Import → File** o crea un Git folder cuando el proyecto esté alojado en un repositorio remoto.

Ejecuta primero `labs/01_first_delta.py`. Cada notebook comienza eliminando o reemplazando únicamente objetos del esquema del curso; nunca apunta a catálogos de producción.

## 4. CLI y Bundles (Semana 8)

La CLI solo es necesaria para validar o desplegar el bundle desde tu equipo. La documentación actual requiere Databricks CLI `0.218.0` o superior para Bundles.

```bash
databricks --version
databricks auth login --host https://TU-WORKSPACE
cd capstone
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev retail_pipeline
```

No ejecutes `deploy` hasta haber revisado `capstone/databricks.yml` y reemplazado cualquier host de ejemplo.

## 5. Validación local

Desde la raíz del proyecto:

```bash
python3 tools/validate_course.py
```

Esta comprobación no sustituye la ejecución en Databricks; valida estructura, número de preguntas y sintaxis Python compatible localmente.
