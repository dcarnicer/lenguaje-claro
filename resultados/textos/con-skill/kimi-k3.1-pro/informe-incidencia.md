He corregido la incidencia que impedía exportar a CSV archivos de más de 50 MB. El gateway agotaba el tiempo de espera a los 30 segundos porque `/export` generaba todo el archivo en memoria antes de responder. Ahora el archivo se envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. Lo he probado en preproducción con un archivo de 210 MB: ha tardado 41 segundos y no se ha agotado el tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema; no lo he comprobado.

Necesito que alguien del equipo apruebe la pull request #482 **antes del jueves 12 de marzo**. Ese día se publica la versión.
