He corregido el error que hacía fallar la exportación a CSV de archivos de más de 50 MB. La causa es que el endpoint `/export` generaba todo el archivo en memoria antes de responder, y el gateway agotaba el tiempo de espera a los 30 segundos. Ahora el archivo se envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. En preproducción, un archivo de 210 MB tarda 41 segundos y no da error de tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema. No lo he revisado.

Hace falta que alguien apruebe la pull request #482 antes del jueves 12 de marzo, que es el día de publicación de la versión.
