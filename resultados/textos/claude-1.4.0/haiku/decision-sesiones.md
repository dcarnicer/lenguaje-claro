# ADR-021: sesiones de usuario

Estado: propuesto. Autora: Irene.

## Resumen

Se decide guardar las sesiones de usuario en Redis (`RedisSessionStore`), con caducidad a los 30 minutos sin actividad. Hoy, al hacer un despliegue se pierden todas las sesiones, y la semana pasada 1900 usuarios tuvieron que volver a entrar dos veces. Antes de aplicarlo faltan las pruebas de carga y decidir si se pone una réplica de Redis.

## Contexto

Ahora la sesión se guarda en la memoria de cada servidor (`SessionStore`). Al hacer un despliegue, se pierden todas las sesiones. La semana pasada, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones de usuario se guardan en Redis, y no en la memoria de cada servidor. Caducan a los 30 minutos sin actividad.

Las sesiones de administración caducan a los 10 minutos sin actividad.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions | No arregla los despliegues. |
| JWT | No se podría cerrar desde el panel la sesión de un usuario. |

## Consecuencias

- Al activarlo, todo el mundo tendrá que volver a entrar una vez.
- Un Redis pequeño cuesta unos 45 € al mes, según la calculadora. Todavía no está contratado.

## Riesgos y dudas

- Si Redis se cae, nadie puede entrar.
- No hemos decidido si ponemos una réplica de Redis.
- No se han hecho pruebas de carga.
- Parece que la biblioteca actual admite Redis 7, pero no está comprobado.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual admite Redis 7, esta semana.
2. **[falta: quién]:** decidir si se pone una réplica de Redis, [falta: fecha].
3. **[falta: quién]:** hacer las pruebas de carga, [falta: fecha].

---
Falta en el original: por qué las sesiones de administración caducan a los 10 minutos.
Falta en el original: por qué el carrito se guarda en la base de datos.
