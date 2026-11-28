---
name: file-pr
description: "Abre un PR corto y claro en Origin o GitHub, con capturas de antes y después si cambia algo visible. Usala cuando Franco pida abrir, crear o subir un PR, o en el paso de PR de full-send o full-stop. No para vigilar un PR ya abierto (babysit-pr), poner al día uno viejo (modernize) ni comentar en uno (leaving-pr-comments). También cuando pida escribir o mejorar la descripción de un PR."
---

# File PR

Abre o actualiza un PR listo para revisar, en Origin (`origin pr`) o GitHub (`gh pr`) según la sección **PRs** de las instrucciones globales.

**Terminado cuando:** el PR está abierto (no en draft) sobre la base actualizada y contiene solo el diff de esta tarea; título y descripción están en español humano, pasados por `unslop` (sección **Escribir** de las instrucciones globales) y sin secretos ni datos privados; si cambió algo visible, las capturas están subidas y comprobaste que cargan en el PR; si es GitHub en T3, está vinculado al hilo; y devolviste la URL real del PR.

**Autonomía:** hacé solo el fetch, rebase, actualización de un PR existente en la rama, captura y subida de imágenes a `capturas-pr`, apertura del PR y vinculación en T3. Frená y preguntá si el diff mezcla cambios ajenos que no podés separar con seguridad, si un conflicto de rebase implica decidir producto o arquitectura, o si encontrás datos privados que bloquean publicar. Esta skill nunca mergea el PR.

## Antes de abrir

- Comprobá si la rama ya tiene un PR (`origin pr list --head <rama> --json number,url` o `gh pr list --head <rama>`). Si existe, actualizalo en vez de abrir otro.
- Corré `git fetch` y rebaseá sobre `origin/<base>` (por defecto `origin/main`).
- Revisá el diff contra la base: tiene que incluir solo lo de esta tarea, sin trabajo de otro agente.

## Título

Los PRs se mergean con squash y el título queda como commit en `main`. Seguí el estilo de los últimos PRs mergeados del repo (en DashboardM, `feat(área): …` en español). Que diga por qué importa, en lenguaje cotidiano:

Mal:
> ❌ perf(server): negociar permessage-deflate en el websocket

Bien:
> ✅ perf(server): mensajes del websocket 70% más livianos

## Descripción

Arrancá con el problema tal como lo contó Franco o como lo vería el equipo, y la solución en una o dos frases. No abras con la lista de archivos o funciones tocadas:

Mal:
> ❌ Se sacó el filtro por `owner_id` de `getAgendas` y se agregó `setterScope` en `lib/agendas.js`, `app/agendas/page.js` y el test.

Bien:
> ✅ Los setters veían las agendas de los demás. Ahora cada uno ve solo las suyas.

Después, sumá lo que aplique:

- **Capturas (obligatorio si el cambio se ve):** antes y después lado a lado, o solo el después si es una pantalla o pieza nueva. Ver **Capturas** abajo.
- **Acuerdo:** cada punto de "Cómo sé que está bien" con ✅ o ❌.
- **Cómo lo probé:** una línea, con el link del preview cuando esté.
- **Revisión:** la línea de `sol-loop` o la tabla de `council`.
- **Hilo:** el link del hilo de T3, si lo tenés.

Cerrá con la autoría (sección **PRs** de las instrucciones globales): `Hecho con <modelo> en <harness>.` Sumá los subagentes que escribieron parte del cambio, por ejemplo: `Hecho con Claude Opus 5.5 en Claude Code; GPT-6.2 Sol escribió el arreglo de fechas.` Usá el nombre que reporta el harness; si no lo sabés, nombrá solo el harness sin adivinar el modelo. Si el harness agrega su propia firma, dejá una sola línea de autoría que incluya el modelo.

Antes de publicar, revisá título, descripción, citas y adjuntos para no filtrar secretos ni datos privados (tokens, teléfonos o emails de leads, montos de clientes).

