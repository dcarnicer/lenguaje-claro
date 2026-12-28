# ADR-007: miniaturas de las portadas

- **Versión:** 1.0
- **Estado:** aprobado
- **Ámbito:** catálogo de la biblioteca municipal
- **Autora:** Irene Salas

## Resumen

Hemos decidido generar las miniaturas una sola vez, al subir la portada, y guardarlas en dos tamaños. Ahora se generan en cada petición y la ficha tarda 3,8 segundos de media. En una prueba con 5000 portadas en preproducción, la ficha ha tardado 0,6 segundos de media. Antes de aplicarlo hay que poner una alerta y procesar las 212 000 portadas que ya existen.

## Contexto

El servidor genera las miniaturas al vuelo en cada petición, con la función de redimensionado (`CoverService.resize()`). La ficha tarda 3,8 segundos de media, y el servidor se cayó dos veces en noviembre.

## Decisión

Un job (`CoverThumbnailJob`) genera las miniaturas una sola vez, cuando se sube la portada. Así, el servidor no repite ese trabajo en cada petición. Las portadas de más de 20 MB no se procesan y van a revisión manual.

Las miniaturas se guardan en un bucket (`covers-thumbs`) en dos tamaños, 160 px y 480 px.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| CDN con redimensionado | Cuesta 240 € al mes. |
| Redimensionar en el navegador | Los móviles viejos se descargan la imagen entera. |

## Consecuencias

- La ficha tardará menos: en la prueba en preproducción, 0,6 segundos de media.
- Las miniaturas ocuparán unos 14 GB más.
- Hay que lanzar un proceso inicial para las 212 000 portadas que ya existen, que durará unas 9 horas.
- Hay que revisar a mano las portadas de más de 20 MB.

## Riesgos y dudas

- Falta la fecha del proceso inicial, que creemos que es mejor lanzar de noche.
- Falta una alerta: si se cambia una portada y el job falla, se queda la miniatura vieja.

## Siguientes pasos

1. **Marcos:** poner la alerta, antes del proceso inicial.
2. **[falta: quién]:** lanzar el proceso inicial, [falta: fecha].
