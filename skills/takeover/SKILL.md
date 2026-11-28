---
name: takeover
description: Retoma un hilo, rama, worktree o PR de otro agente o persona desde la fuente real para terminar el objetivo original sin heredar errores ni suposiciones. Usala cuando Franco pida "take over", "takeover" o "retomar" trabajo ajeno; si solo pide poner al día o rebasear PRs viejos, usá modernize.
---

# Takeover

Te hacés cargo de terminar el objetivo original (con las correcciones que Franco haya hecho después), no de defender lo que hizo el otro agente solo porque ya está escrito.

## 1. Leer la fuente y verificar estado

Leé la fuente vos mismo; lo que dice el hilo es contexto, no prueba.

- **Hilo en T3:** leé el hilo y los hijos que importen con `t3_thread_read` en vez de pedirle a Franco que pegue el historial.
- **PR:** comprobá si el repo es Origin o GitHub según **PRs** en las instrucciones globales y leé descripción, hilos de revisión y checks (`origin pr view <n> --comments`, `origin pr thread list <n> --comments`, `origin pr checks <n>`; en GitHub, los equivalentes de `gh pr`).
- **Código real:** verificá rama, último commit, worktree y cambios sin commitear.

Antes de editar nada: `git fetch` y fijate si `main` u otro PR o hilo ya resolvió lo mismo. Si ya está resuelto, decilo y frená. Si las correcciones de Franco dejaron el objetivo ambiguo o contradictorio, preguntale antes de tocar código.

## 2. Rama, worktree y autoría

- Si la rama es de otro agente terminado y está sana, seguí sobre ella. Si está rota o desviada de fondo, empezá una rama nueva desde `origin/main` y traé solo lo que sirva.
- Si hay cambios sin commitear en un worktree activo, o la rama pertenece a una persona o a otro agente en curso, no pises ni reescribas su rama sin permiso: trabajá en una rama o worktree propio. Si el trabajo es de una persona, mantené su autoría en git y nombrala en el reporte.
- Si el traspaso cae sobre un PR viejo o desactualizado respecto de `main`, evaluá si sigue teniendo sentido con `modernize`.

## 3. Comprobar y seguir

Comprobá vos el fallo original y el flujo real en vez de dar por buenas pruebas del hilo anterior: un test verde con mocks no prueba lo que ve el equipo.

Si Franco también pidió `full-send` o `full-stop`, seguí con esa skill usando lo reconstruido como base del Acuerdo.

## Reporte

Cerrá con qué heredaste (y qué descartaste o corregiste), qué cambiaste, cómo lo comprobaste (y qué quedó sin comprobar) y qué falta decidir.
