# ADR-021: sesiones de usuario

- **Estado:** propuesto
- **Autora:** Irene

## Resumen

Se propone guardar las sesiones de usuario en Redis, con caducidad a los 30 minutos sin actividad y a los 10 en las de administración. Así se quiere resolver que hoy cada despliegue borra todas las sesiones. Antes de aplicarlo falta decidir si se pone una réplica de Redis y hacer las pruebas de carga.

## Contexto

Hoy cada servidor guarda las sesiones en memoria (`SessionStore`). Por eso, al desplegar se pierden todas.

En la semana del 2 de febrero, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones se guardarán en Redis (`RedisSessionStore`).

Las sesiones caducarán a los 30 minutos sin actividad. Las de administración caducarán a los 10 minutos.

El carrito no se guardará en la sesión, sino en la base de datos.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions | No arreglan el problema de los despliegues. |
| JWT | No se podría cerrar la sesión de un usuario desde el panel. |

## Consecuencias

- Al activar el cambio, todos los usuarios tendrán que volver a entrar una vez.
- Si Redis se cae, nadie podrá entrar.
- Habrá que contratar Redis, que todavía no está contratado. Según la calculadora, el pequeño cuesta unos 45 € al mes.

## Riesgos y dudas

- No está decidido si se pondrá una réplica de Redis.
- Las pruebas de carga no están hechas.
- Parece que la librería actual admite Redis 7. Pablo lo va a mirar.

## Siguientes pasos

1. **Pablo:** comprobar si la librería actual admite Redis 7, en la semana del 9 de febrero.
2. **[falta: quién]:** decidir si se pone una réplica de Redis, [falta: fecha].
3. **[falta: quién]:** hacer las pruebas de carga, [falta: fecha].
