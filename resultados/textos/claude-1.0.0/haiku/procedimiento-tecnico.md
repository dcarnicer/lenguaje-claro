# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas Node 20 o una versión posterior y estar conectado a la VPN.

## Pasos

1. Instala el paquete con `npm install -g @acme/cli`. No uses `sudo` en este paso, porque rompe los permisos.
2. Inicia sesión con `acme login`. Se abre el navegador: entra con tu cuenta de empresa.
3. Ejecuta `acme doctor`.

## Comprobar el resultado

Si `acme doctor` muestra todo en verde, la instalación está lista.

## Si algo falla

Si aparece el error `E_CERT`, no estás conectado a la VPN. Conéctate y vuelve a ejecutar `acme doctor`.

## Ten en cuenta

El token (clave temporal de la sesión) dura 8 horas. Después, tendrás que volver a iniciar sesión con `acme login`.
