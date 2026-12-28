# Instalar `acme-cli`

Con esta guía instalas `acme-cli`, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas Node 20 o una versión posterior y tener conexión a la VPN.

## Pasos

1. Ejecuta `npm install -g @acme/cli`. No uses `sudo`, porque rompe los permisos.
2. Ejecuta `acme login`. Este comando abre el navegador.
3. Inicia sesión en el navegador con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

El comando `acme doctor` muestra todo en verde.

## Si algo falla

Si aparece el error `E_CERT`, significa que no te has conectado a la VPN. Conéctate a la VPN y vuelve a ejecutar el comando.

## Ten en cuenta

El token dura 8 horas. Después, debes iniciar sesión otra vez con `acme login`.
