# Revisión — tanda `forma-de-trabajar`

Skills revisadas: `full-send`, `full-stop`, `sol-loop`, `council`, `takeover`.
Vara aplicada: `docs/guia-de-prompting.md` (secciones 1–4) y `global/GLOBAL.md`.

---

## `full-send`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** Reescribí la `description` en tercera persona con qué hace, cuándo dispara y cuándo no (`full-stop` o sin permiso explícito). Eliminé duplicaciones con `global/GLOBAL.md` (campos del Acuerdo y regla de no mergear en local) y con `file-pr`/`babysit-pr` (rebase previo, línea de prueba, detalles internos del watcher), y alineé los títulos del reporte al español de `global/GLOBAL.md` (`Bloqueado en mí`, `Cambiado`, `Encontrado` — antes estaban en inglés). Desacoplé la mención fija a `browser-harness` (navegador aún pendiente) y sumé a **Puerta** la verificación de capturas cuando el cambio es visible para alinear con `babysit-pr` y `file-pr`.
- **Vínculos agregados o corregidos:** Se mantienen en orden `grilling` → `sol-loop`/`council` → `file-pr` → `babysit-pr` (y `full-stop` en "Cuándo frenar"); se agregó `diagnosing-bugs` en **Prueba** para bugs sin causa conocida.
- **Dudas:** Ninguna bloqueante. Queda pendiente correr la prueba empírica de disparo de la descripción (checklist #3 de la guía).

---

## `full-stop`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** Mejoré la `description` con qué hace, la nota real de Franco ("Full stop." de énfasis al final) y contraste explícito con `full-send`. Reemplacé el enlace relativo no portable `[full-send](../full-send/SKILL.md)` por el nombre de la skill `full-send`, agregué explícitamente que el Acuerdo lleva **Al terminar: full stop**, y reemplacé la ristra de "Nunca..." sueltos por límites claros entre lo que hace solo y lo que queda reservado a Franco (con el motivo). Conservé íntegro el chequeo de `--disable-auto`, los tres estados de entrega y la línea final de cierre.
- **Vínculos agregados o corregidos:** Corregido el enlace a `full-send` (sin ruta relativa) y explicitada la cadena `sol-loop`/`council`, `file-pr` y `babysit-pr`.
- **Dudas:** Pendiente la prueba empírica de disparo (checklist #3).

---

## `sol-loop`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** Conservé intacta la mecánica exacta de T3 (`orchestrator_capabilities`, `delegate_task` fresco con `role: "review"`, `mode: "async"`, `clientRequestId` por ronda, `childThreadId` solo almacenamiento, no sustituir modelo, brief de Ronda 1, presupuesto 3/5 y línea de resumen en el PR) y el idioma inglés. Reescribí la `description` en inglés con qué hace, cuándo dispara y cuándo usar `council` en su lugar; reemplacé la lista fija y desactualizada de repos Origin (`DashboardM, alumni-panel, pedro-brain`) por la referencia a `origin repo view --json mirrorStatus` de `global/GLOBAL.md`; condensé la intro al resultado y criterio de cierre, nombré `task_cancel` en reintentos y agregué el porqué breve a las restricciones clave.
- **Vínculos agregados o corregidos:** Confirmados `full-send` y `full-stop`; agregados `council` (en la descripción) y `file-pr` (ubicación de la línea de revisión en la descripción del PR).
- **Dudas:** Queda en inglés toda la skill incluida la descripción (antes solo la descripción estaba en español y el cuerpo en inglés); confirmar si Franco prefiere la descripción en español o así en inglés. Pendiente prueba empírica de disparo (checklist #3).

---

## `council`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** Corregí la referencia vencida a `GPT-6.1 Sol` (tres ocurrencias) para tomar el trío desde la sección **Modelos** de `global/GLOBAL.md` resolviendo el GPT Sol más reciente vía `orchestrator_capabilities` (con `GPT-6.2 Sol` solo como ejemplo de salida). Amplié la `description` con qué hace, cuándo la llaman `full-send`/`full-stop` y cuándo preferir `sol-loop`. Alineé la mecánica de T3 con `sol-loop` (`role: "review"`, `mode: "async"`, `clientRequestId`, sin `t3_thread_send`, no editar archivos durante una ronda, rondas 2+ enfocadas en pendientes y diff nuevo) y agregué qué hacer ante desacuerdo persistente o fin de presupuesto.
- **Vínculos agregados o corregidos:** Agregados `full-send`, `full-stop`, `sol-loop`, `leaving-pr-comments` (al responder comentarios previos del PR) y `file-pr` (ubicación de la tabla en la descripción del PR).
- **Dudas:** Pendiente prueba empírica de disparo (checklist #3).

---

## `takeover`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** Reescribí la `description` con qué hace, disparadores y contraste con `modernize`. Resolví la contradicción interna entre "seguí sobre la rama original si está sana" y "ni cambies la rama del otro sin permiso" separando ramas de agentes terminados vs worktrees activos o ramas de personas/agentes en curso. Sumé freno ante objetivo ambiguo tras correcciones posteriores de Franco y referencié **PRs** de `global/GLOBAL.md` para Origin/GitHub manteniendo intactos todos los comandos (`t3_thread_read`, `origin pr view/thread list/checks`, `gh pr`, `git fetch`).
- **Vínculos agregados o corregidos:** Mantenidos `full-send` y `full-stop`; agregado `modernize` para PRs viejos o desactualizados heredados.
- **Dudas:** Pendiente prueba empírica de disparo (checklist #3).

---

## Problemas que cruzan varias skills (y hallazgos en la tanda de PRs, sin editar)

1. **Modelo vencido `GPT-6.1 Sol` en la tanda de PRs:** `skills/file-pr/SKILL.md` (línea 64) y `skills/leaving-pr-comments/SKILL.md` (línea 19) todavía nombran `GPT-6.1 Sol` como ejemplo. Conviene actualizarlos o alinearlos con `global/GLOBAL.md` ("el GPT Sol más reciente" / `GPT-6.2 Sol`).
2. **Contradicción sobre `link_pull_request` en Origin:** `skills/file-pr/SKILL.md` (línea 127) indica sin matices vincular con `link_pull_request` en T3, mientras `skills/babysit-pr/SKILL.md` (líneas 23–24) advierte que T3 rechaza `link_pull_request` y `watch_pull_request` en PRs de Origin. Conviene unificar esa regla en la tanda de PRs.
3. **Posible herramienta inexistente en `babysit-pr`:** `skills/babysit-pr/SKILL.md` (línea 27) menciona `t3_background_wait`. En el set actual de herramientas MCP de T3 Code no existe una herramienta con ese nombre; conviene verificar si existe en algún harness o reemplazar por el mecanismo real de espera en segundo plano.
4. **Duplicación de detección Origin/GitHub:** `skills/file-pr/SKILL.md` (líneas 8–13) repite la regla `origin repo view --json mirrorStatus` que ya vive en `global/GLOBAL.md` (línea 62), y `babysit-pr`/`modernize` remiten a `file-pr` en vez de a `global/GLOBAL.md`.
5. **Referencia a `browser-harness` con navegador pendiente:** `skills/file-pr/SKILL.md` (línea 110) depende explícitamente de `browser-harness` para subir capturas en Origin; revisar cuando Franco defina la sección **Navegador** de `global/GLOBAL.md`.
6. **Pruebas de disparo (checklist #3):** Ninguna de las cinco skills de `forma-de-trabajar` tiene corrida aún la batería de 20 frases (positivas y casi-aciertos) recomendada en `docs/guia-de-prompting.md`.
