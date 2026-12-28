# Guía de instalación de `acme-cli`

Esta guía explica cómo instalar y configurar la herramienta interna de línea de comandos (`acme-cli`).

## Requisitos previos

- **Node.js 20 o superior** instalado en tu equipo.
- Estar conectado a la **VPN de la empresa**.

## Pasos de instalación

1. **Instala el paquete globalmente:**

   ```bash
   npm install -g @acme/cli
   ```

   > **Importante:** No ejecutes este comando con `sudo`, ya que altera los permisos y provoca errores.

2. **Inicia sesión:**

   ```bash
   acme login
   ```

   Se abrirá una ventana en tu navegador para que accedas con tu cuenta corporativa.

3. **Comprueba la configuración:**

   ```bash
   acme doctor
   ```

   Si todas las comprobaciones aparecen en verde, la herramienta ya está lista para usarse.

## Uso diario y solución de problemas

- **Caducidad de la sesión:** El token de acceso dura **8 horas**. Cuando caduque, vuelve a ejecutar `acme login`.
- **Error `E_CERT`:** Si al ejecutar `acme doctor` (u otro comando) recibes el error `E_CERT`, significa que no estás conectado a la VPN. Conéctate a la VPN y vuelve a intentarlo.
