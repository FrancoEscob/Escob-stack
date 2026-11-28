---
name: takeover
description: Usala si Franco pide "take over", "takeover" o "retomá" un hilo, rama, worktree o PR de otro agente o persona.
---

# Takeover

Te hacés cargo de terminar el objetivo original. No defiendas lo que hizo el
otro agente solo porque ya está hecho.

Leé la fuente vos mismo. En T3, leé el hilo con `t3_thread_read` (y los hijos
que importen); nunca le pidas a Franco que lo pegue. Si es un PR, leé
descripción, hilos de revisión y checks (`origin pr view <n> --comments`,
`origin pr thread list <n> --comments`, `origin pr checks <n>`; en GitHub, con
`gh`). Leé también las
correcciones que Franco le hizo después. Llevá el traspaso al código real:
rama, último commit, worktree y cambios sin commitear. Lo que dice el hilo es
contexto, no prueba.

Antes de seguir: `git fetch` y fijate si `main` u otro hilo ya resolvió lo
mismo. Si ya está resuelto, decilo y no sigas.

Seguí sobre la rama original si está sana. Si no, empezá una nueva desde
`origin/main` y traé lo que sirva. No pises trabajo ajeno sin commitear ni
cambies la rama del otro sin permiso. Si es de una persona, mantené su autoría
en git y nombrala en el reporte.

Comprobá vos el fallo original y el flujo real. Un test verde con mocks no
prueba lo que ve el equipo. Decí qué quedó sin comprobar.

Si Franco también dijo "full send" o "full stop", seguí con esa skill.

Reportá qué heredaste, qué cambiaste, cómo lo comprobaste y qué falta decidir.
