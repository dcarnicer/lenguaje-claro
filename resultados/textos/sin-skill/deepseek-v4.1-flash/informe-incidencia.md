# Mensaje al equipo: corrección de la exportación a CSV

Hola equipo:

He corregido el fallo que hacía fallar la exportación a CSV cuando el fichero superaba los 50 MB. El gateway cortaba la petición a los 30 segundos por timeout.

**Causa:** el endpoint `/export` generaba el fichero completo en memoria antes de empezar a responder.

**Solución:** ahora la respuesta se envía en streaming. El cambio está en `src/export/handler.ts`.

**Validación:**
- Pasan todos los tests: 128/128.
- Probado en staging con un fichero de 210 MB: tarda 41 s y termina sin timeout.
- No está probado en producción.

**Pendiente y avisos:**
- El informe PDF podría tener el mismo problema. No lo he revisado, así que todavía no sé si está afectado.
- Hace falta que alguien revise y apruebe el PR #482 antes del jueves 12 de marzo, que es la release.

Gracias.
