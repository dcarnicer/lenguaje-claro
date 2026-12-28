# Resultados

Hay cinco pruebas de escritura. La primera compara los textos con la skill y sin ella. Las otras cuatro comparan versiones de la skill. Al final hay otra prueba, la del cotejo.

## Con la skill y sin ella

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

### Qué mide cada columna

- **Similitud:** compara las palabras de dos textos y su orden. Va de 0 (nada en común) a 1 (idénticos). La tabla da la media de todas las parejas de modelos.
- **Errores:** media de errores por texto que encuentra el revisor de la skill.

### Cómo se ha hecho

- **Modelos:** DeepSeek v4.1 Flash, Kimi K3.1 Pro y Gemini 4 Argon, ejecutados con opencode el 28 de diciembre de 2026.
- **Encargos:** siete de los que hay en la carpeta [evals](../evals). En todos, los nombres, las empresas y las cifras son inventados, y cualquier parecido con una empresa real es casual.
- **Con skill:** el modelo lee la versión 1.0.0 de la skill y puede pasar el revisor. Después de la prueba solo ha cambiado un detalle del revisor: ya no confunde las imágenes de Markdown con exclamaciones.
- **Sin skill:** el modelo recibe el mismo encargo y la instrucción de no usar skills.

Los textos completos están en la carpeta [textos](textos). Para repetir el cálculo, ejecuta `python resultados/similitud.py`.

## La versión 1.1.0 frente a la 1.0.0

Tres modelos de Claude (Haiku, Sonnet y Opus) han escrito los mismos encargos con cada versión:

| Encargo | Similitud con la 1.0.0 | Similitud con la 1.1.0 |
| --- | --- | --- |
| acta-reunion | 0,77 | 0,87 |
| acta-vecinos | 0,71 | 0,75 |
| aviso-administrativo | 0,80 | 0,75 |
| correo-corte | 0,73 | 0,79 |
| informe-incidencia | 0,77 | 0,81 |
| informe-proveedores | 0,42 | 0,57 |
| informe-vehiculos | 0,43 | 0,46 |
| politica-teletrabajo | 0,60 | 0,64 |
| procedimiento-tecnico | 0,78 | 0,79 |
| **Media** | 0,67 | 0,72 |

- **Lo que mejora:** ocho de los nueve encargos, sobre todo la comparativa de proveedores y el resumen de reunión.
- **Lo que empeora:** el aviso administrativo. El original usa «aportar» y «presentar» para lo mismo, y los modelos siguen sin elegir igual.
- **Lo que sigue flojo:** los informes que comparan opciones. Cada modelo elige qué datos destaca.
- **Errores y datos:** ningún texto tiene errores del revisor ni datos perdidos según el cotejo, con ninguna de las dos versiones.

Los encargos `acta-vecinos` e `informe-vehiculos` son nuevos. Se escribieron después de los primeros cambios, para probar la skill con textos que no la habían inspirado. Mejoran menos que los demás: 0,04 y 0,03.

Entre las dos versiones hubo una intermedia, con una media de 0,73. La diferencia con la final está dentro de lo que cambia de una ejecución a otra. Después de medir se aclararon cuatro detalles: las listas cortas, la negrita, la situación actual en las tablas y qué es una decisión pendiente. También se añadió la definición legal de lenguaje claro. Esos cambios se midieron después, en la prueba siguiente.

Para repetir el cálculo, ejecuta `python resultados/similitud.py claude-1.0.0 claude-1.1.0`.

## La versión 1.2.0 frente a la 1.1.0

Los mismos tres modelos escribieron once encargos con la 1.1.0, tal como se publicó, y con la 1.2.0. Los encargos `denegacion-ayuda` y `obras-oficina` son nuevos y prueban las reglas nuevas.

