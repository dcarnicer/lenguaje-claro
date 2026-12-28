# Instalar `acme-cli`

Con esta guía instalas `acme-cli`, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas Node 20 o una versión posterior y conexión a la VPN.

## Pasos

1. Ejecuta `npm install -g @acme/cli`. No uses `sudo` con este comando, porque rompe los permisos.
2. Ejecuta `acme login`. Se abrirá el navegador.
3. Inicia sesión con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

`acme doctor` muestra todo en verde.

## Si algo falla

Si `acme doctor` muestra el error `E_CERT`, no estás conectado a la VPN. Conéctate a la VPN y vuelve a ejecutar `acme doctor`.

## Ten en cuenta

El token (clave temporal de la sesión) dura 8 horas. Cuando caduque, ejecuta `acme login` otra vez.
