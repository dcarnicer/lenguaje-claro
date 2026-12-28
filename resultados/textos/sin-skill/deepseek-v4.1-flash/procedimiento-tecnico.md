# Guía de instalación y uso de acme-cli

Guía para instalar y comprobar el CLI interno `acme-cli`.

## Antes de empezar

- Tener instalado Node.js 20 o superior.
- Estar conectado a la VPN.
- Tener a mano tu cuenta de empresa para iniciar sesión.

## 1. Instalar el CLI

```bash
npm install -g @acme/cli
```

No ejecutes la instalación con `sudo`: puede romper los permisos.

## 2. Iniciar sesión

```bash
acme login
```

Se abrirá el navegador. Entra con tu cuenta de empresa.

## 3. Comprobar la instalación

```bash
acme doctor
```

Si todo aparece en verde, ya está: el CLI está listo para usarse.

## Si aparece el error `E_CERT`

Significa que no estás conectado a la VPN. Conéctate a la VPN y vuelve a ejecutar `acme doctor`.

## Caducidad de la sesión

El token dura 8 horas. Cuando caduque, tendrás que ejecutar `acme login` de nuevo.
