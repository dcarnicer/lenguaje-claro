# Instalar acme-cli

Con esta guía instalas `acme-cli`, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas Node 20 o una versión posterior y conexión a la VPN.

## Pasos

1. Ejecuta `npm install -g @acme/cli`. No uses `sudo`, porque rompe los permisos.
2. Ejecuta `acme login`. Se abre el navegador.
3. Entra con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

Todo lo que muestra `acme doctor` aparece en verde.

## Si algo falla

Si aparece el error `E_CERT`, no estás en la VPN. Conéctate a la VPN y repite el comando que ha fallado.

## Ten en cuenta

El token dura 8 horas. Cuando caduque, ejecuta `acme login` otra vez.
