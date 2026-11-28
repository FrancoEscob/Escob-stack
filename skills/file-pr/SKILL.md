---
name: file-pr
description: Abrir un PR corto y claro. Usala cuando Franco pida abrir, crear o subir un PR, o cuando full-send o full-stop lleguen a ese paso.
---

# File PR

## Origin o GitHub

Fijate quién tiene el repo: `origin repo view --json mirrorStatus`. Si dice
`no-mirror` u `outbound`, es Origin: usá `origin pr`. Cualquier otra cosa, o
si `origin` no lo encuentra, es GitHub: usá `gh pr`. Los flags son casi los
mismos.

## Antes de abrir

Fijate si la rama ya tiene un PR (`origin pr list --head <rama> --json
number,url` / `gh pr list --head <rama>`). Si existe, actualizalo en vez de
abrir otro.

`git fetch` y rebase sobre `origin/main`. Revisá el diff contra la base: tiene
que tener solo lo de esta tarea, sin trabajo de otro agente.

## Título

Los PRs se mergean con squash y el título queda como commit en `main`. Seguí
el estilo del repo: mirá los últimos mergeados (en DashboardM,
`feat(área): …` en español). Que diga por qué importa, en humano:

MAL

> ❌ perf(server): negociar permessage-deflate en el websocket

BIEN

> ✅ perf(server): mensajes del websocket 70% más livianos

## Descripción

Empezá con el problema, como lo contó Franco o como lo vería el equipo, y
después la solución en una o dos frases. No arranques con la lista de lo que
tocaste:

MAL

> ❌ Se sacó el filtro por `owner_id` de `getAgendas` y se agregó `setterScope` en `lib/agendas.js`, `app/agendas/page.js` y el test.

BIEN

> ✅ Los setters veían las agendas de los demás. Ahora cada uno ve solo las suyas.

Después, lo que tengas:

- **Capturas (obligatorio si el cambio se ve):** antes y después, una al lado
  de la otra. Si no hay "antes" (pantalla o pieza nueva), solo lo que se
  agregó. Ver "Capturas" abajo.
- **Acuerdo:** cada punto de "Cómo sé que está bien" con ✅ o ❌.
- **Cómo lo probé:** una línea, con el link del preview cuando esté.
- **Revisión:** la línea de `sol-loop` o la tabla de `council`.
- **Hilo:** el link del hilo de T3, si lo tenés.

Terminá con quién lo hizo: `Hecho con <modelo> en <harness>.` Sumá los
subagentes que escribieron parte del cambio, por ejemplo `Hecho con Claude
Opus 5.5 en Claude Code; GPT-6.1 Sol escribió el arreglo de fechas.` Usá el
nombre que reporta el harness. Si no lo sabés, nombrá solo el harness, sin
adivinar el modelo. Si el harness ya pone su propia firma, que quede una sola
línea de autoría, y que diga el modelo.

Antes de abrirlo, revisá título, descripción, citas y adjuntos por secretos y
datos privados: tokens, teléfonos o emails de leads, montos de clientes.

## Capturas

Todo PR que cambie algo que alguien ve (una pantalla, un correo, un PDF, un
widget, un texto) lleva capturas en la descripción. Un PR sin nada visible
(refactor, backend, scripts) no las lleva: decilo en una línea ("Sin cambios
visibles").

- **Antes:** la pantalla tal como está en producción o en `main`.
- **Después:** la misma pantalla con el cambio, en local o en el preview del PR.
- **Sin antes:** si es algo nuevo, solo el después, con una frase de qué es.
- Mismo encuadre y mismo tamaño en las dos, para que se vea la diferencia. Si
  importa el móvil, sumá también una a 390 px de ancho.
- En tabla de dos columnas:
  `| Antes | Después |` / `|---|---|` / `| ![antes](url) | ![después](url) |`
- Sacalas con el navegador de T3 (`preview_*`) o con Playwright. Si la
  pantalla pide login, usá una cuenta de prueba (las instrucciones del proyecto dicen cuál).
- **Nada privado:** sin teléfonos, emails ni datos de leads o alumnos reales.
  Usá datos de prueba o tapalos antes de subir.
- **Cómo subirlas, sin navegador:** las imágenes van a la rama `capturas-pr`
  del mismo repo, que no comparte historia con el código y nunca se mergea.
  Desde una carpeta temporal, para no tocar tu checkout:

  ```sh
  T=$(mktemp -d); URL=$(git remote get-url origin)
  git clone -q --depth 1 --branch capturas-pr "$URL" "$T" 2>/dev/null || {
    git init -q "$T"; git -C "$T" switch -q --orphan capturas-pr
    git -C "$T" remote add origin "$URL"; }
  mkdir -p "$T/pr-<n>" && cp antes.png despues.png "$T/pr-<n>/"
  git -C "$T" add -A && git -C "$T" commit -qm "Capturas del PR #<n>"
  git -C "$T" push -q origin capturas-pr && git -C "$T" rev-parse HEAD
  ```

  En la descripción, cada imagen con el commit que imprimió el último comando
  (no el nombre de la rama, así el link no cambia):
  `https://github.com/<dueño>/<repo>/blob/<commit>/pr-<n>/antes.png?raw=true`.
  Se ve para cualquiera con acceso al repo, también privado (probado). Pasá
  las capturas a JPG o achicalas si pesan más de 500 KB. En Origin no está
  probado: si la imagen no se ve, subila desde el editor web del PR con
  browser-harness (`DOM.setFileInputFiles` sobre el `input[type=file]`).
  Comprobá siempre que se ven abriendo el PR.
- Si no podés sacarlas (no hay preview, no levanta en local), no lo ocultes:
  poné "Capturas: pendientes, porque …" y avisá a Franco.

## Abrir

Abrí un PR real, no draft, así corre Bugbot:

- Origin: `origin pr create --title "…" --body-file <archivo> --status open --push`.
  Sin `--status open` queda en draft.
- GitHub: `gh pr create --title "…" --body-file <archivo>`.

Sacá la URL de `--json url`, nunca la armes a mano. Si el cambio depende de
otro PR abierto, apilalo (`--stack-on <n>` en Origin) en vez de apuntar a la
rama del otro.

En T3, vinculá el PR al hilo con `link_pull_request`. Si Franco también pidió
cuidarlo, seguí con `babysit-pr`.

No dejes comentarios aparte salvo que sirvan a lo que pidió Franco. Si hace
falta uno, usá `leaving-pr-comments`.
