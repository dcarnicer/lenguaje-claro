# Vocabulario

Esta tabla es la única fuente del vocabulario: la lees tú y la aplica `scripts/revisar.py`. Para añadir un término de tu organización, añade una fila.

- **Nivel:** `error` se corrige siempre. `aviso` admite excepciones: mira si la palabra es la adecuada en ese contexto.
- **Varias formas:** se separan con `;`.
- **Comodines:** `*` completa una palabra, `{inf}` es un infinitivo, `{nom}` es un sustantivo en -ción, -sión o -miento, `{...}` es un tramo de la misma oración y `{fin}` exige que después venga un signo de puntuación.
- **Excepciones:** el revisor no mira el código, los bloques de cita ni el texto entre «comillas».

## Burocratismos

| Evita | Usa | Nivel |
| --- | --- | --- |
| a fin de; con el fin de; con objeto de; con el objeto de; al objeto de; con el objetivo de; en aras de; a efectos de | para | error |
| lamentamos comunic*; lamentamos inform*; lamentamos notific*; sentimos comunic*; sentimos inform* | la noticia, sin anunciarla | error |
| nos vemos obligados a; nos vemos en la obligación de; nos vemos en la necesidad de | el verbo de la acción | error |
| lamentablemente; desgraciadamente; desafortunadamente | nada: elimínalo | aviso |
| a la mayor brevedad; a la mayor brevedad posible; lo antes posible | la fecha o el plazo concretos | error |
| a los efectos oportunos; para su conocimiento y efectos | nada: elimínalo | error |
| llev* a cabo | el verbo de la acción, o «hacer» | error |
| proced* a {inf}; proced* a la {nom}; proced* al {nom} | el verbo de la acción | error |
| debido al hecho de que; dado el hecho de que; debido a que; dado que; puesto que | porque | error |
| en caso de que; en el caso de que; en el supuesto de que; en el supuesto que | si | error |
| con anterioridad a; previamente a; con carácter previo a; con carácter previo | antes de, antes | error |
| con posterioridad a; con posterioridad | después de, después | error |
| el presente documento; el presente informe; la presente guía; por la presente; mediante la presente; mediante el presente | este documento, este informe | error |
| susodich*; antedich*; precitad*; antecitad*; otrosí; empero; amén de | el nombre concreto | error |
| tenga a bien; tengan a bien; sírvase; sírvanse | la petición directa | error |
| temas a {inf}; asuntos a {inf}; problemas a {inf}; aspectos a {inf}; puntos a {inf}; cuestiones a {inf} | que hay que + infinitivo | error |
| recepcion*; aperturar; aperturad*; concretiz*; influenci* | recibir, abrir, concretar, influir | error |
| y/o | o | error |
| realiz* la {nom}; realiz* una {nom}; realiz* el {nom}; realiz* un {nom}; efectu* la {nom}; efectu* una {nom}; efectu* el {nom}; efectu* un {nom} | el verbo de la acción | aviso |
| de conformidad con; conforme a lo dispuesto en; a tenor de; al amparo de; en virtud de | según, por | aviso |
| en relación con; en relación a; en lo relativo a; en lo que respecta a; en lo que se refiere a; en cuanto a | sobre | aviso |
| en el marco de | en, durante | aviso |
| del mismo{fin}; de los mismos{fin}; de la misma{fin}; de las mismas{fin} | el nombre concreto, o «su» si no hay duda | aviso |
| dicho; dicha; dichos; dichas | este, esta | aviso |
| el cual; la cual; los cuales; las cuales | que, o una oración nueva | aviso |
| asimismo; adicionalmente | también, además | aviso |
| posteriormente; previamente | después, antes | aviso |
| cumplimentar; cumplimente; cumplimentad* | rellenar | aviso |
| subsan* | corregir | aviso |
| utilizar; utiliza; utilizan; utilizas; utilice; utilizando; utilizad* | usar | aviso |
| finalizar; finaliza; finalice; finalizad* | terminar | aviso |
| visualizar; visualiza; visualice | ver | aviso |
| problemática; temática; climatología | problema, tema, clima | aviso |

## Muletillas

| Evita | Usa | Nivel |
| --- | --- | --- |
| cabe destacar; cabe señalar; cabe mencionar; cabe resaltar; conviene destacar; es de destacar; vale la pena mencionar; vale la pena destacar | el dato, sin anunciarlo | error |
| es importante destacar; es importante señalar; es importante mencionar; es importante tener en cuenta; es importante recordar; es fundamental destacar | el dato, sin anunciarlo | error |
| en el mundo actual; en el panorama actual; en la era digital; en un mundo cada vez más | nada: elimínalo | error |
| a día de hoy; hoy en día; en la actualidad | hoy, ahora | error |
| a nivel de; a nivel | en, o reformula | aviso |
| de cara a | para | error |
| dicho esto; por así decirlo; en definitiva; en conclusión; como su propio nombre indica | nada: elimínalo | error |
| no solo {...} sino también; no solo {...} sino que | dos afirmaciones unidas con «y» | aviso |
| papel fundamental; papel crucial; papel clave; papel esencial | di qué hace | error |
| sumérg*; adéntr*; desbloquea todo el potencial; lleva al siguiente nivel; al siguiente nivel; aprovecha al máximo; sin fisuras; holístic* | di el efecto concreto | error |
| robust*; crucial; cruciales; potenciar; potencia tu*; empoder*; innovador* | di el efecto concreto o el dato | aviso |

