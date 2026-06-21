# Databricks Data Engineer Associate — Roadmap 0→100

Kit de estudio de 12 semanas para preparar en inglés la certificación **Databricks Certified Data Engineer Associate**, con explicaciones en español y terminología técnica bilingüe.

La fuente de verdad es la [guía oficial vigente desde el 4 de mayo de 2026](https://www.databricks.com/sites/default/files/2026-03/databricks-certified-data-engineer-associate-exam-guide-may-4-2026.pdf). No se utilizan dumps ni preguntas filtradas; todas las evaluaciones de este repositorio son originales.

## Primeros pasos

1. Crea una cuenta en [Databricks Free Edition](https://docs.databricks.com/aws/en/getting-started/ce-migration).
2. Lee [la guía de instalación](docs/setup-free-edition.md).
3. Completa el diagnóstico de la Semana 1.
4. Registra el resultado en [PROGRESS.md](PROGRESS.md).
5. Sigue el [roadmap](ROADMAP.md) y no avances de semana con menos de 80% en el checkpoint.

## Contenido

- `weeks/`: guía y entregables de cada semana.
- `labs/`: notebooks `.py` y `.sql` importables en Databricks.
- `capstone/`: pipeline Bronze → Silver → Gold y Automation Bundle.
- `assessments/`: checkpoints, dos simulacros cronometrados y respuestas separadas.
- `docs/`: instalación, glosario, estrategia y enlaces oficiales.
- `tools/`: validaciones locales sin dependencias externas.

## Material gratuito complementario

- [Laboratorios gratuitos y lecturas por semana](docs/free-labs-and-reading.md)
- [Guía de campo para Free Edition](docs/free-edition-field-guide.md)
- [Glosario bilingüe](docs/glossary.md)
- [Fuentes oficiales](docs/resources.md)

## Ritmo semanal

- 2 h de teoría y documentación oficial.
- 3 h de laboratorio.
- 1 h de preguntas tipo examen.
- 1–2 h de repaso y registro de errores.

Los notebooks usan el catálogo configurable `workspace` y el esquema `dea_roadmap`. Si tu Free Edition muestra otro catálogo con permisos de escritura, cambia la variable `catalog` al comienzo del notebook.

## Definición de “listo para rendir”

- Dos simulacros consecutivos con al menos 80%.
- Ningún dominio por debajo de 75%.
- Capstone ejecutado de principio a fin sin copiar la solución.
- Capacidad para explicar en inglés las decisiones principales de compute, ingesta, gobierno y optimización.

Antes de reservar el examen, vuelve a comprobar la guía oficial: Databricks recomienda revisarla dos semanas antes de rendir.
