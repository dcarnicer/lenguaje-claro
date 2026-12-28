# ADR-021: sesiones de usuario

- **Estado:** propuesto
- **Autora:** Irene

## Resumen

Proponemos guardar las sesiones de usuario en Redis, con una caducidad de 30 minutos sin actividad. El objetivo es que no se pierdan al desplegar. La semana pasada, 1900 usuarios tuvieron que volver a entrar dos veces. Falta decidir si ponemos una réplica, hacer las pruebas de carga y comprobar si la biblioteca actual es compatible con Redis 7.

## Contexto

Hoy, la sesión se guarda en la memoria de cada servidor (`SessionStore`). Al desplegar, se pierden todas las sesiones. La semana pasada (del 2 al 8 de febrero), 1900 usuarios tuvieron que volver a entrar dos veces.

## Decisión

Las sesiones se guardan en Redis (`RedisSessionStore`), para que no se pierdan al desplegar.

Las sesiones caducan a los 30 minutos sin actividad. Las de administración caducan a los 10 minutos.

El carrito no se guarda en la sesión, sino en la base de datos.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Sticky sessions | No arregla los despliegues. |
| JWT | No podríamos cerrar la sesión de un usuario desde el panel. |

## Consecuencias

- **Migración:** al activar el cambio, todos los usuarios tendrán que volver a entrar una vez.
- **Coste:** el Redis pequeño cuesta unos 45 € al mes, según la calculadora. No lo hemos contratado.
- **Dependencia de Redis:** si Redis se cae, nadie puede entrar.

## Riesgos y dudas

- **Réplica:** falta decidir si la ponemos para el caso de que Redis se caiga.
- **Pruebas de carga:** no están hechas.
- **Compatibilidad:** parece que la biblioteca actual es compatible con Redis 7. Pablo lo mira esta semana.

## Siguientes pasos

1. **Pablo:** comprobar si la biblioteca actual es compatible con Redis 7, esta semana (del 9 al 15 de febrero).
2. **[falta: quién]:** decidir si ponemos una réplica de Redis, [falta: fecha].
3. **[falta: quién]:** hacer las pruebas de carga, [falta: fecha].

---
Falta en el original: por qué las sesiones caducan a los 30 y a los 10 minutos, y por qué el carrito se guarda en la base de datos.
