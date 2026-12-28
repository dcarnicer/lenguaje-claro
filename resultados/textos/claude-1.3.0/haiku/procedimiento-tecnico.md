# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Estar conectado a la VPN
- Tu cuenta de empresa

## Pasos

1. No uses sudo, porque rompe los permisos. Ejecuta `npm install -g @acme/cli`.
2. Ejecuta `acme login` y entra con tu cuenta de empresa en el navegador que se abre.
3. Ejecuta `acme doctor`.

## Comprobar el resultado

`acme doctor` muestra todo en verde. Con eso, la instalación está lista.

## Si algo falla

- **Error `E_CERT`:** no estás conectado a la VPN. Conéctate y vuelve a ejecutar `acme doctor`.

## Ten en cuenta

El token (clave temporal de la sesión) dura 8 horas. Cuando caduque, ejecuta `acme login` otra vez.
