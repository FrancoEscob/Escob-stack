---
name: babysit-pr
description: Cuida un PR abierto mientras corren Bugbot, el preview de Vercel y los checks, atendiendo hallazgos y rebaseando hasta dejarlo listo. Usala cuando Franco pida vigilar, cuidar o "babysit" un PR, o en ese paso de full-send o full-stop. No para abrir un PR nuevo (file-pr) ni para evaluar si un PR viejo sigue sirviendo (modernize).
---

# Babysit PR

Cuida un PR abierto hasta dejarlo listo para mergear, en Origin (`origin pr`) o GitHub (`gh pr`) según la sección **PRs** de las instrucciones globales. En los repos de Franco, Cursor Bugbot revisa cada PR y Vercel arma un preview: ayudan, aunque no siempre tienen razón.

**Listo cuando (sobre el último commit del PR):**
- Los checks requeridos están en verde, incluido el build y preview de Vercel.
- Bugbot terminó y cada hallazgo está arreglado o contestado con su razón y resuelto.
- Ninguna persona pidió cambios sin resolver.
- Si el cambio se ve: lo miraste en el preview con la cuenta de prueba y la descripción tiene las capturas de antes y después (o explica por qué faltan).
- La rama está al día con `main` (sin conflictos ni commits nuevos en `main` que toquen estos archivos después del último verde) y el repo marca que se puede mergear (`origin pr requirements <n>` sin bloqueos o `gh pr view <n> --json mergeable`).
- Si corre dentro de `full-send` o `full-stop`, también se cumple su puerta antes de mergear o entregar.

**Autonomía:** arreglá hallazgos reales, fallas del repo y rebases sobre `main`, contestá y resolvé falsos positivos con `leaving-pr-comments`, y sacá/subí capturas faltantes sin preguntar. Mergear queda reservado a Franco, salvo que corra `full-send` (sección **PRs** de las instrucciones globales). Frená, dejá de vigilar y preguntá si otro PR dejó obsoleto a este (no cierres sin permiso), si el arreglo cambia el alcance o si no podés resolver un bloqueo.

## Esperar

Usá un solo watcher por PR y no escribas bucles de polling ni `sleep`: queman contexto y chocan con los avisos del harness.

Primero atendé lo que ya está pendiente (checks, hallazgos de Bugbot y comentarios). Después esperá según dónde viva el PR:

- **GitHub en T3:** llamá a `watch_pull_request` con la URL del PR y terminá el turno. T3 te despierta cuando falla un check, pasan los requeridos, alguien comenta o revisa, o aparece un conflicto. Fuera de T3: `gh pr checks <n> --watch`.
- **Origin:** T3 todavía no reconoce sus PRs (`link_pull_request` y `watch_pull_request` los rechazan), y `origin pr watch` falla con la cuenta de Franco ("sync watch access is restricted"). Corré `origin pr checks <n> --watch` en segundo plano: termina cuando se asientan los checks (Bugbot es uno) y sale 0 si todo pasó. Esperalo con el mecanismo de segundo plano de tu harness (`t3_background_wait` en T3 cuando esté disponible; en Claude Code, el aviso de fin del comando o Monitor; en harnesses con notificación automática, terminá el turno sin polling). No avisa de comentarios nuevos: cuando termina, leé los hilos.

Reglas del watcher:

- **Solo el hilo dueño del PR lo vigila.** Un hijo delegado (revisor, ronda de `review-loop`, cualquier `delegate_task`) no vigila el PR, para evitar watchers duplicados e hijos colgados.
- **Un aviso es una noticia, no una decisión de merge.** Verificá siempre los criterios de "Listo cuando" antes de darlo por cerrado o mergear.
- **Antes de entregar, trabarte o preguntar, dejá de vigilar** (`unwatch_pull_request`, o cortá el comando que espera los checks). Un hilo vigilado queda en "Working" y no le llega a Franco al inbox. Un merge o un cierre cortan la vigilancia solos.
- Después de cada push volvé a esperar.
- Si un aviso no requiere acción, terminá el turno sin escribir nada para no ensuciar el hilo con mensajes de "sigo esperando".

## Leer el PR

- **Checks:** `origin pr checks <n>` (sale 0 si todo pasó, 1 si algo falló, 8 si sigue corriendo; `--log <job>` trae el log). En GitHub: `gh pr checks <n>`. Vercel y Bugbot linkean a su página en `detailsUrl` (`--json name,status,conclusion,detailsUrl`).
- **Hallazgos y comentarios:** `origin pr thread list <n> --unresolved --comments` y `origin pr view <n> --comments` (en GitHub: `gh pr view <n> --comments`). El comentario de Vercel con el link del preview figura en Origin como hilo sin resolver: no es un hallazgo.
- **Requisitos de merge:** `origin pr requirements <n>` (también avisa si está mal apilado o si la rama ya está contenida en otra). En GitHub: `gh pr view <n> --json mergeable,reviewDecision`.

## Revisiones y preview

Actuá solo sobre checks y comentarios más nuevos que tu último push. Verificá cada hallazgo de Bugbot contra el código real antes de tocar nada. Bugbot también deja un resumen con nivel de riesgo en la descripción: si dice **High Risk**, leelo entero.

- Arreglá hallazgos reales y checks rotos del repo; distinguilos de fallas de infraestructura (Vercel caído, timeout).
- Si un hallazgo es falso o queda fuera de alcance, contestá en su hilo con la razón usando `leaving-pr-comments` y recién después resolvelo (en Origin):

  ```sh
  origin pr thread reply <cth_…> <n> --body-file <archivo>
  origin pr thread resolve <cth_…> <n>
  ```

- **Preview y capturas:** abrí el preview con la cuenta de prueba y comprobá el cambio visualmente. Si cambia algo que se ve, el PR no está listo hasta que su descripción tenga las capturas de antes y después (ver **Capturas** en `file-pr`). Si faltan, sacalas y subilas vos; si de verdad no se pueden sacar, dejá el motivo en la descripción y avisale a Franco al entregar.
- **Cuidá el alcance:** las revisiones agrandan el PR de a un arreglo barato por vez. Arreglá bugs reales del objetivo pedido y preferí soluciones que borren o achiquen código. Rechazá con la razón por escrito (y anotá como pendiente) tests de más, defensas para casos irrelevantes, compatibilidad extra o micro-optimizaciones.

## Base y cierre

Vigilá `main` y rebaseá (`--force-with-lease`) cuando quede atrasado. Si `main` cambió mucho y dudás de si el PR sigue teniendo sentido o conviene rehacerlo, pasá a `modernize`.

Si otro PR deja a este obsoleto, dejá de vigilar, avisale a Franco y preguntá antes de cerrarlo (salvo autorización previa).

Si no cambió nada, no comentes en el PR. Cuando se cumpla "Listo cuando":

- Si Franco no pidió `full-send`: dejá de vigilar y avisá que está listo para mergear.
- Si corre `full-send`: justo antes de mergear, corré `git fetch` y mirá el PR de nuevo. No mergees si quedó atrasado, tiene conflictos o entraron a `main` commits que tocan estos archivos después del último verde (rompería `main` con código no probado junto); en ese caso, rebaseá, pusheá y esperá el verde otra vez.
