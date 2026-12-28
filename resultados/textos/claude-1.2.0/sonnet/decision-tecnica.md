# ADR-007: miniaturas de las portadas

## Resumen

Hemos decidido generar las miniaturas de las portadas una sola vez, al subir cada portada, en lugar de generarlas en cada petición. Hoy la ficha tarda 3,8 segundos de media y el servidor se cayó dos veces en noviembre. En una prueba en preproducción con 5000 portadas, la ficha bajó a 0,6 segundos de media. El proceso inicial para las portadas que ya existen todavía no tiene fecha.

## Las miniaturas se generan al subir la portada

Ahora `CoverService.resize()` genera las miniaturas al vuelo en cada petición. Con el cambio, el job `CoverThumbnailJob` las generará al subir la portada y las guardará en el bucket `covers-thumbs`. Habrá dos tamaños: 160 px y 480 px.

Las portadas de más de 20 MB son una excepción: no se procesan y van a revisión manual.

| Opción | Tiempo medio de la ficha | Coste | Inconveniente | Decisión |
| --- | --- | --- | --- | --- |
| Generar en cada petición (situación actual) | 3,8 segundos | Sin datos | El servidor se cayó dos veces en noviembre | Se sustituye |
| Generar al subir la portada | 0,6 segundos (prueba en preproducción) | Sin datos | Ocupará unos 14 GB más | Elegida |
| Red de distribución de contenidos (CDN) con redimensionado | Sin datos | 240 € al mes | Su coste | Descartada |
| Redimensionar en el navegador | Sin datos | Sin datos | Los móviles viejos se bajan la imagen entera | Descartada |

Descartamos la CDN por su coste, y redimensionar en el navegador porque los móviles viejos se bajan la imagen entera.

## Riesgos y dudas

- Si se cambia una portada y el job falla, se queda la miniatura vieja. Todavía no hay una alerta para este fallo.
- El proceso inicial para las 212 000 portadas que ya existen durará unas 9 horas. Creemos que es mejor lanzarlo de noche, pero no hay fecha.

## Siguientes pasos

1. **Marcos:** poner la alerta del fallo del job antes del proceso inicial.
2. **[falta: quién]:** lanzar el proceso inicial para las 212 000 portadas, después de poner la alerta, [falta: fecha].

## Más información

- Proyecto: catálogo de la biblioteca municipal
- Registro de decisión de arquitectura (ADR): 007, versión 1.0
- Estado: aprobado
- Autora: Irene Salas
