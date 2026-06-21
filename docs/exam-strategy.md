# Estrategia de examen

El examen oficial contiene 45 preguntas puntuables y dura 90 minutos. Nuestro objetivo operativo es responder en dos pasadas:

1. **Primera pasada (60 min):** responde lo seguro; marca lo dudoso; máximo 80 segundos por pregunta.
2. **Segunda pasada (25 min):** revisa preguntas marcadas buscando palabras como *most appropriate*, *least operational overhead*, *incrementally* o *governed*.
3. **Control final (5 min):** comprueba preguntas sin respuesta y selecciones múltiples.

## Cómo leer escenarios

- Identifica primero el requisito dominante: escala, latencia, coste, simplicidad, idempotencia o gobierno.
- Descarta opciones sintácticamente imposibles antes de comparar arquitecturas.
- No añadas requisitos que el escenario no menciona.
- Ante dos soluciones válidas, elige la administrada y de menor carga operativa cuando el escenario lo favorezca.
- Distingue comportamiento del producto de permisos: una instrucción correcta puede fallar si falta `USE CATALOG`, `USE SCHEMA` o privilegio sobre el objeto.

## Inglés técnico

- *upstream/downstream*: anterior/posterior en el flujo.
- *retry/rerun/repair run*: reintento/nueva ejecución/reparación parcial.
- *data skew/spilling*: distribución desigual/escritura temporal a disco.
- *schema enforcement/evolution*: cumplimiento/evolución del esquema.
- *managed/external*: ciclo de vida administrado/ubicación administrada externamente.

No memorices letras de respuesta. Explica por qué cada distractor es incorrecto; esa explicación es el aprendizaje real.