## Fórmulas de asistente

| Evita | Usa | Nivel |
| --- | --- | --- |
| claro que sí; ¡claro!; ¡por supuesto!; por supuesto,; ¡perfecto!; ¡genial!; ¡excelente!; buena pregunta; excelente pregunta; con mucho gusto | nada: empieza por la respuesta | error |
| aquí tienes; aquí te dejo; a continuación te; a continuación se | nada: empieza por el contenido | error |
| espero que te sirva; espero que le sirva; espero que esto; espero que te sea; espero haberte; espero haber | nada: elimínalo | error |
| no dudes en; no dude en; no duden en; quedo a tu disposición; quedo a su disposición; quedamos a su disposición; estoy aquí para | el contacto concreto, o nada | error |
| si necesitas cualquier; si necesitas algo más; si tienes cualquier duda; si tiene cualquier duda; déjame saber; hazme saber | el contacto concreto, o nada | error |

## Anglicismos y calcos

| Evita | Usa | Nivel |
| --- | --- | --- |
| en base a | según, a partir de | error |
| hace sentido; hacer sentido; hacen sentido | tener sentido | error |
| en orden a | para | error |
| es por eso que; es por esto que; es por ello que | por eso | error |
| jueg* un papel; jugar un papel; jugó un papel | influir, o di qué hace | error |
| customiz* | personalizar | error |
| deploy; deploys; deployar; deployment; deployad* | despliegue, desplegar | error |
| testear; testea; testeo; testead* | probar, prueba | error |
| loguear*; loguead*; loguea; logarse; loguin | iniciar sesión | error |
| setear; setea; setead*; seteo | configurar | error |
| chequear; chequea; chequeo; checkear; checar | comprobar | error |
| mergear; mergead*; commitear; commitead*; pushear; pushead* | fusionar, confirmar, subir | error |
| click; clickar; clicar; clica; cliquea; cliquear | hacer clic | error |
| mail; mails; e-mail; e-mails; email; emails | correo | error |
| feedback | comentarios, opinión | error |
| link; links; linkear | enlace, enlazar | error |
| password; passwords | contraseña | error |
| performance | rendimiento | error |
| deadline; deadlines | plazo, fecha límite | error |
| roadmap | hoja de ruta, plan | error |
| planning | planificación | error |
| stakeholder; stakeholders | partes interesadas, o di quiénes son | error |
| input; inputs; output; outputs | entrada, salida, resultado | error |
| overview | resumen | error |
| accionable; accionables | que se puede aplicar | error |
| mandatorio; mandatoria; mandatorios; mandatorias | obligatorio | error |
| staging | preproducción | error |
| timeout; timeouts; time-out | tiempo de espera agotado, límite de tiempo | error |
| release; releases | versión, publicación | error |
| PR; PRs; el pull request; un pull request; del pull request | la pull request | error |
| test; tests; testing | prueba, pruebas | error |
| cloud | nube | error |
| dashboard; dashboards | panel | error |
| app; apps | aplicación | error |
| login; logins | inicio de sesión | error |
| 24x7; 24/7; 24 x 7; 7x24 | las 24 horas, todos los días | error |
| no aplica; n/a | no se aplica | error |
| template; templates | plantilla | error |
| log; logs | registro (conserva «log» si «registro» ya nombra otra cosa) | aviso |
| parking; parkings | aparcamiento | error |
| tomará unos; tomará unas; tomaría unos; tomaría unas; toma tiempo; tomar tiempo; tomará tiempo; tomaría tiempo | llevar: «llevará unas 2 semanas» | aviso |
| cache; caches; cacheo | la caché, las cachés | error |
| welcome pack; welcome packs | paquete de bienvenida | error |
| fix; fixes; hotfix | corrección | error |
| fallback; workflow; workflows | alternativa, flujo de trabajo | aviso |
| bug; bugs; issue; issues | error, incidencia | aviso |
| merge; resetear; resetea | fusión, restablecer | aviso |
| librería; librerías | biblioteca (de código) | aviso |
| soporta; soportan; soportar; soportad* | admitir, ser compatible con | aviso |
| asumir que; asume que; asumimos que; asumiendo que | suponer que | aviso |
| remover; remueve; remueva; removid* | quitar, eliminar | aviso |
| eventualmente | al final, con el tiempo, a veces | aviso |
| reportar; reporta; reportad* | informar, comunicar | aviso |
| elegible; elegibles | que puede optar a, que cumple los requisitos | aviso |

