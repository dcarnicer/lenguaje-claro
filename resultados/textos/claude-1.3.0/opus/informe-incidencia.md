He corregido el error que hacía fallar la exportación a CSV con archivos de más de 50 MB.

El endpoint de exportación (`/export`) generaba todo el archivo en memoria antes de responder, así que el gateway cortaba la petición a los 30 segundos. Ahora el archivo se envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. También lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y el gateway no corta la petición. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema, pero no lo he mirado.

Necesito que alguien apruebe la pull request #482 antes del **jueves 12 de marzo**, porque ese día se publica la versión.
