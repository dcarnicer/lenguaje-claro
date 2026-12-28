# Resultados

Estas pruebas miden si varios modelos escriben de forma más parecida cuando usan la skill.

| Encargo | Similitud sin skill | Similitud con skill | Errores sin skill | Errores con skill |
| --- | --- | --- | --- | --- |
| acta-reunion | 0,65 | 0,66 | 3,0 | 0,0 |
| aviso-administrativo | 0,55 | 0,78 | 1,0 | 0,0 |
| correo-corte | 0,56 | 0,71 | 7,7 | 0,0 |
| informe-incidencia | 0,58 | 0,82 | 6,3 | 0,0 |
| informe-proveedores | 0,24 | 0,37 | 5,7 | 0,0 |
| politica-teletrabajo | 0,45 | 0,58 | 1,3 | 0,0 |
| procedimiento-tecnico | 0,54 | 0,85 | 0,0 | 0,0 |
| **Media** | 0,51 | 0,68 | 3,6 | 0,0 |

La similitud media sube de 0,51 a 0,68. Donde más mejora es en el procedimiento técnico (de 0,54 a 0,85), y donde menos, en el resumen de reunión (de 0,65 a 0,66).

## Qué mide cada columna

- **Similitud:** compara las palabras de dos textos y su orden. Va de 0 (nada en común) a 1 (idénticos). La tabla da la media de todas las parejas de modelos.
- **Errores:** media de errores por texto que encuentra el revisor de la skill.

## Cómo se ha hecho

- **Modelos:** DeepSeek v4.1 Flash, Kimi K3.1 Pro y Gemini 4 Argon, ejecutados con opencode el 28 de diciembre de 2026.
- **Encargos:** los siete de la carpeta [evals](../evals). Los nombres, las empresas y las cifras son inventados.
- **Con skill:** el modelo lee la skill y puede pasar el revisor. Después de la prueba solo ha cambiado un detalle del revisor: ya no confunde las imágenes de Markdown con exclamaciones.
- **Sin skill:** el modelo recibe el mismo encargo y la instrucción de no usar skills.

Los textos completos están en la carpeta [textos](textos). Para repetir el cálculo, ejecuta `python resultados/similitud.py`.

## Límites

- El revisor no detecta errores de contenido. En el resumen de reunión, DeepSeek dice que «el retraso no es seguro», cuando lo que no es seguro es la nueva fecha. En la política de teletrabajo, expresa de forma confusa el límite del 50 %.
- También se probó GLM 5.4, pero el límite de uso de la cuenta se agotó antes de que terminara y sus textos no se incluyen. Ese corte afectó además a dos sesiones de Kimi y Gemini cuando ya habían guardado sus textos.
- Hay una sola ejecución por modelo y condición. Otra ejecución daría cifras algo distintas.
- Parte de las reglas y del vocabulario se ajustó con estos mismos encargos, así que con otros textos el efecto puede ser menor.
- La similitud no mide la calidad: dos textos iguales pueden ser igual de malos. Los criterios de contenido están en `evals`.
- El revisor aplica las reglas de la propia skill, así que es normal que los textos escritos con ella tengan menos errores.
