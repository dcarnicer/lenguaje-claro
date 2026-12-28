---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Escribe el registro de esta decisión técnica (un ADR) para el equipo de desarrollo, con estas notas:

catálogo biblioteca municipal, ADR-007, v1.0, aprobado. autora Irene Salas. miniaturas de las portadas. ahora se generan al vuelo en cada petición con `CoverService.resize()`, la ficha tarda 3,8 s de media y el servidor se cayó 2 veces en noviembre. hemos decidido generarlas una sola vez al subir la portada, con un job (`CoverThumbnailJob`), y guardarlas en el bucket `covers-thumbs` en 2 tamaños, 160 px y 480 px. se descartó un CDN con redimensionado (coste 240€/mes) y tb hacerlo en el navegador (los móviles viejos se bajan la imagen entera). excepción: las portadas de más de 20 MB no se procesan, van a revisión manual. prueba con 5.000 portadas en preproducción: ficha a 0,6 s de media. hay q lanzar el proceso inicial para las 212.000 portadas q ya existen, unas 9 horas, creemos q mejor de noche, no hay fecha. ocupará unos 14 GB más. riesgo: si se cambia una portada y el job falla se queda la miniatura vieja, no hay alerta todavía. Marcos pone la alerta antes del proceso inicial
