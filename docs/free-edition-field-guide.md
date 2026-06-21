# Guía de campo para Free Edition

## Qué sí aprovecharemos

- Notebooks Python/PySpark y SQL.
- Serverless compute.
- Unity Catalog, tablas Delta y Volumes del workspace.
- SQL editor, visualizaciones y datasets `samples`.
- Diseño y prueba de pipelines con Lakeflow cuando la función esté habilitada.

## Límites que cambian la práctica

- No hay classic compute: si un tutorial pide “Create cluster”, selecciona serverless o utiliza nuestro notebook equivalente.
- No hay R ni Scala: usa la pestaña Python.
- El acceso saliente a internet puede estar restringido: descarga archivos localmente y súbelos a un Volume mediante la UI.
- Hay cuotas diarias/mensuales: evita datos enormes, loops innecesarios y streams continuos.
- Solo existe un workspace/metastore y faltan controles enterprise de cuenta, red y compliance.

## Equivalencias para el examen

| Si Free Edition no permite… | Practica de esta manera |
|---|---|
| Crear varios usuarios/grupos reales | Escribe la cadena `USE CATALOG` → `USE SCHEMA` → `SELECT` y predice el resultado |
| Configurar identidad/SCIM/SSO | Aprende propósito y límites mediante lectura; no simules credenciales |
| Probar todos los conectores managed | Construye matriz de decisión por fuente, frecuencia y volumen |
| Comparar classic cluster types | Resuelve escenarios conceptuales de coste, aislamiento y workload |
| Mantener un stream largo | Usa `availableNow=True` y razona sobre continuous mode |
| Desplegar una función preview | Estudia requisitos/semántica y conserva el SQL comentado |

## Higiene de cuota

1. Detén pruebas cuando ya obtuviste la evidencia buscada.
2. Usa datasets sintéticos pequeños salvo en el laboratorio de performance.
3. No ejecutes `OPTIMIZE FULL` repetidamente.
4. Prefiere triggers `availableNow` para prácticas incrementales.
5. No uses datos personales ni corporativos: Free Edition es para aprendizaje no comercial.

Consulta siempre las [limitaciones oficiales actuales](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).
