# Casos poco frecuentes

Lee solo el apartado que necesites. Las demás reglas están en `SKILL.md`.

## Decisión técnica

Para registrar una decisión de arquitectura o de desarrollo: los documentos ADR o ADL.

1. Título y ficha: la versión, el estado, el ámbito y el autor.
2. `## Resumen`: cuatro oraciones como máximo: qué se ha decidido, con su regla principal; qué problema resuelve; qué efecto se ha medido, y qué falta antes de aplicarlo.
3. `## Contexto`: el problema, su causa y los datos que lo demuestran, sin adelantar la solución.
4. `## Decisión`: un párrafo por cada decisión. Di primero qué se hace. Después, si el original lo cuenta, por qué se hace y en qué casos no vale. Si no da el motivo, no lo supongas: avisa al final con «Falta en el original». Si hay más de tres decisiones, ponles títulos que las digan: «Se envía un correo por tarea».
5. `## Alternativas descartadas`: una tabla con dos columnas, «Alternativa» y «Por qué se descartó».
6. `## Consecuencias`: lista con lo que cambia y lo que obliga a hacer.
7. `## Riesgos y dudas` y `## Siguientes pasos`, como en un informe.

**Nombres de código.** Di qué es con palabras corrientes y pon el código entre paréntesis la primera vez: «la tarea de envío (`MailDispatcherJob`)». Después, usa solo las palabras: «la tarea de envío». En los pasos, las tablas y los comandos, usa el código.

### Ejemplo

El original repite el motivo y usa los nombres de código como si fueran palabras. El texto nuevo dice qué es cada cosa y da su nombre una vez.

Antes:

```text
Se adopta el uso de `MailDispatcherJob` para el envío asíncrono. `OrderService` llamaba
a `SmtpClient` de forma síncrona, provocando timeouts en `OrderController` (el 4% de los
pedidos en noviembre). Mediante `MailDispatcherJob` se evita que los timeouts de
`SmtpClient` afecten a `OrderController`. NOTA: `MailDispatcherJob` no garantiza el orden
de envío. Se descartó aumentar el timeout, ya que `OrderController` seguiría bloqueado.
```

Después:

```text
## Contexto

Al guardar un pedido, el servicio de pedidos (`OrderService`) esperaba a que el servidor
de correo (`SmtpClient`) enviara la confirmación. Si el correo tardaba, fallaba la
pantalla de pedidos (`OrderController`). En noviembre falló el 4 % de los pedidos.

## Decisión

Una tarea en segundo plano (`MailDispatcherJob`) envía los correos. Así, el pedido se
guarda aunque el correo tarde o falle. La tarea no garantiza que los correos salgan en
orden.

## Alternativas descartadas

| Alternativa | Por qué se descartó |
| --- | --- |
| Aumentar el tiempo de espera | La pantalla de pedidos seguiría bloqueada. |
```

## Documentos con apartados propios

Si reescribes un documento que ya tiene apartados, otros textos pueden citarlos:

- **Apartados:** conserva los del original, su orden y su numeración. Dentro de cada uno, aplica la estructura que le toque. Cambia un título solo si no dice de qué trata.
- **Resumen:** si no lo tiene, añádelo. Si se llama «TL;DR», llámalo «Resumen». Si tiene datos que no están en ningún otro apartado, ponlos debajo, en una lista que empiece por «Puntos clave:».
- **Repeticiones:** si dos apartados explican lo mismo, deja la explicación completa en el primero. En el otro, escribe solo lo que añade y remite al primero: «(apartado 3.1)». El resumen sí puede repetir.
- **Fragmentos:** si solo te dan una parte del documento, no añadas apartados.

## Textos largos

Si el documento pasa de 2000 palabras, añade `## Contenido` después del resumen, con una lista de enlaces a los apartados.

## Imágenes

- **Cuándo:** solo en procedimientos e informes, y solo si enseña mejor que el texto dónde está algo, cómo se conectan varias partes o cómo cambia una cifra con el tiempo. Nunca para decorar.
- **Dónde:** justo después del párrafo que la explica.
- **Pie:** dice lo que se ve: «Figura 1. El gasto sube desde marzo».
- **Texto alternativo:** cuenta lo mismo que la imagen, sin empezar por «imagen de».
- **Datos:** repite en el texto los que el lector necesita, porque puede que no vea la imagen.
- **Si no puedes crearla:** añade a los avisos del final «Ayudaría una imagen: …».
