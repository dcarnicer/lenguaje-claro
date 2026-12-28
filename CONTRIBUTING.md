# Colaborar

Puedes ayudar de tres formas:

- **Avisa de un falso positivo del revisor:** abre una incidencia con la oración exacta y el mensaje que da.
- **Propón una palabra:** di qué se evita, qué se usa y un ejemplo real.
- **Propón una regla:** explica qué duda resuelve y enseña dos textos de modelos distintos que la resuelvan de forma diferente.

## Criterios

- **Una sola opción:** una regla que admite dos respuestas no ayuda a escribir igual.
- **Sin textos ajenos:** no copies la norma UNE-ISO ni la guía de la RAE. Cita el apartado o la página y explica la idea con tus palabras. Tampoco envíes un resumen completo de la norma. El texto de las leyes sí se puede copiar.
- **Sin datos reales:** usa nombres y cifras inventados en los ejemplos y en los casos de prueba.

## Cambiar la skill

1. Edita el archivo que corresponda dentro de `skills/lenguaje-claro`.
2. Si cambias el revisor o el vocabulario, añade una prueba en `tests/test_revisar.py`. Si cambias el cotejo, añádela en `tests/test_comparar.py`.
3. Ejecuta los dos archivos de pruebas.
4. Pasa el revisor a los documentos que hayas tocado.
5. Si cambias una regla de estilo, repite los casos de `evals` con dos o más modelos.
6. Abre una pull request y explica qué cambia en los textos.

## Casos de prueba

Cada carpeta de `evals` contiene un encargo (`prompt.md`) y los criterios para valorarlo (`graders`). Con Claude Code puedes ejecutarlos todos con `claude plugin eval .`. Con otro agente, dale el encargo y compara el texto con los criterios.