| Encargo | Similitud con la 1.1.0 | Similitud con la 1.2.0 |
| --- | --- | --- |
| acta-reunion | 0,88 | 0,87 |
| acta-vecinos | 0,78 | 0,83 |
| aviso-administrativo | 0,68 | 0,76 |
| correo-corte | 0,75 | 0,74 |
| denegacion-ayuda | 0,53 | 0,69 |
| informe-incidencia | 0,83 | 0,81 |
| informe-proveedores | 0,60 | 0,58 |
| informe-vehiculos | 0,43 | 0,42 |
| obras-oficina | 0,68 | 0,55 |
| politica-teletrabajo | 0,66 | 0,65 |
| procedimiento-tecnico | 0,81 | 0,80 |
| **Media** | 0,69 | 0,70 |

**La similitud no ha mejorado.** Una diferencia de 0,01 está dentro de lo que cambia de una ejecución a otra. La versión nueva cambia el contenido de los textos, no lo que se parecen:

- **Malas noticias:** con la 1.1.0, los tres modelos escriben «no aportó en plazo el certificado». Con la 1.2.0, ninguno culpa al lector.
- **Datos secundarios:** con la 1.1.0, Haiku y Sonnet ponen los antecedentes de la convocatoria antes que las opciones del lector. Con la 1.2.0, los tres modelos los dejan para el final.
- **Lo que empeora:** `obras-oficina`. Cada modelo reparte de una forma los datos que valen para todos.
- **Errores y datos:** ningún texto tenía errores del revisor ni datos perdidos según el cotejo. Desde la 1.3.0, el vocabulario incluye «parking» y «welcome pack», y el revisor marca esas palabras en `obras-oficina`.

Una versión intermedia perdió una fecha: Haiku calculó el plazo y borró el día del que salía. Por eso se añadió la regla de conservar los datos de partida. Después de medir se añadieron otras dos: los datos que solo sirven a un grupo van en su párrafo, y las ambigüedades se señalan al final. El efecto de estas dos no se ha medido.

Para repetir el cálculo, ejecuta `python resultados/similitud.py claude-1.1.0-publicada claude-1.2.0`.

## La versión 1.3.0 frente a la 1.2.0

Los mismos tres modelos escribieron 17 encargos con cada versión. Seis son nuevos: `aviso-consulta`, `aviso-piscina`, `decision-tecnica`, `informe-citas`, `informe-comedor` e `informe-limpieza`.

| Encargo | Similitud con la 1.2.0 | Similitud con la 1.3.0 |
| --- | --- | --- |
| acta-reunion | 0,87 | 0,89 |
| acta-vecinos | 0,83 | 0,81 |
| aviso-administrativo | 0,76 | 0,80 |
| aviso-consulta | 0,51 | 0,65 |
| aviso-piscina | 0,51 | 0,76 |
| correo-corte | 0,74 | 0,74 |
| decision-tecnica | 0,50 | 0,63 |
| denegacion-ayuda | 0,69 | 0,66 |
| informe-citas | 0,60 | 0,76 |
| informe-comedor | 0,42 | 0,65 |
| informe-incidencia | 0,81 | 0,80 |
| informe-limpieza | 0,42 | 0,62 |
| informe-proveedores | 0,58 | 0,72 |
| informe-vehiculos | 0,42 | 0,66 |
| obras-oficina | 0,55 | 0,80 |
| politica-teletrabajo | 0,65 | 0,66 |
| procedimiento-tecnico | 0,80 | 0,73 |
| **Media** | 0,63 | 0,72 |

- **Lo que mejora:** los informes que comparan opciones y los textos con varios públicos. Los cinco informes pasan de 0,49 a 0,68 de media. Los tres textos con varios públicos, de 0,52 a 0,74.
- **Lo que no cambia:** la media de los otros ocho encargos que ya existían es 0,77 con la 1.2.0 y 0,76 con la 1.3.0. El que más baja es `procedimiento-tecnico`.
- **Un encargo sin ajustes:** `decision-tecnica` se escribió cuando las reglas ya estaban cerradas. Sube de 0,50 a 0,63.
- **Errores y datos:** ningún texto de la 1.3.0 tiene errores del revisor ni datos perdidos según el cotejo.

