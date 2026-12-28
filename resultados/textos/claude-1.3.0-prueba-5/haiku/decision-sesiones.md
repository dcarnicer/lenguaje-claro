# ADR-021: sesiones de usuario

Estado: propuesto

Autora: Irene

## Resumen

Las sesiones de usuario se guardarán en Redis (`RedisSessionStore`) y caducarán a los 30 minutos sin actividad. Así no se pierden al desplegar, algo que la semana pasada obligó a 1900 usuarios a volver a entrar dos veces. No se han hecho pruebas de carga. Antes de aplicarlo, hay que decidir si se pone réplica de Redis, porque si se cae nadie puede entrar.

## Contexto

Hoy la sesión se guarda en la memoria de cada servidor (`SessionStore`). Al desplegar, se pierden todas las sesiones. La semana pasada, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones se guardan en Redis (`RedisSessionStore`) y caducan a los 30 minutos sin actividad; las de administración, a los 10 minutos. Así sobreviven a los despliegues. Si Redis se cae, nadie puede entrar.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions (cada usuario vuelve siempre al mismo servidor) | No arregla los despliegues. |
| Tokens JWT (un token firmado que contiene los datos de la sesión) | No podríamos cerrar desde el panel la sesión de un usuario. |

## Consecuencias

- Hay que contratar Redis; la versión pequeña cuesta unos 45 € al mes según la calculadora.
- Al activarlo, todo el mundo tendrá que volver a entrar una vez.

## Riesgos y dudas

- Falta decidir si se pone réplica de Redis, porque si se cae nadie puede entrar.
- Falta hacer las pruebas de carga.
- No está confirmado que la biblioteca actual admita Redis 7.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual admite Redis 7, esta semana.
2. **[falta: quién]:** decidir si se pone réplica de Redis, [falta: fecha].
