# ADR-021: sesiones de usuario

- **Estado:** propuesto
- **Autora:** Irene

## Resumen

Proponemos guardar las sesiones de usuario en Redis, con caducidad a los 30 minutos sin actividad. Así queremos resolver que hoy todas las sesiones se pierden en cada despliegue. No se han hecho pruebas de carga, así que no hay efectos medidos. Antes de aplicarlo falta decidir si se pone una réplica y contratar el Redis.

## Contexto

Hoy cada servidor guarda las sesiones en memoria (`SessionStore`). Por eso, al desplegar se pierden todas. La semana pasada, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones se guardarán en Redis (`RedisSessionStore`), para que no se pierdan al desplegar.

Las sesiones caducan a los 30 minutos sin actividad. Las de administración caducan a los 10 minutos.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions | No resuelven la pérdida de sesiones en los despliegues. |
| JWT | No podríamos cerrar la sesión de un usuario desde el panel. |

## Consecuencias

- Al activar el cambio, todo el mundo tendrá que volver a entrar una vez.
- Si Redis se cae, nadie podrá entrar.
- Hay que contratar un Redis pequeño, que cuesta unos 45 € al mes según la calculadora. Todavía no está contratado.

## Riesgos y dudas

- Falta decidir si ponemos una réplica para el caso de que Redis se caiga.
- Falta hacer las pruebas de carga.
- No está confirmado que la biblioteca actual admita Redis 7, aunque parece que sí.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual admite Redis 7, en la semana del 9 de febrero.
2. **[falta: quién]:** decidir si se pone una réplica, [falta: fecha].
