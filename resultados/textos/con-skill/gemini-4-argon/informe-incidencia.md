He corregido el error por el que la exportación a CSV fallaba con archivos de más de 50 MB. Se agotaba el tiempo de espera de 30 segundos en el gateway. Esto ocurría porque el endpoint `/export` generaba todo el archivo en memoria antes de responder. Ahora lo envía por streaming. El cambio está en `src/export/handler.ts`.

Las 128 pruebas pasan. También lo he probado en preproducción con un archivo de 210 MB: tarda 41 segundos y no agota el tiempo de espera. No lo he probado en producción.

Puede que el informe PDF tenga el mismo problema, pero no lo he mirado.

Necesito que alguien apruebe la pull request 482 **antes del jueves 12 de marzo**, porque ese día se publica la versión.
