He corregido la incidencia por la que la exportación a CSV fallaba con archivos de más de 50 MB. El endpoint `/export` generaba el archivo entero en memoria antes de responder, y el gateway tenía un límite de tiempo de 30 segundos. Ahora el archivo se envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. Lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no supera el límite de tiempo. No lo he probado en producción.

Riesgos y dudas: puede que el informe PDF tenga el mismo problema, y no lo he revisado.

Necesito que alguien apruebe la pull request #482 antes del jueves 12 de marzo, porque ese día sale la versión.
