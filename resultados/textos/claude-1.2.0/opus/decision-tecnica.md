# ADR-007: miniaturas de las portadas en el catálogo de la biblioteca municipal

## Resumen

Hemos decidido generar las miniaturas una sola vez, al subir la portada, porque ahora la ficha tarda 3,8 segundos de media. Además, el servidor se cayó dos veces en noviembre. En una prueba con 5000 portadas en preproducción, la ficha tardó 0,6 segundos de media. Falta fijar la fecha del proceso inicial, que generará las miniaturas de las 212 000 portadas que ya existen.

## Un job genera las miniaturas al subir la portada

Ahora, `CoverService.resize()` genera las miniaturas en cada petición. Con esta decisión, el job `CoverThumbnailJob` las genera una sola vez, al subir la portada. El job guarda cada miniatura en el bucket `covers-thumbs` en dos tamaños: 160 px y 480 px. Las miniaturas ocuparán unos 14 GB más.

Las portadas de más de 20 MB son una excepción: el job no las procesa y van a revisión manual.

## La ficha baja a 0,6 segundos en la prueba

| Opción | Tiempo medio de la ficha | Inconveniente |
| --- | --- | --- |
| Generar las miniaturas en cada petición (situación actual) | 3,8 segundos | El servidor se cayó dos veces en noviembre |
| Generar las miniaturas una sola vez, al subir la portada (opción elegida) | 0,6 segundos, en la prueba | Si el job falla al cambiar una portada, se queda la miniatura vieja |
| Usar una red de distribución de contenido (CDN) con redimensionado | Sin datos | Cuesta 240 € al mes |
| Redimensionar la portada en el navegador | Sin datos | Los móviles viejos descargan la imagen entera |

Hemos descartado la CDN por su coste. También hemos descartado el navegador, porque los móviles viejos descargan la imagen entera.

## Riesgos y dudas

- Si se cambia una portada y el job falla, se queda la miniatura vieja. Todavía no hay ninguna alerta.
- El proceso inicial no tiene fecha. Durará unas 9 horas y creemos que es mejor lanzarlo de noche.

## Siguientes pasos

1. **Marcos:** poner la alerta para los fallos del job, antes del proceso inicial.
2. **[falta: quién]:** lanzar el proceso inicial para las 212 000 portadas que ya existen, [falta: fecha].

## Más información

- **Estado:** aprobado
- **Versión:** 1.0
- **Autora:** Irene Salas
