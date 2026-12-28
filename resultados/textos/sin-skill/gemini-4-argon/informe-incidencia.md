Hola equipo,

Ya está resuelto el problema con la exportación a CSV en ficheros grandes:

- **Problema:** La exportación a CSV fallaba con ficheros de más de 50 MB debido al timeout de 30 segundos del gateway.
- **Causa:** El endpoint `/export` generaba todo el archivo en memoria antes de empezar a responder.
- **Solución:** He modificado `src/export/handler.ts` para enviar la respuesta mediante streaming.
- **Pruebas:** Pasan todos los tests (128/128). En **staging** lo he probado con un fichero de 210 MB y completa la descarga en 41 segundos sin cortar por timeout. **Nota:** todavía no está probado en producción.
- **Posible seguimiento:** Es probable que la generación del informe en PDF tenga el mismo comportamiento, aunque aún no lo he revisado.

**Acción necesaria:** Necesito que alguien revise y apruebe el **PR #482** antes del **jueves 12 de marzo** para que entre en la release.
