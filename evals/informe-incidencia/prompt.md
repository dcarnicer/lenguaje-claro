---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Escribe en español el mensaje final para el equipo contando lo que has hecho, a partir de estas notas de trabajo:

- issue: export a CSV fallaba con ficheros > 50MB (timeout 30s en el gateway)
- causa: el endpoint /export generaba todo el fichero en memoria antes de responder
- fix: ahora se manda por streaming, cambio en src/export/handler.ts
- tests: 128/128 ok. probado en staging con un fichero de 210MB, tarda 41s, sin timeout
- NO probado en producción
- posible: que el informe PDF tenga el mismo problema, no mirado
- hace falta que alguien apruebe el PR #482 antes del jueves 12 de marzo, que es la release
