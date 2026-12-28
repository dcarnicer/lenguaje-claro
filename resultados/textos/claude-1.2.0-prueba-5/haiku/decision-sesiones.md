# ADR-021: sesiones de usuario

Autora: Irene. Estado: propuesto.

## Resumen

Propongo guardar las sesiones en Redis, porque hoy se pierden todas al desplegar, y la semana pasada 1900 usuarios tuvieron que volver a entrar dos veces. Un Redis pequeño cuesta unos 45 € al mes, según la calculadora, y no está contratado. Hay que decidir si se pone una réplica, porque si Redis se cae, nadie puede entrar.

## Situación actual

Hoy la sesión se guarda en la memoria de cada servidor, en `SessionStore`. Al desplegar, se pierden todas las sesiones.

## Decisión

Guardar las sesiones en Redis, con `RedisSessionStore`. Caducan a los 30 minutos sin actividad. Las sesiones de administración caducan a los 10 minutos.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

Descartamos las sticky sessions, porque no arreglan los despliegues. Descartamos JWT (formato de token firmado), porque no podríamos cerrar la sesión de un usuario desde el panel.

## Coste y migración

El Redis pequeño cuesta unos 45 € al mes, según la calculadora. No está contratado.

Al activarlo, todos los usuarios tendrán que volver a entrar una vez.

## Riesgos y dudas

- Si Redis se cae, nadie puede entrar. Falta decidir si se pone una réplica.
- No se han hecho pruebas de carga.
- Parece que la biblioteca de código actual admite Redis 7. No está confirmado.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca de código actual admite Redis 7, esta semana.
2. **[falta: quién]:** hacer las pruebas de carga, [falta: fecha].
3. **[falta: quién]:** decidir si se pone una réplica de Redis, [falta: fecha].
