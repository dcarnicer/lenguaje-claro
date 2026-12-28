# Ejemplos

Cada pareja conserva todos los datos del original. Fíjate en la estructura, en el tono y en lo que desaparece.

## 1. Respuesta de un agente tras terminar un trabajo

Antes:

```text
¡Perfecto! He llevado a cabo una revisión exhaustiva del módulo de autenticación y
he podido identificar el problema 🎉. Básicamente, el token expiraba antes de tiempo,
provocando que los usuarios fueran desconectados. He procedido a corregirlo en
`auth.ts` y los tests pasan correctamente (42/42). Cabe destacar que no he podido
probarlo en producción. ¡No dudes en decirme si necesitas algo más!
```

Después:

```text
He corregido el error que cerraba la sesión de los usuarios. El token caducaba antes
de tiempo. El cambio está en `auth.ts`.

Las 42 pruebas pasan. No lo he probado en producción.
```

## 2. Procedimiento

Antes:

```text
Para la realización de la instalación, el usuario deberá proceder a la descarga del
paquete, siendo necesario disponer previamente de Node 20 o superior, tras lo cual se
ejecutará `npm install` y posteriormente `npm run setup`, debiendo aparecer el mensaje
"Listo" en caso de que todo haya ido bien.
```

Después:

```text
# Instalar el paquete

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior

## Pasos

1. Descarga el paquete.
2. Ejecuta `npm install`.
3. Ejecuta `npm run setup`.

## Comprobar el resultado

Aparece el mensaje «Listo».
```

## 3. Aviso administrativo

Se usa «usted» porque es un texto administrativo. Se mantiene «archivar» porque tiene efecto jurídico.

Antes:

```text
Por la presente se le comunica que, habiéndose detectado la falta de aportación del
documento acreditativo de su domicilio, deberá proceder a la subsanación de dicha
deficiencia en el plazo de 10 días hábiles a contar desde el siguiente al de la
recepción de la presente, con la advertencia de que, en caso de no hacerlo, se
procederá al archivo de su solicitud.
```

Después:

```text
Asunto: Aporte su justificante de domicilio en 10 días hábiles

Falta el justificante de domicilio en su solicitud. Debe aportarlo en un plazo de
**10 días hábiles** (no cuentan los sábados, los domingos ni los festivos). El plazo
empieza el día siguiente al que reciba este aviso.

Si no lo aporta en ese plazo, archivaremos su solicitud.
```

Se conserva «aportar» porque es la palabra del original. Como es una reescritura, lo que falta se dice después del texto: «Falta en el original: cómo se aporta el justificante y un contacto».

## 4. Informe

Antes:

```text
En el panorama actual, la optimización de costes juega un papel crucial. Tras un
análisis holístico, se ha observado un incremento del 12% en el gasto de cloud durante
el Q3, alcanzando los 48.300€, fundamentalmente debido al hecho de que existen entornos
de testing que no se apagan. Se recomienda valorar su apagado nocturno, lo cual podría
suponer un ahorro de en torno a 3.000€/mes.
```

Después:

```text
# Gasto en la nube del tercer trimestre

## Resumen

El gasto en la nube ha subido un 12 % en el tercer trimestre, hasta 48 300 €. La causa
principal es que los entornos de pruebas no se apagan. Recomiendo valorar apagarlos por
la noche, porque podría ahorrar unos 3000 € al mes.
```

«Podría» se mantiene: el original no da el ahorro por seguro. Después del texto se avisa: «Falta en el original: quién lo decide y cuándo».

## 5. Informe que compara opciones

Antes:

```text
para dirección: fotocopiadora. la de ahora 1.900€/año entre contrato y reparaciones, 7
averías este año. A: alquilar una nueva, 2.300€/año con reparaciones incluidas, instalarla
150€. B: comprar una usada 1.500€, contrato 700€/año y reparaciones aparte, no hace color,
la nueva sí y la de ahora también. yo alquilaría. la oferta del alquiler acaba el 20 de
marzo. hay q medir si cabe en el archivo
```

Después:

```text
# Comparación de opciones para la fotocopiadora

## Resumen

Recomiendo alquilar una fotocopiadora nueva, porque el alquiler incluye las reparaciones
y la actual ha tenido siete averías este año. Cuesta 2300 € al año, 400 € más que ahora,
y 150 € una sola vez por instalarla. Hay que decidir como muy tarde el **20 de marzo**,
porque ese día acaba la oferta. Antes hay que confirmar que cabe en el archivo.

## El alquiler cuesta 400 € más al año que la fotocopiadora actual

| Opción | Coste anual | Pago único | Primer año | Color |
| --- | --- | --- | --- | --- |
| Actual | 1900 € | No se aplica | 1900 € | Sí |
| A: alquilar una nueva | 2300 € | 150 € | 2450 € | Sí |
| B: comprar una usada | 700 €, sin las reparaciones | 1500 € | 2200 €, sin las reparaciones | No |

Con el alquiler dejamos de pagar aparte las reparaciones, que ahora se suman al contrato.
La usada cuesta menos el primer año, pero no imprime en color y sus reparaciones se pagan
aparte.

## Riesgos y dudas

- No sabemos si la fotocopiadora nueva cabe en el archivo.
- Falta saber cuánto costarían las reparaciones de la usada.

## Siguientes pasos

1. **[falta: quién]:** medir el archivo, [falta: fecha].
2. **Dirección:** decidir la opción, como muy tarde el 20 de marzo.
```

