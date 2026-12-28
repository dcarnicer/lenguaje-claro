# Instalar el CLI interno (acme-cli)

Con esta guía instalas acme-cli y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Estar conectado a la VPN
- Tu cuenta de empresa

## Pasos

1. No uses `sudo` en este paso, porque rompe los permisos. Instala el CLI con `npm install -g @acme/cli`.
2. Ejecuta `acme login`, que abre el navegador.
3. En el navegador, entra con la cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

Si todos los resultados de `acme doctor` salen en verde, la instalación está terminada.

## Si algo falla

Si aparece el error `E_CERT`, es que no estás en la VPN. Conéctate a la VPN.

## Ten en cuenta

El token dura 8 horas. Después, tienes que iniciar sesión otra vez con `acme login`.
