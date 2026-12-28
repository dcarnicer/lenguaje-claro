He corregido el fallo que impedía exportar a CSV los archivos de más de 50 MB. La causa era que el endpoint /export generaba todo el archivo en memoria antes de responder, y el gateway tenía un límite de 30 segundos. Ahora la exportación se envía en streaming, con el cambio en `src/export/handler.ts`.

Las 128 pruebas pasan. He probado la corrección en preproducción con un archivo de 210 MB. Tarda 41 segundos y no agota el tiempo de espera.

No lo he probado en producción. Puede que el informe PDF tenga el mismo problema, pero no lo he revisado.

Hace falta que alguien apruebe la pull request #482 antes del jueves 12 de marzo, que es cuando sale la versión.
