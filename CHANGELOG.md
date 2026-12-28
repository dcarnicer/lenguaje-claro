# Cambios

## 1.4.0 (28 de diciembre de 2026)

Esta versión parte de la 1.2.0. En la última prueba, la 1.3.0 no se entendía mejor, aunque era un 28 % más larga. De la 1.3.0 se conserva lo que evita errores.

Novedades:

- **Condiciones o normas:** una estructura para explicar un contrato, un reglamento o unas bases, con un título por tema.
- **Casos poco frecuentes:** las decisiones técnicas, los documentos con apartados propios, los textos largos y las imágenes pasan a `casos.md`. El modelo lo lee solo si lo necesita.
- **Cotejo:** avisa si no localiza en el texto nuevo una condición o una duda del original.
- **Revisor:** avisa de un importe de cinco cifras sin espacio («10140 €») y ya no toma por inicial la letra de un sitio, como en «la escalera B.».

Cambios que afectan a los textos:

- **Reuniones:** las decisiones van por tema y en oraciones completas. Ya no empiezan por «Aprobado», «Descartado» o «Pendiente».
- **Procedimientos:** cada paso empieza por la acción o por su condición. La advertencia va delante solo si la acción borra algo o no se puede deshacer.
- **Informes que comparan opciones:** el resumen, la tabla y los siguientes pasos tienen una forma fija.
- **Previsiones y motivos:** una previsión no se da por hecha y un motivo no se supone.
- **Avisos, cartas y comunicación interna:** comparten una sola estructura.
- **Varios públicos:** si son tres grupos o más, van en una lista.

## 1.3.0 (28 de diciembre de 2026)

Novedades:

- **Informe que compara opciones:** una estructura propia, con el orden del resumen, las columnas de la tabla y lo que explica el párrafo.
- **Decisión técnica:** una estructura para los registros de decisiones de arquitectura (los documentos ADR).
- **Documentos con apartados propios:** al reescribirlos, se conservan los apartados, el orden y la numeración.
- **Ejemplos:** uno de cada estructura nueva y otro más completo de un aviso con dos públicos.
- **Revisor:** avisa si un número de cuatro cifras lleva espacio («9 200»).

Cambios que afectan a los textos:

- En una comparación, las razones para descartar una opción salen de las notas o de la tabla. No valen frases como «solo conviene si queremos gastar menos».
- Si a una cifra de la tabla le falta algo, se dice en la propia celda.
- Los siguientes pasos solo recogen tareas de las notas, la decisión y lo que depende de un plazo. Una duda no se convierte en una tarea.
- Los avisos a socios o abonados llevan «tú»; los avisos a pacientes, «usted».
- Un nombre de código va entre paréntesis la primera vez, detrás de las palabras que dicen qué es.
- La forma corta de un nombre largo ya no se anuncia entre paréntesis.
- Las siglas que el lector usa en su trabajo no se desarrollan.
- Las oraciones cortas que dependen una de otra se unen.

Corrección del revisor: ya no confunde `!=` con una exclamación sin abrir.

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
