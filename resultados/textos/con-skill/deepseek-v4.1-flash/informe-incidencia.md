He corregido el error que hacía fallar la exportación a CSV con archivos de más de 50 MB. El gateway agotaba el tiempo de espera de 30 segundos. La causa era que el endpoint `/export` generaba todo el archivo en memoria antes de responder. Ahora lo envía por streaming, y el cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. Lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no se agota el tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema. No lo he revisado.

Para la versión, necesito que [falta: quién debe aprobar] apruebe la pull request #482 **antes del jueves 12 de marzo**.
