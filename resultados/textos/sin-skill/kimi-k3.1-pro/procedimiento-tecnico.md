# Guía rápida para instalar y configurar `acme-cli`

## Requisitos previos

Antes de empezar, comprueba que cumples estos dos requisitos:

- Tienes **Node.js 20 o una versión posterior**.
- Estás conectado a la **VPN de la empresa**.

## 1. Instala el CLI interno

Ejecuta en la terminal:

```bash
npm install -g @acme/cli
```

**No uses `sudo` con este comando**, porque rompe los permisos.

## 2. Inicia sesión

Ejecuta:

```bash
acme login
```

Se abrirá el navegador. Inicia sesión con tu **cuenta de empresa**.

## 3. Comprueba que todo funciona

Ejecuta:

```bash
acme doctor
```

Si todas las comprobaciones aparecen en verde, la instalación y la configuración están listas.

## Solución de problemas y duración de la sesión

- **Error `E_CERT`:** significa que no estás conectado a la VPN. Conéctate a ella y vuelve a ejecutar `acme doctor`.
- **Sesión caducada:** el token dura **8 horas**. Cuando caduque, ejecuta `acme login` otra vez para iniciar sesión de nuevo.
