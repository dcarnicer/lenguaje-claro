# ADR-021: sesiones de usuario

Estado: propuesto. Autora: Irene.

## Resumen

Proponemos guardar las sesiones de usuario en Redis, donde caducarán a los 30 minutos sin actividad. Así no se perderán en cada despliegue, como ocurre ahora. Falta confirmar que la biblioteca actual admite Redis 7, hacer las pruebas de carga y decidir si ponemos una réplica. Tampoco hemos contratado Redis.

## Contexto

Cada servidor guarda las sesiones en su propia memoria (`SessionStore`). Por eso, al desplegar se pierden todas. En la semana del 2 de febrero de 2026, 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones se guardarán en Redis (`RedisSessionStore`) y no en la memoria de cada servidor. Así no se perderán al desplegar.

Las sesiones caducarán a los 30 minutos sin actividad. Las de administración son la excepción: caducarán a los 10 minutos.

El carrito se guardará en la base de datos, no en la sesión.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions | No evitan que las sesiones se pierdan al desplegar. |
| JWT | No podríamos cerrar la sesión de un usuario desde el panel. |

## Consecuencias

- Al activar el cambio, todos los usuarios tendrán que volver a entrar una vez.
- Si Redis se cae, nadie podrá entrar.
- Hay que contratar Redis: el pequeño cuesta unos 45 € al mes, según la calculadora.

## Riesgos y dudas

- No está confirmado que Redis cueste unos 45 € al mes: es el precio de la calculadora y no lo hemos contratado.
- Falta decidir si ponemos una réplica por si Redis se cae.
- Falta hacer las pruebas de carga.
- No está confirmado que la biblioteca actual admita Redis 7, aunque parece que sí.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual admite Redis 7, en la semana del 9 de febrero.
2. **Equipo de desarrollo:** decidir si aprobamos la propuesta y si ponemos una réplica de Redis, [falta: fecha].