Los textos de `aviso-consulta`, `decision-tecnica`, `informe-comedor` e `informe-limpieza` usan la 1.2.0 tal como se publicó. Los demás usan la copia de la prueba anterior, a la que le faltan dos reglas pequeñas.

### Una comparación a ciegas

La similitud no dice si un texto se entiende mejor. Por eso, un agente comparó por parejas textos de la 1.2.0 y de dos borradores de la 1.3.0, sin saber de qué versión era cada uno:

| Tipo de texto | Se entiende mejor (1.3.0 / 1.2.0) | Mejor prosa (1.3.0 / 1.2.0 / igual) | Más fiel (1.3.0 / 1.2.0 / igual) |
| --- | --- | --- | --- |
| Avisos y comunicación interna (9 parejas) | 8 / 1 | 6 / 3 / 0 | 3 / 2 / 4 |
| Informes comparativos (15 parejas) | 10 / 5 | 7 / 7 / 1 | 5 / 5 / 5 |

- **Los informes se entienden mejor, pero la prosa no mejora.** Repiten la misma cifra en el resumen, el título, la tabla y el texto.
- **Un borrador anterior era peor:** en 12 parejas de informes perdía en prosa por 3 a 9 y en fidelidad por 2 a 9. Pedía decir en qué caso convendría cada opción, y los modelos lo rellenaban con frases vacías. Esa regla se quitó.
- **En el informe del comedor,** que no se había usado para ajustar la skill, el agente entendió mejor la 1.2.0 en dos de las tres parejas.
- **Límites:** el agente no es un lector real. Después de esta comparación se hicieron tres retoques en las reglas de los informes, que solo se han medido en la tabla de similitud.

Para repetir el cálculo de la similitud, ejecuta `python resultados/similitud.py claude-1.2.0 claude-1.3.0`.

## La versión 1.4.0 frente a la 1.2.0 y la 1.3.0

La 1.4.0 parte de la 1.2.0. Los mismos tres modelos escribieron ocho encargos nuevos con cada versión: 72 textos. Ninguno de esos encargos se usó para ajustar la skill.

### Qué textos son mejores

Tres jueces ordenaron los tres textos de cada modelo y encargo, sin saber de qué versión era cada uno. Hay 24 grupos. La tabla da el puesto medio: 1 es el mejor y 3, el peor.

| Pregunta | 1.2.0 | 1.3.0 | 1.4.0 |
| --- | --- | --- | --- |
| Qué texto se entiende mejor | 2,25 | 2,26 | 1,49 |
| Cuál tiene mejor prosa | 2,06 | 2,25 | 1,69 |
| Cuál es más fiel a las notas | 2,06 | 2,21 | 1,74 |

- **Se entiende mejor que las otras dos.** Una diferencia así saldría por azar en menos de 1 de cada 100 pruebas (p = 0,006 y p = 0,001).
- **En prosa y fidelidad, es probable que supere a la 1.3.0** (p = 0,03 y p = 0,05). Frente a la 1.2.0, la ventaja puede ser casualidad (p = 0,12 y p = 0,18).
- **Entre la 1.2.0 y la 1.3.0** no hay diferencias claras en ninguna de las tres preguntas.

### Qué datos se conservan

Otros agentes comprobaron, también a ciegas, diez datos en cada texto. La lista de datos se fijó antes de escribir los textos.

| Datos | 1.2.0 | 1.3.0 | 1.4.0 |
| --- | --- | --- | --- |
| Correctos, de 240 | 234 | 230 | 238 |
| Cambiados | 4 | 5 | 2 |
| Perdidos | 2 | 5 | 0 |
| Añadidos que no están en las notas | 10 | 20 | 11 |

### Cuánto se parecen los modelos

