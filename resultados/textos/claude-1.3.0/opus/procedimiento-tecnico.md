# Instalar acme-cli

Con esta guía instalas acme-cli, la herramienta interna de línea de comandos, y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Conexión a la VPN
- Tu cuenta de empresa

## Pasos

1. No uses `sudo` en este paso, porque rompe los permisos. Ejecuta `npm install -g @acme/cli`.
2. Ejecuta `acme login`, que abre el navegador.
3. En el navegador, inicia sesión con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

Todo lo que muestra `acme doctor` sale en verde.

## Si algo falla

- **Error `E_CERT`:** no estás en la VPN. Conéctate y ejecuta otra vez `acme doctor`.

## Ten en cuenta

El token dura 8 horas. Después, inicia sesión otra vez con `acme login`.
