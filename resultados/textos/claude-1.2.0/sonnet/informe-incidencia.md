He corregido el error que hacía fallar la exportación a CSV con archivos de más de 50 MB.

La causa era que el endpoint `/export` generaba todo el archivo en memoria antes de responder, y el gateway cortaba la petición a los 30 segundos. Ahora el archivo se envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. En preproducción, un archivo de 210 MB tarda 41 segundos y no se agota el tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema, pero no lo he mirado.

Necesito que alguien apruebe la pull request #482 antes del **jueves 12 de marzo**, que es el día de la publicación de la versión.
