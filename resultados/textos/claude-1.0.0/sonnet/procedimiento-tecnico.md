# Instalar acme-cli

Con esta guía instalas acme-cli, la interfaz de línea de comandos (CLI) interna, y compruebas que funciona.

## Antes de empezar

- Node 20 o una versión posterior.
- Conexión a la VPN.
- Tu cuenta de empresa.

## Pasos

1. Ejecuta `npm install -g @acme/cli`. No uses `sudo`, porque rompe los permisos.
2. Ejecuta `acme login`. Se abre el navegador.
3. Entra con tu cuenta de empresa.
4. Ejecuta `acme doctor`.

## Comprobar el resultado

Si `acme doctor` muestra todo en verde, la instalación está terminada.

## Si algo falla

- **Error `E_CERT`:** no estás en la VPN. Conéctate a la VPN.

## Ten en cuenta

El token caduca a las 8 horas. Después, tienes que ejecutar `acme login` otra vez.
