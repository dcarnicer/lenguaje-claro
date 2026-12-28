# Instalar acme-cli

Con esta guía instalas la interfaz de línea de comandos (CLI) interna y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Estar conectado a la VPN
- Tu cuenta de empresa

## Pasos

1. No uses `sudo` en la instalación, porque rompe los permisos. Instala el CLI con `npm install -g @acme/cli`.
2. Ejecuta `acme login`. Se abre el navegador: entra con tu cuenta de empresa.
3. Ejecuta `acme doctor`.

## Comprobar el resultado

Todas las comprobaciones de `acme doctor` salen en verde. Entonces ya tienes el CLI instalado.

## Si algo falla

- Si `acme doctor` da el error `E_CERT`, no estás conectado a la VPN. Conéctate a la VPN y repite el paso 3.

## Ten en cuenta

El token (clave temporal de la sesión) dura 8 horas. Cuando caduque, vuelve a ejecutar `acme login`.
