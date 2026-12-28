# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

Necesitas:

- Node 20 o una versión posterior
- Conexión a la VPN
- Cuenta de empresa

## Pasos

1. Atención: no uses `sudo` para instalar, porque rompe los permisos. Instala acme-cli con `npm install -g @acme/cli`.
2. Ejecuta `acme login`. Se abre el navegador: entra con tu cuenta de empresa.
3. Ejecuta `acme doctor`.

## Comprobar el resultado

Si `acme doctor` muestra todo en verde, la instalación está lista.

## Si algo falla

- **`E_CERT`:** no estás conectado a la VPN. Conéctate y vuelve a ejecutar `acme doctor`.

## Ten en cuenta

El token dura 8 horas. Cuando caduque, vuelve a ejecutar `acme login`.