## Capturas

Todo PR que cambie algo que alguien ve (pantalla, correo, PDF, widget, texto) lleva capturas en la descripción. Si el PR no cambia nada visible (refactor, backend, scripts), decilo en una línea: `Sin cambios visibles.`

- **Antes:** la pantalla tal como está en producción o en `main`.
- **Después:** la misma pantalla con el cambio, en local o en el preview del PR.
- **Sin antes:** si es algo nuevo, solo el después con una frase de qué es.
- Mismo encuadre y tamaño en ambas para que la diferencia salte a la vista. Si importa el móvil, sumá también una a 390 px de ancho.
- En tabla de dos columnas:
  `| Antes | Después |` / `|---|---|` / `| ![antes](url) | ![después](url) |`
- Sacalas con la herramienta de navegador disponible en tu entorno (por ejemplo `preview_*` en T3 o Playwright). Si la pantalla pide login, usá una cuenta de prueba (las instrucciones del repo dicen cuál).
- **Nada privado:** sin teléfonos, emails ni datos de leads o alumnos reales. Usá datos de prueba o tapalos antes de subir.
- **Cómo subirlas sin navegador:** las imágenes van a la rama huérfana `capturas-pr` del mismo repo, que no comparte historia con el código y no se mergea. Corré esto desde una carpeta temporal para no tocar tu checkout (usá `pr-<n>` si ya sabés el número, o el nombre de la rama si todavía no creaste el PR):

  ```sh
  T=$(mktemp -d); URL=$(git remote get-url origin)
  git clone -q --depth 1 --branch capturas-pr "$URL" "$T" 2>/dev/null || {
    git init -q "$T"; git -C "$T" switch -q --orphan capturas-pr
    git -C "$T" remote add origin "$URL"; }
  mkdir -p "$T/pr-<n>" && cp antes.png despues.png "$T/pr-<n>/"
  git -C "$T" add -A && git -C "$T" commit -qm "Capturas del PR #<n>"
  git -C "$T" push -q origin capturas-pr && git -C "$T" rev-parse HEAD
  ```

  En la descripción, enlazá cada imagen con el commit que imprimió el último comando (no con el nombre de la rama, así el link no se rompe si después cambia `capturas-pr`):
  `https://github.com/<dueño>/<repo>/blob/<commit>/pr-<n>/antes.png?raw=true`

  Funciona para cualquiera con acceso al repo, también en repos privados (probado). Pasá las imágenes a JPG o achicalas si pesan más de 500 KB. En Origin este método no está probado: si la imagen no se ve, subila desde el editor web del PR en el `input[type=file]` con la skill `navegador` (perfil `work`; `agent-browser upload <selector> <archivo>`), o en T3 con `preview_act` y `upload`.

  Después de subirlas y abrir o editar el PR, abrilo y comprobá que las imágenes cargan bien.
- Si realmente no podés sacarlas (no hay preview y no levanta en local), no lo ocultes: escribí `Capturas: pendientes, porque …` en la descripción y avisale a Franco.

## Abrir

Abrí un PR real, no draft, para que corra Bugbot:

- Origin: `origin pr create --title "…" --body-file <archivo> --status open --push` (sin `--status open` queda en draft).
- GitHub: `gh pr create --title "…" --body-file <archivo>`.

Obtené la URL desde la salida del comando (`--json url` o la URL impresa), sin armarla a mano para evitar links rotos si el repo usa Origin o distinto slug. Si el cambio depende de otro PR abierto, apilalo (`--stack-on <n>` en Origin) en vez de apuntar a la rama del otro.

En T3, vinculá el PR al hilo con `link_pull_request` solo si es de GitHub (T3 rechaza PRs de Origin).

Si Franco también pidió cuidarlo, seguí con `babysit-pr`. No dejes comentarios aparte salvo que aporten a lo que pidió Franco; si hace falta uno, usá `leaving-pr-comments`.
