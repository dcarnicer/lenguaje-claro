# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Conexión a la VPN

## Pasos

1. No uses `sudo` en este paso, porque rompe los permisos. Ejecuta `npm install -g @acme/cli`.
2. Ejecuta `acme login`. Se abre el navegador.
3. Entra con tu cuenta de empresa en el navegador.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

`acme doctor` muestra todo en verde.

## Si algo falla

- **Error `E_CERT`:** no estás en la VPN. Conéctate a la VPN y repite el comando.

## Ten en cuenta

El token dura 8 horas. Después, ejecuta `acme login` otra vez.
