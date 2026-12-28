# Cambios

## 1.2.0 (28 de diciembre de 2026)

Novedades:

- **Varios públicos:** qué va primero y cómo se separa lo que hace cada grupo.
- **Malas noticias:** en qué orden se cuentan y cómo se nombra un fallo sin culpar al lector.
- **Datos secundarios:** van al final y no se borran.
- **Avisos del final:** qué falta, qué no está claro, qué puede sobrar y si hace falta una imagen o una versión en lectura fácil.
- **Imágenes:** cuándo ayudan, dónde van y qué dice su texto alternativo.
- **Prueba con lectores:** una guía corta, `prueba.md`.
- **Revisor:** detecta imágenes sin texto alternativo, documentos largos sin índice y fórmulas como «lamentamos comunicarle».

Cambios que afectan a los textos:

- Si se calcula una fecha límite, se conserva la fecha de la que sale.
- Un nombre largo que se repite lleva una forma corta.
- Una sigla que solo aparece una vez no se escribe, salvo que se conozca más que el nombre.
- Los términos en inglés que no están en la tabla se conservan solo en los textos para especialistas.
- Cada oración empieza por lo que el lector ya sabe.
- Los documentos de más de 2000 palabras llevan índice.

Corrección del cotejo: un dato que solo está en los avisos del final cuenta como perdido.

Fuentes: esta versión se ha contrastado con un resumen privado de la norma completa. Los detalles están en `norma.md`.

## 1.1.0 (28 de diciembre de 2026)

Novedades:

- **Cotejo con el original:** `comparar.py` busca cifras, fechas, enlaces y códigos perdidos al reescribir. También avisa de datos nuevos y de dudas, límites y excepciones que desaparecen.
- **Estilo siempre activo:** una versión corta de las reglas para Claude Code, que se puede copiar en `AGENTS.md`.
- **Sección «Fidelidad»:** qué no puede cambiar al simplificar un texto.
- **Comunicación interna:** una estructura nueva.
- **Revisor:** avisa si un texto mezcla sinónimos o usa siglas sin explicar.
- **Real Decreto 707/2026:** la skill parte de su definición de lenguaje claro, indica qué reglas se apoyan en él y avisa si un documento exige lectura fácil.
- **Fuentes:** cómo trabajan otros proyectos.

Cambios que afectan a los textos:

- Las reuniones y los informes tienen un título, unas decisiones y unas tareas con forma fija.
- Los plazos se escriben «como muy tarde el 5 de marzo» si ese día cuenta.
- El año va solo en la primera fecha.
- Si el original usa dos palabras para lo mismo, se conserva la primera.

Correcciones del revisor:

- «Ha dicho» ya no se confunde con «dicho contrato».
- «La opción B.» ya no se lee como una abreviatura.

## 1.0.0 (28 de diciembre de 2026)

Primera versión pública. Incluye:

- La skill, con seis estructuras de texto y las decisiones de estilo.
- El vocabulario y las explicaciones fijas de términos jurídicos.
- El revisor automático y sus pruebas.
- Siete casos de prueba y los textos de tres modelos, con la skill y sin ella.
