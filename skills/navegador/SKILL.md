---
name: navegador
description: Cómo usar un navegador desde un agente con agent-browser, en Linux o Windows, sin tocar las ventanas de Franco. Usala cuando una tarea necesite abrir páginas, iniciar sesión en un sitio de Franco (Vercel, Meta, Google, GitHub, GoHighLevel), hacer clic o llenar formularios, sacar capturas o verificar en un navegador real lo que construiste.
---

# Navegador

`agent-browser` maneja su propio navegador, invisible por defecto. Nunca usa el Chromium de Franco, así que no le abre pestañas, no le roba el foco y funciona igual en Linux y en Windows. Antes de usarlo por primera vez en una sesión, leé su guía: `agent-browser skills get core`.

## Qué perfil usar

- **Verificar lo que construiste** (localhost, un preview, una página pública): sin perfil, con una sesión propia: `agent-browser --session <nombre-de-tu-tarea> open <url>`.
- **Un sitio con la sesión de Franco**: usá una copia de un perfil maestro del agente. Hay dos: `work` (Meta, Google, Vercel, GitHub) y `ttshop` (GoHighLevel y las cuentas de TT SHOP). Cada tarea trabaja sobre su propia copia, porque dos navegadores no pueden abrir el mismo perfil a la vez:

  ```sh
  python3 <esta-skill>/scripts/perfil.py abrir work     # imprime la sesión y la carpeta de la copia
  agent-browser --session <sesion> --profile "<copia>" open https://vercel.com/dashboard
  python3 <esta-skill>/scripts/perfil.py cerrar <sesion> # al terminar, siempre
  ```

- Si el sitio pide iniciar sesión, no lo hagas vos ni pidas contraseñas: decile a Franco qué sitio y qué perfil, y que corra `python3 <esta-skill>/scripts/perfil.py login <perfil> <url>`. Se abre una ventana visible, inicia sesión una vez y queda guardado para todas las tareas siguientes en esa máquina (en cada compu se hace una vez). Lo que una copia renueva no vuelve al maestro: si una sesión vence, se repite el login.

## Cómo trabajar

- El ciclo es `open` → `snapshot -i` (la página como texto con un código por elemento, `@e1`) → acción sobre un código (`click @e3`, `fill @e5 "texto"`) → `snapshot -i` de nuevo para comprobar. Los códigos cambian cuando cambia la página.
- Si un clic falla porque algo tapa el elemento, sacá lo que tapa (un cartel de cookies, un modal) y reintentá; no fuerces el clic.
- Para verificar pantallas: `screenshot --full`, `diff screenshot --baseline <antes.png>`, `a11y` (problemas de accesibilidad), `errors --clear` y `console`.
- En el modo con datos de Franco, solo hacé lo que pide la tarea: nada de enviar, comprar, publicar o borrar sin que lo haya pedido.
- Cerrá siempre tu sesión al terminar (`perfil.py cerrar` o `agent-browser --session <sesion> close`).

## Dentro de T3

Para una mirada rápida a algo que estás construyendo, el navegador integrado de T3 (herramientas `preview_*`) alcanza y no necesita nada de esto.

## Si de verdad hace falta el Chromium de Franco

Solo si la tarea es sobre algo que él tiene abierto en su navegador y te lo pidió: `agent-browser --cdp 9222 ...` se engancha a su Chromium (Linux, con `chromium-cdp`). Abre la pestaña en su ventana y le saca el foco, así que avisale antes y cerrá lo que abras.
