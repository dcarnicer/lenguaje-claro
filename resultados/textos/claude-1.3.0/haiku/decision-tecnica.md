# ADR-007: miniaturas de las portadas del catálogo

Versión: 1.0

Estado: aprobado

Ámbito: catálogo de la biblioteca municipal

Autora: Irene Salas

## Resumen

Las miniaturas de las portadas se generan una sola vez, al subir cada portada, y no en cada petición. Así se resuelven la lentitud de la ficha y las caídas del servidor. En preproducción, con 5000 portadas, la ficha tarda 0,6 segundos de media, frente a los 3,8 segundos actuales. Antes de aplicarlo al catálogo completo hay que poner una alerta y lanzar el proceso inicial, que todavía no tiene fecha.

## Contexto

Ahora las miniaturas se generan al vuelo en cada petición, con `CoverService.resize()`. La ficha tarda 3,8 segundos de media, y en noviembre el servidor se cayó dos veces.

## Decisión

Las miniaturas, de 160 px y 480 px, se generan una sola vez al subir la portada, con la tarea de miniaturas (`CoverThumbnailJob`). Se guardan en el bucket `covers-thumbs`, y así la ficha no tiene que generarlas en cada petición. No vale para las portadas de más de 20 MB, que no se procesan y pasan a revisión manual.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| CDN con redimensionado | Cuesta 240 € al mes. |
| Redimensionar en el navegador | Los móviles antiguos descargan la imagen entera. |

## Consecuencias

- Ocupará unos 14 GB más de almacenamiento.
- Hay que lanzar el proceso inicial para las 212 000 portadas que ya existen, y tarda unas 9 horas.
- Creemos que es mejor lanzarlo de noche.

## Riesgos y dudas

- Falta una alerta: si se cambia una portada y la tarea falla, se queda la miniatura vieja.
- Falta la fecha del proceso inicial.

## Siguientes pasos

1. **Marcos:** poner la alerta antes del proceso inicial.
2. **[falta: quién]:** tras la alerta, lanzar el proceso inicial para las 212 000 portadas, [falta: fecha].
