---
name: navegador
description: Cómo usar un navegador desde un agente, en el Chromium ya abierto de Franco (con el perfil correcto y sin robarle el foco) o en uno propio invisible. Usala cuando una tarea necesite un sitio donde Franco ya tiene sesión (GoHighLevel, Stripe, Vercel, Meta, Google, WhatsApp), abrir páginas, hacer clic, llenar formularios, sacar capturas o verificar lo que construiste.
---

# Navegador

| La tarea | Qué usar |
| --- | --- |
| Pide una cuenta (o la app se abre con Google) | El Chromium de Franco, con `scripts/pestana.mjs` |
| No pide cuenta: página pública, localhost | `agent-browser`, con su navegador propio e invisible |

Google no deja iniciar sesión en el navegador de pruebas: no lo intentes. Si aparece un login, pasá al Chromium de Franco. El navegador de T3 (`preview_*`) no se usa.

## El Chromium de Franco

### Qué perfil

| Perfil | Para qué |
| --- | --- |
| `Work` | Casi todo. Es el que va si no hay una razón para otro. |
| `TTSHOP` | Lo de TT SHOP. |
| `fran` | Lo de su cuenta fran@, y nada más. |

Si el proyecto o Franco no lo aclaran, usá `Work`. Si el sitio muestra otra cuenta o pide iniciar sesión, probá los otros perfiles antes de preguntarle.

### Cómo

El script abre una ventana tuya en el **espacio de trabajo 9**, en el perfil que pediste (lo comprueba, y lo abre si estaba cerrado). Franco sigue en lo suyo sin ver saltar nada, y si quiere mirar va al 9.

```sh
S=<esta-skill>/scripts/pestana.mjs
node $S buscar whatsapp                       # ¿ya está abierto en alguna ventana?
node $S abrir TTSHOP https://…               # dice el perfil y el id de tu pestaña
node $S js <id> 'document.body.innerText'     # leer
node $S clic <id> 'texto=Guardar'             # o un selector CSS
node $S escribir <id> '#nombre' 'Texto'
node $S captura <id> captura.png
node $S cerrar <id>                           # al terminar, siempre
```

- Usá los ids que te dio `abrir`. Una pestaña de Franco se toca solo si lo pide él o la lista de sitios de abajo.
- Antes de actuar, mirá en la página qué cuenta o subcuenta está abierta. Después de cada clic, leé o capturá para comprobar.
- Hacé solo lo que pide la tarea: nada de enviar, comprar, publicar o borrar sin que lo haya pedido.
- **Nunca `agent-browser --cdp` ni `--auto-connect` con su Chromium.** Probado el 21/12/2026 con la 0.45: se engancha a cualquier pestaña de Franco, y si le fijás la tuya la trae al frente.
- Si el puerto 9222 no responde, su Chromium se abrió sin él: Franco lo cierra y corre `chromium-cdp`.

### Particularidades por sitio

Cuando Franco te corrija algo de un sitio, agregá acá una línea para que no se repita (el repo es público: sin datos de clientes ni cuentas).

- **WhatsApp:** solo admite una pestaña; abrir otra le corta la sesión a Franco. `abrir` ya devuelve la que está abierta. Usá esa, no la recargues ni la cierres, y dejala en el chat donde estaba.
- **Google:** no deja iniciar sesión en el navegador de pruebas. Las apps que entran con Google van en su Chromium.

## El navegador propio

Leé su guía la primera vez en la sesión: `agent-browser skills get core`. Con la máquina cargada, corrélo en boat (skill `boat`).

- El ciclo es `agent-browser --session <tarea> open <url>` → `snapshot -i` (la página como texto, con un código por elemento) → `click @e3` o `fill @e5 "texto"` → `snapshot -i` para comprobar. Los códigos cambian cuando cambia la página.
- Si algo tapa un elemento (cookies, un modal), sacalo y reintentá; no fuerces el clic.
- Para verificar pantallas: `screenshot --full`, `diff screenshot --baseline <antes.png>`, `a11y`, `errors` y `console`.
- Cerrá tu sesión al terminar: `agent-browser --session <tarea> close`.

## Sin `chromium-cdp` (Windows)

`scripts/perfil.py` mantiene perfiles propios del agente (`work`, `ttshop`) donde Franco inicia sesión una vez: `perfil.py login <perfil> <url>`, `abrir <perfil>` y `cerrar <sesion>`. En Linux no lo uses.
