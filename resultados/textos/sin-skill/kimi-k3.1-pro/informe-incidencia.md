# Actualización: corrección de la exportación a CSV

He corregido el fallo que hacía que la exportación a CSV de ficheros de más de 50 MB terminara en un *timeout* de 30 segundos en el *gateway*.

La causa era que el endpoint `/export` generaba el fichero completo en memoria antes de responder. Ahora el fichero se envía por *streaming*. El cambio está en `src/export/handler.ts`.

## Validación

- Los **128 tests** han pasado correctamente (**128/128**).
- En *staging* he probado la exportación de un fichero de **210 MB**: ha tardado **41 segundos** y no se ha producido ningún *timeout*.
- **Todavía no se ha probado en producción.**

## Pendientes

- Es posible que el informe PDF tenga el mismo problema; **no lo he revisado**.
- Necesitamos que alguien apruebe el **PR #482 antes del jueves 12 de marzo**, día de la *release*.