## 6. Decisión técnica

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

## 7. Una mala noticia

La sanción va en la primera oración y los datos secundarios, al final. El original decía «habiendo usted devuelto fuera de plazo»: ahora se nombra el libro, no a la persona.

Antes:

```text
Lamentamos comunicarle que, habiendo usted devuelto fuera de plazo el libro con código
B-2214, y en aplicación del artículo 9 del reglamento aprobado en 2017, la Red Municipal
de Bibliotecas ha procedido a la suspensión de su carné por un período de 15 días, hasta
el 30 de abril de 2026, si bien podrá seguir utilizando las salas de lectura. Contra esta
decisión puede presentar alegaciones hasta el 22 de abril en cualquier biblioteca de la
Red Municipal de Bibliotecas.
```

Después:

```text
Asunto: Hemos suspendido su carné hasta el 30 de abril de 2026

La Red Municipal de Bibliotecas ha suspendido su carné durante 15 días, hasta el 30 de
abril de 2026. El motivo es que el libro B-2214 llegó fuera de plazo. Puede
seguir usando las salas de lectura.

Puede presentar alegaciones contra esta decisión en cualquier biblioteca de la red, como
muy tarde el **22 de abril**.

Esta suspensión se basa en el artículo 9 del reglamento, aprobado en 2017.

---
Puede sobrar: el año en que se aprobó el reglamento.
```

## 8. Dos públicos

Antes:

```text
El martes 10 se cambia la cerradura del garaje. Los del turno de noche tienen que recoger
la llave nueva en conserjería ese mismo martes y el resto el miércoles 11, y quien no
tenga plaza no tiene que hacer nada. La llave vieja deja de abrir el martes a las 8. El
cambio lo paga la comunidad. Dudas a Luis, ext. 120.
```

Después:

```text
Asunto: Nueva cerradura del garaje desde el martes 10

El martes 10 cambia la cerradura del garaje. Recoge la llave nueva en conserjería el
miércoles 11, salvo si trabajas en el turno de noche.

Si trabajas en el turno de noche, recógela el mismo martes 10.

Si no tienes plaza, no tienes que hacer nada.

La llave vieja deja de abrir el martes a las 8:00.

El cambio lo paga la comunidad.

Si tienes dudas, llama a Luis, extensión 120.

---
Puede sobrar: quién paga el cambio.
```

El público principal es «el resto», porque es el más numeroso de los que tienen que hacer algo.

## 9. Oraciones sueltas

| Antes | Después | Motivo |
| --- | --- | --- |
| Se actualizó el índice, permitiendo búsquedas más rápidas. | Se actualizó el índice y ahora las búsquedas son más rápidas. | El gerundio expresaba un efecto. |
| La solicitud será revisada por el equipo. | El equipo revisará la solicitud. | Se conoce el autor. |
| No solo reduce el tiempo, sino que también evita errores. | Reduce el tiempo y evita errores. | Contraste vacío. |
| El cliente —que ya había avisado— canceló el pedido. | El cliente ya había avisado y canceló el pedido. | Inciso con rayas. |
| Podría ser posible que quizá falle la red. | Puede que falle la red. | Una sola marca de duda. |
| Reinicia el servicio si la memoria supera el 90 %. | Si la memoria supera el 90 %, reinicia el servicio. | La condición va antes. |
| La fecha no es segura, depende de q el banco conteste. | La fecha no está confirmada: depende de que el banco conteste. | La duda sigue siendo sobre la fecha. |
| Asistieron unas 2000 personas. | Asistieron unas 2000 personas. | «Muchas personas» perdería el dato. |
| Borra la carpeta. Atención: se pierden los informes. | Al borrar la carpeta se pierden los informes. Borra la carpeta. | La advertencia va antes y no se añade ningún consejo. |
| Entra en la web con el código que recibirás por SMS. | Recibirás un código por SMS. Con ese código, entra en la web. | Lo conocido va antes que lo nuevo. |
| Usted no firmó el formulario. | Falta la firma en el formulario. | Se nombra el fallo, no a la persona. |
| Hay obras. El acceso está cerrado. Entra por el garaje. | Hay obras y el acceso está cerrado, así que entra por el garaje. | Las oraciones dependían una de otra. |
| Revisa el fichero. Después, guarda el documento. | Revisa el archivo. Después, guarda el archivo. | Un concepto, un nombre. |
