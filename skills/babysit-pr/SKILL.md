---
name: babysit-pr
description: Cuidar un PR mientras lo revisan Bugbot, el preview y los checks. Usala cuando Franco pida vigilar, cuidar o "babysit" un PR, o cuando full-send o full-stop lleguen a ese paso.
---

# Babysit PR

En los repos de Franco, Cursor Bugbot revisa cada PR y Vercel arma un preview.
Ayudan, aunque no siempre tienen razón. Para saber si el repo es de Origin
(`origin pr`) o de GitHub (`gh pr`), ver `file-pr`.

## Esperar

Nunca escribas tu propio watcher, bucle de polling ni `sleep`. Un solo
watcher por PR.

Primero atendé lo que ya está: checks, hallazgos de Bugbot y comentarios.
Después:

- **GitHub en T3:** `watch_pull_request` con la URL del PR y terminá el turno.
  T3 te despierta cuando falla un check, pasan los requeridos, alguien comenta
  o revisa, o hay conflicto. Fuera de T3: `gh pr checks <n> --watch`.
- **Origin:** T3 todavía no reconoce sus PRs (`link_pull_request` y
  `watch_pull_request` los rechazan), y `origin pr watch` falla con la cuenta
  de Franco ("sync watch access is restricted"). Corré `origin pr checks <n>
  --watch` en segundo plano: termina cuando se asientan los checks (Bugbot es
  uno) y sale 0 si todo pasó. Esperalo con `t3_background_wait` (en Claude
  Code, el aviso de fin del comando o Monitor). No avisa de comentarios
  nuevos: cuando termina, leé los hilos.

Reglas del watcher:

- **Solo el hilo dueño del PR lo vigila.** Si sos un hijo delegado (un
  revisor, una ronda de Sol, cualquier `delegate_task`), nunca lo vigiles.
- **Un aviso es una noticia, no una decisión de merge.** Revisá la puerta vos.
- **Al entregar, trabarte o preguntar, dejá de vigilar primero**
  (`unwatch_pull_request`, o cortá el comando que espera los checks). Un hilo vigilado
  queda en "Working" y no le llega a Franco al inbox. Un merge o un cierre
  cortan la vigilancia solos.
- Después de cada push volvé a esperar.
- Si un aviso no necesita nada, terminá el turno sin mensaje. Nunca escribas
  "sigo esperando".

## Leer el PR

- Checks: `origin pr checks <n>` (sale 0 si todo pasó, 1 si algo falló, 8 si
  sigue corriendo). El log de un job: `--log <job>`. Vercel y Bugbot linkean a
  su página en `detailsUrl` (`--json name,status,conclusion,detailsUrl`).
- Hallazgos y comentarios: `origin pr thread list <n> --unresolved --comments`
  y `origin pr view <n> --comments`. El comentario de Vercel con el link del
  preview figura como hilo sin resolver: no es un hallazgo.
- Qué le falta para mergear: `origin pr requirements <n>`. También avisa si
  está mal apilado o si su rama ya está contenida en otra.

## Revisiones

Actuá solo sobre checks y comentarios más nuevos que tu último push.
Verificá cada hallazgo de Bugbot contra el código antes de tocar nada. Bugbot
también deja un resumen con nivel de riesgo en la descripción: si dice
**High Risk**, leelo entero.

Arreglá los hallazgos reales y los checks rotos. Distinguí una falla del repo
de una de infraestructura (Vercel caído, un timeout).

Si un hallazgo es falso o no vale la pena, contestá en su hilo con la razón y
recién después resolvelo:

```
origin pr thread reply <cth_…> <n> --body-file <archivo>
origin pr thread resolve <cth_…> <n>
```

Todo comentario en nombre de Franco va con `leaving-pr-comments`.

Abrí el preview con la cuenta de prueba y mirá el cambio: es la prueba más
directa de UI. Si el cambio se ve, el PR no está listo hasta que su
descripción tenga las capturas de antes y después (cómo sacarlas y subirlas:
"Capturas" en `file-pr`). Si faltan, sacalas y subilas vos. Si de verdad no
se pueden sacar, la descripción dice por qué y se lo decís a Franco al
entregar.

Mantené el PR del tamaño que pide el objetivo. Las revisiones lo agrandan de a
un arreglo barato por vez. Arreglá bugs reales del caso pedido. Rechazá el
resto con la razón por escrito y anotalo como pendiente: tests de más,
defensas para casos que no importan, compatibilidad extra, mejoras chicas de
velocidad. Preferí el arreglo que borra o achica código.

## Base y merge

Vigilá `main` y hacé rebase cuando haga falta. Antes de decir que está listo,
fijate vos si quedó atrasado y si tiene las capturas que pide el cambio.

Si otro PR deja a este obsoleto, dejá de vigilar, avisale a Franco y preguntá
antes de cerrarlo, salvo que te haya autorizado a cerrar.

Si no cambió nada, no comentes. Pará cuando pase la puerta de `full-send`
sobre el último head. Mergeá solo si Franco lo pidió ("full send"); si no,
avisá que está listo. Justo antes de mergear: `git fetch` y mirá el PR de
nuevo. Nunca mergees si está atrasado, si tiene conflictos o si entraron a
`main` commits que tocan estos archivos después del último verde. En ese caso:
rebase, push y esperá el verde otra vez.
