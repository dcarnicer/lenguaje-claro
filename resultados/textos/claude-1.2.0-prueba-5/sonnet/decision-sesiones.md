# ADR-021: sesiones de usuario

- **Estado:** propuesto
- **Autora:** Irene

## Contexto: las sesiones se pierden al desplegar

Hoy cada servidor guarda las sesiones en memoria (`SessionStore`). Al desplegar se pierden todas. En la semana del 2 de febrero de 2026, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión: guardar las sesiones en Redis

Guardaremos las sesiones en Redis (`RedisSessionStore`). Las sesiones caducan a los 30 minutos sin actividad y las de administración, a los 10 minutos.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

- **Sticky sessions:** no resuelven la pérdida de sesiones en los despliegues.
- **JWT:** no podríamos cerrar la sesión de un usuario desde el panel.

## Consecuencias

- Al activar el cambio, todos los usuarios tendrán que volver a entrar una vez.
- Si Redis se cae, nadie puede entrar.
- Un Redis pequeño cuesta unos 45 € al mes, según la calculadora. No lo hemos contratado.

## Riesgos y dudas

- No se ha decidido si ponemos una réplica de Redis.
- No se han hecho pruebas de carga.
- Parece que la biblioteca actual admite Redis 7, pero no está comprobado.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual admite Redis 7, en la semana del 9 de febrero.
2. **[falta: quién]:** decidir si ponemos una réplica, [falta: fecha].
