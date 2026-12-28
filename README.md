# Lenguaje claro en español de España

[![Pruebas](https://github.com/dcarnicer/lenguaje-claro/actions/workflows/pruebas.yml/badge.svg)](https://github.com/dcarnicer/lenguaje-claro/actions/workflows/pruebas.yml) [![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-blue.svg)](LICENSE)

Una skill para que los agentes de IA escriban en español claro y con el mismo estilo, sea cual sea el modelo. Sigue los principios de la UNE-ISO 24495-1:2024, la norma española de lenguaje claro.

Parte de la definición del [Real Decreto 707/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-18509), que recomienda esa norma:

> Comunicación que prioriza a las personas lectoras y considera lo que quieren y necesitan saber; el nivel de interés, su experiencia y alfabetización; y el contexto en el que utilizarán el documento. Garantiza que las personas lectoras puedan encontrar lo que necesitan, comprenderlo y utilizarlo.

*An Agent Skill for consistent plain-language writing in European Spanish, based on the principles of ISO 24495-1.*

## El problema

Pide el mismo texto a tres modelos y tendrás tres estilos. Así cuentan las pruebas de un mismo arreglo, a partir de las mismas notas:

| Modelo | Sin la skill | Con la skill |
| --- | --- | --- |
| DeepSeek | «Pasan todos los tests: 128/128. Probado en staging con un fichero de 210 MB: tarda 41 s y termina sin timeout.» | «Las 128 pruebas pasan. Lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no se agota el tiempo de espera.» |
| Kimi | «Los **128 tests** han pasado correctamente (**128/128**). En *staging* he probado la exportación de un fichero de **210 MB**: ha tardado **41 segundos** y no se ha producido ningún *timeout*.» | «Las 128 pruebas pasan. Lo he probado en preproducción con un archivo de 210 MB: ha tardado 41 segundos y no se ha agotado el tiempo de espera.» |
| Gemini | «Pasan todos los tests (128/128). En **staging** lo he probado con un fichero de 210 MB y completa la descarga en 41 segundos sin cortar por timeout.» | «Las 128 pruebas pasan. También lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no agota el tiempo de espera.» |

## Antes y después

### Un mensaje al terminar un trabajo

**Antes:**

> ¡Perfecto! He llevado a cabo una revisión exhaustiva del módulo de autenticación y he podido identificar el problema 🎉. Básicamente, el token expiraba antes de tiempo, provocando que los usuarios fueran desconectados. He procedido a corregirlo en `auth.ts` y los tests pasan correctamente (42/42). Cabe destacar que no he podido probarlo en producción. ¡No dudes en decirme si necesitas algo más!

**Después:**

> He corregido el error que cerraba la sesión de los usuarios. El token caducaba antes de tiempo. El cambio está en `auth.ts`.
>
> Las 42 pruebas pasan. No lo he probado en producción.

### Un aviso administrativo

**Antes:**

> Por la presente se le comunica que, habiéndose detectado la falta de aportación del documento acreditativo de su domicilio, deberá proceder a la subsanación de dicha deficiencia en el plazo de 10 días hábiles a contar desde el siguiente al de la recepción de la presente, con la advertencia de que, en caso de no hacerlo, se procederá al archivo de su solicitud.

**Después:**

> Asunto: Aporte su justificante de domicilio en 10 días hábiles
>
> Falta el justificante de domicilio en su solicitud. Debe aportarlo en un plazo de **10 días hábiles** (no cuentan los sábados, los domingos ni los festivos). El plazo empieza el día siguiente al que reciba este aviso.
>
> Si no lo aporta en ese plazo, archivaremos su solicitud.

Hay más parejas en [ejemplos.md](skills/lenguaje-claro/references/ejemplos.md).

## Instalar

### Claude Code

Escribe esta línea en una sesión:

```text
/plugin install lenguaje-claro --marketplace dcarnicer/lenguaje-claro
```

Si tu versión no la admite, usa estas dos en la terminal:

```text
claude plugin marketplace add dcarnicer/lenguaje-claro
claude plugin install lenguaje-claro@lenguaje-claro
```

### opencode y otros agentes

Copia la carpeta `skills/lenguaje-claro` en la carpeta de skills de tu agente. En opencode es `~/.config/opencode/skills/`.

## Usar

Pide un texto en español o pega uno que quieras mejorar:

- «Escribe el correo para avisar del corte del sábado con estos datos».
- «Reescribe este aviso para que lo entienda cualquiera».
- «Quita la jerga de este informe».

### Tener el estilo siempre activo

Un agente carga la skill solo cuando cree que hace falta. Si quieres el mismo estilo en todas las respuestas, activa la versión corta de las reglas:

- **En Claude Code:** instala el plugin y añade `"outputStyle": "lenguaje-claro:Lenguaje claro"` a `~/.claude/settings.json`. También puedes elegirlo en `/config`, en el apartado `Output style`.
- **En opencode y otros agentes:** copia el texto de [`output-styles/lenguaje-claro.md`](output-styles/lenguaje-claro.md), sin la cabecera, en `AGENTS.md` o en el archivo de instrucciones de tu agente.

La versión corta ocupa unas 400 palabras. Para documentos, correos y avisos, remite a la skill completa.

## Cómo consigue un estilo estable

- **Decisiones cerradas:** donde el español admite varias opciones, [SKILL.md](skills/lenguaje-claro/SKILL.md) elige una. Por ejemplo, «30 segundos» y nunca «30 s».
- **Estructuras fijas:** cada tipo de texto tiene sus apartados y su orden. Hay ocho: informe de trabajo, procedimiento, informe, resumen de reunión, correo, aviso, condiciones y decisión técnica.
- **Casos especiales:** reglas propias para las malas noticias, los textos con varios públicos, los datos secundarios y los documentos que ya tienen apartados.
- **Un revisor automático:** [revisar.py](skills/lenguaje-claro/scripts/revisar.py) aplica las mismas reglas a todos los textos, los escriba quien los escriba.
- **Un cotejo con el original:** [comparar.py](skills/lenguaje-claro/scripts/comparar.py) busca los datos que se han perdido al reescribir y avisa de las condiciones y las dudas que no encuentra.

Los dos programas necesitan Python 3.10 o posterior y ninguna biblioteca más.

### Revisar el estilo

```text
$ python skills/lenguaje-claro/scripts/revisar.py texto.md
   1  error  burocratismos: llevado a cabo  ->  usa: el verbo de la acción, o «hacer»
   1  error  muletillas: Cabe destacar  ->  usa: el dato, sin anunciarlo
   1  error  unidades: 30s  ->  escribe el tiempo en palabra: 30 segundos
```

Si encuentra errores, termina con el código 1. Así puedes usarlo en una integración continua.

### Comprobar que no se pierde nada

Al simplificar, los modelos a veces cambian una cifra o convierten una duda en una afirmación. El cotejo compara los dos textos y reconoce el mismo dato escrito de otra forma, como «14.500€» y «14 500 €»:

```text
$ python skills/lenguaje-claro/scripts/comparar.py original.md reescrito.md
error  fecha perdida: 5 de marzo  ->  recupera la fecha
error  número perdido: 2000  ->  recupera la cifra; no la cambies por «varios» o «muchos»
aviso  duda perdida: Puede que falle.  ->  comprueba que el texto nuevo dice lo mismo
```

En una prueba con 129 cifras cambiadas a propósito, detectó 126. No detecta un cambio de sentido: si el texto nuevo usa los mismos datos para decir otra cosa, hay que leerlo.

## Resultados

Con la skill, los textos de DeepSeek, Kimi y Gemini se parecen más entre sí en los siete encargos de prueba. La tabla mide la similitud media entre modelos, de 0 (nada en común) a 1 (idénticos):

| Encargo | Sin la skill | Con la skill |
| --- | --- | --- |
| Resumen de reunión | 0,65 | 0,66 |
| Aviso administrativo | 0,55 | 0,78 |
| Correo a clientes | 0,56 | 0,71 |
| Informe de una incidencia | 0,58 | 0,82 |
| Comparativa de proveedores | 0,24 | 0,37 |
| Política de teletrabajo | 0,45 | 0,58 |
| Procedimiento técnico | 0,54 | 0,85 |
| **Media** | 0,51 | 0,68 |

La mejora es desigual: casi no se nota en el resumen de reunión y es grande en el procedimiento técnico. Hay una sola ejecución por modelo, y parte de las reglas se ajustó con estos mismos encargos.

La tabla corresponde a la versión 1.0.0. La 1.1.0 se ha comparado con ella en nueve encargos y con tres modelos de Claude: la similitud media sube de 0,67 a 0,72. Mejora en ocho encargos y empeora en uno, el aviso administrativo. La 1.2.0 no cambia esa media: mejora cómo se dan las malas noticias y dónde van los datos secundarios.

La 1.3.0 sube la media de 0,63 a 0,72 en 17 encargos. Mejora sobre todo en los informes que comparan opciones y en los avisos con varios públicos; en los demás textos que ya se probaban, apenas cambia. En una comparación a ciegas con dos borradores de la 1.3.0, un agente entendió mejor los textos nuevos en 18 de 24 parejas. En los informes, la prosa empata con la de la 1.2.0.

La 1.4.0 se ha comparado con la 1.2.0 y la 1.3.0 en ocho encargos nuevos. Tres jueces, que también son modelos, ordenaron los textos sin saber de qué versión eran. La 1.4.0 quedó primera en 14 de los 24 grupos; la 1.2.0, en 7, y la 1.3.0, en 3.

La 1.4.0 se entiende mejor que las otras dos. En prosa y en fidelidad, la ventaja sobre la 1.2.0 puede ser casualidad. La similitud media es de 0,59, frente a 0,54 con la 1.2.0 y 0,57 con la 1.3.0.

En [resultados](resultados/README.md) están el método, los límites y todos los textos.

## Adaptar la skill a tu organización

Edita [vocabulario.md](skills/lenguaje-claro/references/vocabulario.md). El modelo y el revisor leen la misma tabla, así que solo hay que cambiarla una vez:

- **Palabras:** añade una fila con lo que se evita, lo que se usa y el nivel (`error` o `aviso`).
- **Nombres de productos:** añádelos a «Nombres protegidos» para que el revisor no los marque.
- **Términos jurídicos:** añade tu explicación a «Explicaciones fijas». Pide antes a tu equipo jurídico que la valide.

## Derechos y límites

- **Proyecto independiente:** no tiene relación con ISO, UNE, AENOR, la RAE ni la ASALE.
- **Sin texto de la norma:** la norma tiene derechos de autor y se vende en [AENOR](https://tienda.aenor.com/p/norma-une-iso-24495-1-2024-n0072523), que prohíbe usarla en sistemas de IA. La skill explica los principios con palabras propias. Desde la versión 1.2.0, está contrastada con un resumen privado de la norma, que no se publica.
- **Sin texto de la guía de la RAE:** la *Guía panhispánica de lenguaje claro y accesible* también tiene los derechos reservados. Aquí solo se citan sus páginas.
- **No garantiza que el contenido sea correcto:** el cotejo encuentra datos perdidos, pero no un cambio de sentido. Compara siempre el texto con el original.
- **No certifica nada:** no digas que un texto «cumple la norma» por haber usado esta skill. La norma pide evaluar los documentos con lectores reales. La guía [prueba.md](skills/lenguaje-claro/references/prueba.md) explica cómo hacerlo.
- **No sirve para todo:** no cubre textos literarios, lectura fácil ni otras variantes del español.

En [norma.md](skills/lenguaje-claro/references/norma.md) puedes ver qué parte de la norma cubre cada regla, qué fuentes se han consultado y cómo trabajan otros proyectos. También indica qué reglas se apoyan en el Real Decreto 707/2026 y qué documentos exigen lectura fácil.

## Colaborar

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Los cambios de cada versión están en [CHANGELOG.md](CHANGELOG.md).

## Licencia

[MIT](LICENSE). Puedes usar, cambiar y distribuir la skill, también en proyectos comerciales, si conservas el aviso de licencia.