## Variante de España

| Evita | Usa | Nivel |
| --- | --- | --- |
| computador; computadora; computadores; computadoras | ordenador | error |
| celular; celulares | móvil | error |
| video; videos | vídeo | error |
| costo; costos | coste | error |
| monto; montos | importe | error |
| reporte; reportes | informe | error |
| tomar en cuenta; toma en cuenta; tomando en cuenta; tome en cuenta | tener en cuenta | error |
| al interior de | dentro de | error |
| enlistar; accesar; platicar; ahorita; acá | enumerar, acceder, hablar, ahora, aquí | error |
| ingresar; ingresa; ingrese | entrar, escribir, iniciar sesión | aviso |
| agendar; agenda una; agendad* | programar, concertar | aviso |
| desempeño | rendimiento | aviso |
| fichero; ficheros | archivo | aviso |

## Jerga de empresa

| Evita | Usa | Nivel |
| --- | --- | --- |
| que legal revis*; legal revis*; legal debe; legal tiene; legal todavía | el equipo jurídico | aviso |
| kick-off; kickoff; call; calls; meeting; meetings; slot; slots | arranque, llamada, reunión, hueco | error |
| target; targets; KPI; KPIs | objetivo, indicador | aviso |

## Redundancias

| Evita | Usa | Nivel |
| --- | --- | --- |
| volver a repetir; prever con antelación; antecedentes previos; actualmente en vigor | repetir, prever, antecedentes, en vigor | error |
| período de tiempo; periodo de tiempo; plazo de tiempo; lapso de tiempo | periodo, plazo, lapso | error |
| totalmente gratis; completamente gratis; planes futuros; colofón final; participación activa | gratis, planes, colofón, participación | error |

## Ortografía

| Evita | Usa | Nivel |
| --- | --- | --- |
| sólo | solo | error |
| éste; ésta; éstos; éstas; ése; ésa; ésos; ésas; aquél; aquélla; aquéllos; aquéllas | sin tilde | error |
| guión; guiónes | guion | error |
| período; períodos | periodo | error |
| nº; núm. | n.º | error |

## Sinónimos que no se mezclan

El revisor avisa si un texto usa dos palabras del mismo grupo, porque el lector puede creer que son dos cosas. Los grupos ocupan una línea, las palabras se separan con `;` y las formas de una misma palabra, con comas.

- comprobar, compruebe*, comprueba*, comprobad*; verific*; corrobor*
- eliminar, elimin*; borrar, borra, borre, borrad*; suprim*
- solicitud, solicitudes; petición, peticiones; instancia, instancias
- enviar, envía*, envíe*, enviad*; remitir, remite*, remita*, remitid*; mandar, manda, mande, mandad*
- plantilla; empleado, empleados, empleada, empleadas; trabajador, trabajadores, trabajadora*; colaborador, colaboradores, colaboradora*
- importe, importes; cuantía, cuantías
- incidencia, incidencias; incidente, incidentes

## Siglas conocidas

Estas siglas no se desarrollan. Añade las que tus lectores ya conocen.

- API; CSV; DNI; HTML; HTTP; IA; ITV; IVA; JSON; NIF; PDF; PIN; SMS; SQL; URL; VPN

## Nombres protegidos

El revisor no mira estos nombres de productos y funciones. Añade los de tu organización, separados con `;`.

- Life Sciences Cloud; Service Cloud; Sales Cloud; Experience Cloud; Health Cloud; Marketing Cloud; Data Cloud; Google Cloud
- Connected App; Connected Apps; External Client App; External Client Apps; Org Template

## Explicaciones fijas

Usa siempre estas palabras, porque una explicación aproximada puede cambiar un derecho. «Explicar» es conservar el término y poner la explicación entre paréntesis. «Sustituir» es escribir solo la explicación. No es una lista de errores: el revisor no la mira. Pide a tu servicio jurídico que la valide antes de usarla en notificaciones reales.

| Término | Qué hacer | Explicación |
| --- | --- | --- |
| días hábiles | explicar | no cuentan los sábados, los domingos ni los festivos |
| tener por desistido | explicar | daremos por retirada su solicitud |
| recurso de reposición | explicar | un escrito para pedir al mismo órgano que revise su decisión |
| sede electrónica | explicar | la web oficial para hacer trámites |
| token | explicar, si el lector no es técnico | clave temporal de la sesión |
| improrrogable | sustituir | no se puede ampliar |
| subsanar | sustituir | corregir o completar |

«Desistir» y «renunciar» no son lo mismo. Quien desiste retira su solicitud y puede presentar otra. Quien renuncia abandona el derecho.
