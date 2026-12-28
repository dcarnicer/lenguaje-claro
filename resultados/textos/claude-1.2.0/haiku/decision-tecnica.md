# Generación de miniaturas de portadas

## Resumen

Hemos decidido generar las miniaturas una sola vez, al subir cada portada, porque ahora se generan en cada petición y la ficha tarda 3,8 segundos de media. En preproducción, con 5000 portadas, la ficha tarda 0,6 segundos de media. Las miniaturas se guardan en el bucket `covers-thumbs`, en dos tamaños.

## Problema actual

Ahora la miniatura se genera al vuelo, en cada petición, con `CoverService.resize()`. La ficha tarda 3,8 segundos de media, y el servidor se cayó dos veces en noviembre.

## Opciones consideradas

| Opción | Coste mensual | Tiempo medio de la ficha | Móviles antiguos |
| --- | --- | --- | --- |
| Situación actual: generar al vuelo en cada petición | Sin datos | 3,8 segundos | Sin datos |
| Red de distribución de contenidos (CDN) con redimensionado | 240 € | Sin datos | Sin datos |
| Redimensionar en el navegador | Sin datos | Sin datos | Descargan la imagen entera |
| Generar al subir la portada (elegida) | Sin datos | 0,6 segundos en preproducción | Sin datos |

Descartamos el CDN con redimensionado, porque cuesta 240 € al mes. También descartamos redimensionar en el navegador, porque los móviles antiguos descargan la imagen entera.

## Decisión

Las miniaturas se generan una sola vez, al subir la portada, con el job `CoverThumbnailJob`. Se guardan en el bucket `covers-thumbs` en dos tamaños: 160 px y 480 px.

Excepción: las portadas de más de 20 MB no se procesan. Van a revisión manual.

## Proceso inicial para las portadas existentes

Hay que lanzar el proceso inicial para las 212 000 portadas que ya existen. El proceso tarda unas 9 horas. Las miniaturas ocuparán unos 14 GB más. Creemos que es mejor hacerlo de noche.

## Riesgos y dudas

- Si se cambia una portada y el job falla, se queda la miniatura antigua. Todavía no hay alerta para este caso.
- No hay fecha para el proceso inicial.

## Siguientes pasos

1. **Marcos:** poner la alerta antes del proceso inicial.
2. **[falta: quién]:** lanzar el proceso inicial para las 212 000 portadas, [falta: fecha].

## Más información

- Registro de decisión técnica (ADR-007), versión 1.0, aprobado.
- Autora: Irene Salas.
- Sistema: catálogo de la biblioteca municipal.
