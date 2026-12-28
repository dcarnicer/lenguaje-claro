# ADR-021: sesiones de usuario

Estado: propuesto. Autora: Irene.

## Resumen

Recomiendo guardar las sesiones de usuario en Redis porque hoy se pierden todas al desplegar. La semana pasada (la del 2 de febrero), 1900 usuarios tuvieron que volver a entrar dos veces. El Redis pequeño cuesta unos 45 € al mes, según la calculadora. Hay que decidir si ponemos réplica, como muy tarde el [falta: fecha].

## Las sesiones pasan de la memoria de cada servidor a Redis

Hoy cada servidor guarda las sesiones en su memoria (`SessionStore`). Con esta decisión:

- Las sesiones se guardan en Redis (`RedisSessionStore`).
- Las sesiones caducan a los 30 minutos sin actividad. Las de administración caducan a los 10.
- El carrito no se guarda en la sesión, sino en la base de datos.
- Al activar el cambio, todo el mundo tendrá que volver a entrar una vez.

## Redis conserva las sesiones al desplegar

| Opción | Conserva las sesiones al desplegar | Permite cerrar la sesión de un usuario desde el panel |
| --- | --- | --- |
| Situación actual (`SessionStore`) | No | Sin datos |
| Redis (`RedisSessionStore`) | Sí | Sin datos |
| Sticky sessions | No | Sin datos |
| JSON Web Token (JWT) | Sin datos | No |

Descarto las sticky sessions porque no arreglan los despliegues. Descarto JWT porque no podríamos cerrar la sesión de un usuario desde el panel.

## Riesgos y dudas

- Si Redis se cae, nadie puede entrar. Falta decidir si ponemos réplica.
- No hemos hecho pruebas de carga.
- El coste es el que da la calculadora. No hemos contratado Redis.
- Parece que la biblioteca actual es compatible con Redis 7. Pablo lo comprueba esta semana.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual es compatible con Redis 7, esta semana (la del 9 de febrero).
2. **[falta: quién]:** decidir si ponemos réplica, [falta: fecha].
