# Instalar acme-cli

Con esta guía instalas la interfaz de línea de comandos (CLI) interna acme-cli y compruebas que funciona.

## Antes de empezar

Necesitas Node 20 o una versión posterior y estar conectado a la VPN.

## Pasos

1. Ejecuta `npm install -g @acme/cli`. No uses `sudo`, porque rompe los permisos.
2. Ejecuta `acme login`. Se abre el navegador; entra con tu cuenta de empresa.
3. Ejecuta `acme doctor`.

## Comprobar el resultado

`acme doctor` muestra todo en verde.

## Si algo falla

Si `acme doctor` muestra el error `E_CERT`, no estás conectado a la VPN. Conéctate a la VPN y vuelve a ejecutar `acme doctor`.

## Ten en cuenta

El token (la clave temporal de la sesión) dura 8 horas. Cuando caduque, ejecuta `acme login` otra vez.
