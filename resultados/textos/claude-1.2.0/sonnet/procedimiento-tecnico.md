# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Conexión a la VPN
- Tu cuenta de empresa

## Pasos

1. No uses `sudo` en este paso, porque rompe los permisos. Instala acme-cli con `npm install -g @acme/cli`.
2. Ejecuta `acme login`. Se abre el navegador.
3. En el navegador, entra con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

Si todo va bien, `acme doctor` lo muestra todo en verde.

## Si algo falla

- **Error `E_CERT`:** no estás en la VPN. Conéctate a la VPN.

## Ten en cuenta

El token dura 8 horas. Después, tienes que ejecutar `acme login` otra vez.
