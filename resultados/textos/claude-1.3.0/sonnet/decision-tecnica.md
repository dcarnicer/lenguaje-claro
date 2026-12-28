# ADR-007: miniaturas de las portadas del catálogo

- **Versión:** 1.0
- **Estado:** aprobado
- **Ámbito:** catálogo de la biblioteca municipal
- **Autora:** Irene Salas

## Resumen

Las miniaturas de las portadas se generarán una sola vez, al subir cada portada, y se guardarán en dos tamaños. Hoy se generan en cada petición, la ficha tarda 3,8 segundos de media y el servidor se cayó dos veces en noviembre. En una prueba en preproducción con 5000 portadas, la ficha tardó 0,6 segundos de media. Antes de generar las miniaturas de las portadas existentes, Marcos debe poner una alerta para los fallos.

## Contexto

La función de redimensionado (`CoverService.resize()`) genera las miniaturas al vuelo en cada petición. La ficha tarda 3,8 segundos de media y el servidor se cayó dos veces en noviembre.

## Decisión

Una tarea en segundo plano (`CoverThumbnailJob`) genera las miniaturas una sola vez, cuando se sube la portada. Así no hay que redimensionar la imagen en cada petición. Las portadas de más de 20 MB no se procesan y van a revisión manual.

Las miniaturas se guardan en el bucket `covers-thumbs` en dos tamaños: 160 px y 480 px.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| CDN con redimensionado | Cuesta 240 € al mes. |
| Redimensionar en el navegador | Los móviles viejos se bajan la imagen entera. |

## Consecuencias

- Hay que lanzar un proceso inicial para las 212 000 portadas que ya existen, que tardará unas 9 horas.
- Las miniaturas ocuparán unos 14 GB más.
- Las portadas de más de 20 MB necesitan revisión manual.

## Riesgos y dudas

- Falta una alerta: si se cambia una portada y la tarea falla, se queda la miniatura vieja.
- No está confirmado que el proceso inicial se lance de noche, aunque creemos que es mejor.
- Falta la fecha del proceso inicial.

## Siguientes pasos

1. **Marcos:** poner la alerta antes del proceso inicial.
2. **[falta: quién]:** lanzar el proceso inicial después de poner la alerta, [falta: fecha].
