He corregido el error que hacía fallar la exportación a CSV con archivos de más de 50 MB. El endpoint `/export` generaba todo el archivo en memoria antes de responder. Por eso se agotaba el tiempo de espera del gateway, que es de 30 segundos. Ahora el endpoint manda el archivo por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. También lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no se agota el tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema. No lo he mirado.

Necesito que alguien apruebe la pull request #482 antes del **jueves 12 de marzo**, que es el día en que se publica la versión.