| Encargo | Similitud con la 1.2.0 | Similitud con la 1.3.0 | Similitud con la 1.4.0 |
| --- | --- | --- | --- |
| acta-coro | 0,40 | 0,52 | 0,60 |
| aviso-agua | 0,52 | 0,59 | 0,53 |
| correo-campamento | 0,51 | 0,61 | 0,57 |
| decision-sesiones | 0,55 | 0,63 | 0,66 |
| informe-furgoneta | 0,57 | 0,60 | 0,63 |
| procedimiento-proyector | 0,67 | 0,63 | 0,66 |
| reescritura-aparcamiento | 0,58 | 0,51 | 0,53 |
| reescritura-sala | 0,54 | 0,48 | 0,55 |
| **Media** | 0,54 | 0,57 | 0,59 |

Las medias son más bajas que en la prueba anterior porque los encargos son otros. La diferencia entre la 1.3.0 y la 1.4.0 es pequeña y puede cambiar de una ejecución a otra.

### Dónde mejora y dónde no

- **Lo que mejora:** el acta, el informe que compara opciones y las instrucciones del proyector.
- **Lo que empeora:** `reescritura-aparcamiento`. Los jueces ponen a la 1.4.0 en último lugar en las tres preguntas. Dos de sus tres textos explican peor la base legal.
- **Lo que sigue flojo:** `decision-sesiones`. Dos modelos presentan las tareas pendientes como si fueran requisitos para aplicar el cambio. Ya pasaba con la 1.3.0.
- **Errores:** ningún texto tiene errores del revisor ni datos perdidos según el cotejo automático.

### Cómo se ha hecho esta prueba

- **Jueces:** dos con Opus y uno con Sonnet. Cada juez son dos agentes, y cada agente leyó 12 grupos. Dos jueces ponen en el mismo orden entre el 71 % y el 92 % de las parejas de textos.
- **Límites:** los jueces no son lectores reales y son modelos de la misma familia que los que escriben. Los encargos los preparó quien ajustó la skill. Se hicieron nueve comparaciones sin corregir los valores de p, así que los que están cerca de 0,05 son dudosos.
- **Una prueba anterior:** comparó todas las versiones con un borrador distinto, que no se llegó a publicar. De ella salió la decisión de partir de la 1.2.0.

Para repetir el cálculo de la similitud, ejecuta `python resultados/similitud.py claude-1.2.0-prueba-5 claude-1.4.0` y `python resultados/similitud.py claude-1.3.0-prueba-5 claude-1.4.0`.

## La prueba del cotejo

Se cambiaron a propósito 129 cifras en los 21 textos escritos con la skill, de una en una. `comparar.py` detectó 126. Las tres que faltan son un «1» que el programa confunde con el artículo «una». En los 42 textos sin cambios no dio ningún error falso.

El programa se ajustó con estos mismos textos. En las 14 adaptaciones de LengClaro2023, que no se usaron para diseñarlo, señaló datos perdidos en dos. En una faltaban de verdad las cifras de una tabla. En la otra, faltaba un «tres» sin importancia.

## Límites

- El revisor no detecta errores de contenido. En el resumen de reunión, DeepSeek dice que «el retraso no es seguro», cuando lo que no es seguro es la nueva fecha. En la política de teletrabajo, expresa de forma confusa el límite del 50 %.
- También se probó GLM 5.4, pero el límite de uso de la cuenta se agotó antes de que terminara y sus textos no se incluyen. Ese corte afectó además a dos sesiones de Kimi y Gemini cuando ya habían guardado sus textos.
- En las pruebas entre versiones, cada agente escribió varios encargos en una misma sesión, así que un texto pudo influir en el siguiente.
- Hay una sola ejecución por modelo y condición. Otra ejecución daría cifras algo distintas.
- Parte de las reglas y del vocabulario se ajustó con estos mismos encargos, así que con otros textos el efecto puede ser menor.
- La similitud no mide la calidad: dos textos iguales pueden ser igual de malos. Los criterios de contenido están en `evals`.
- El revisor aplica las reglas de la propia skill, así que es normal que los textos escritos con ella tengan menos errores.
