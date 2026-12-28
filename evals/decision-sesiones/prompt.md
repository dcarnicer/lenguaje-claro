---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Redacta el ADR con estas notas, es para el equipo de desarrollo:

ADR-021 sesiones de usuario. autora: Irene. estado: propuesto. hoy: la sesión se guarda en memoria en cada servidor (`SessionStore`), al desplegar se pierden todas, la semana pasada 1.900 usuarios tuvieron q volver a entrar 2 veces. decisión: guardar las sesiones en Redis (`RedisSessionStore`), caducan a los 30 min sin actividad. las de administración caducan a los 10. el carrito no se guarda en la sesión sino en la base de datos. descartado: sticky sessions, pq no arregla los despliegues. descartado JWT: no podríamos cerrar la sesión de un usuario desde el panel. coste: el Redis pequeño son unos 45€/mes según la calculadora, no lo hemos contratado. si Redis se cae nadie puede entrar, falta decidir si ponemos réplica. pruebas de carga: no hechas. migración: al activarlo todo el mundo tendrá que volver a entrar una vez. parece q la librería actual soporta Redis 7, Pablo lo mira esta semana
