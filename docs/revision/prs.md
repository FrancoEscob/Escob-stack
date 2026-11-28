# Revisión de skills: tanda `prs`

Skills revisadas contra `docs/guia-de-prompting.md` (sección 4) y `global/GLOBAL.md`: `file-pr`, `babysit-pr`, `modernize`, `leaving-pr-comments`.

Nota sobre el punto 3 de la checklist: no se corrieron pruebas automáticas de disparo (20 frases x 3 corridas) en esta pasada; las descripciones quedaron ajustadas en tercera persona con qué hace en los primeros 200 caracteres, cuándo usarla y cuándo no para no pisarse entre sí ni con `takeover`.

---

## `file-pr`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** saqué la sección duplicada de detección Origin vs GitHub (ya vive en `global/GLOBAL.md`, sección **PRs**), puse criterios claros de terminado y límites de autonomía en la primera pantalla, y corregí el choque con `babysit-pr` aclarando que `link_pull_request` en T3 es solo para GitHub porque T3 rechaza PRs de Origin. Conservé intactos la exigencia de capturas de antes y después y el método de la rama huérfana `capturas-pr` con enlace por commit, aclarando qué carpeta usar si el PR todavía no tiene número y dejando el navegador neutro. También actualicé la descripción a tercera persona con alcance negativo, cambié `MAL`/`BIEN` por `Mal:`/`Bien:` y actualicé el ejemplo `GPT-6.1 Sol` a `GPT-6.2 Sol`.
- **Vínculos agregados o corregidos:** remite a las secciones **PRs** y **Escribir** (`unslop`) de las instrucciones globales; mantiene los enlaces a `babysit-pr`, `leaving-pr-comments`, `sol-loop`, `council`, `full-send` y `full-stop`, y agrega el límite frente a `modernize` en la descripción.
- **Dudas:** el respaldo para subir imágenes en Origin menciona `browser-harness` (`DOM.setFileInputFiles`) junto a `preview_act` (`upload`); cuando Franco defina la sección **Navegador** de `global/GLOBAL.md`, conviene actualizar esa línea.

## `babysit-pr`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** conservé intacta la mecánica exacta de espera (`watch_pull_request` en T3 para GitHub, `gh pr checks --watch` fuera de T3 y `origin pr checks --watch` en segundo plano para Origin) y la exigencia de preview y capturas antes de dar un PR por listo. Agregué criterios propios de "Listo cuando" y límites de autonomía arriba para que la skill funcione sola sin depender de leer `full-send`, sumé los comandos equivalentes de `gh` en "Leer el PR", agregué motivo a las prohibiciones y formulé la espera del comando en segundo plano de Origin de modo portable para que no se trabe en harnesses sin `t3_background_wait`.
- **Vínculos agregados o corregidos:** reemplacé el desvío a `file-pr` para detectar Origin/GitHub por la sección **PRs** de las instrucciones globales (dejando `file-pr` solo para **Capturas**); agregué el pase a `modernize` cuando `main` divergió mucho y conviene reevaluar el PR; mantiene enlaces a `leaving-pr-comments`, `full-send`, `full-stop` y `sol-loop`.
- **Dudas:** confirmar si `t3_background_wait` sigue siendo el nombre real de herramienta en T3 con Claude Code o Codex (en harnesses como Antigravity las tareas en segundo plano notifican solas y esa herramienta no existe); quedó formulado de forma portable sin borrar el nombre.

## `modernize`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** la base conceptual ya era muy sólida; agregué criterios explícitos de terminado por cada veredicto (triaje, **CLOSE**/**REWORK**, **MODERNIZE**) y bloque de autonomía arriba, y saqué repeticiones con `global/GLOBAL.md` (detección Origin/GitHub y reglas generales de reporte). Sumé los comandos equivalentes con `gh`, la sintaxis explícita `--force-with-lease=<rama>:<sha-anterior>` con su motivo, y afiné la descripción para separarla de `babysit-pr` y `takeover`.
- **Vínculos agregados o corregidos:** reemplacé el desvío a `file-pr` para Origin/GitHub por la sección **PRs** de las instrucciones globales; agregué el pase a `babysit-pr` tras pushear un PR modernizado si Franco quiere vigilarlo hasta el verde; mantiene `leaving-pr-comments` y nombra `takeover` en el límite negativo de la descripción.
- **Dudas:** ninguna.

## `leaving-pr-comments`

- **Veredicto:** ajustada
- **Qué cambié y por qué:** reescribí la descripción en tercera persona indicando qué hace, cuándo usarla y cuándo no (sin "siempre"), y puse arriba cuándo está terminado y cuándo corresponde comentar (evitando avisos vacíos de estado). Conservé exacta la plantilla `> [!NOTE]` con el robot y el uso de `--body-file`, actualicé el ejemplo `GPT-6.1 Sol` a `GPT-6.2 Sol` y recorté consejos generales de estilo que ya cubre `global/GLOBAL.md` (**Criterio** y **Escribir**).
- **Vínculos agregados o corregidos:** remite a las secciones **PRs** y **Escribir** (`unslop`) de las instrucciones globales y a `babysit-pr` como contexto típico de respuesta a hilos; mantiene `file-pr` para la autoría de la descripción del PR.
- **Dudas:** ver punto 1 de problemas transversales abajo.

---

## Problemas que cruzan varias skills

Verificados contra el estado actual del repo (incluidos los cambios ya hechos por la tanda paralela en `full-send`, `full-stop`, `sol-loop`, `council`, `takeover`, `unslop` y `global/GLOBAL.md`, que ya resolvieron la exigencia de capturas en la puerta de `full-send`, el enlace relativo en `full-stop`, `GPT-6.1 Sol` en `council`, la detección de Origin en `sol-loop`/`takeover` y `disable-model-invocation` en `unslop`):

1. **`global/GLOBAL.md` (línea 65) vs `leaving-pr-comments`:** `GLOBAL.md` resume el encabezado de comentarios en PR como `"🤖 <modelo> respondiendo en nombre de Franco"` sin mencionar el bloque `> [!NOTE]`. Como la línea 64 ya manda a `leaving-pr-comments`, no hay contradicción directa, pero un agente que comente sin abrir la skill puede dejar la línea suelta sin el `> [!NOTE]`.
2. **Sección `Navegador` pendiente en `global/GLOBAL.md`:** `file-pr` todavía conserva `browser-harness` (`DOM.setFileInputFiles`) como respaldo para subir imágenes en Origin; cuando Franco defina el navegador definitivo, conviene actualizar esa referencia.
3. **Pruebas de disparo pendientes (checklist #3):** falta correr las pruebas de disparo (frases positivas y casi-aciertos entre `file-pr`, `babysit-pr`, `modernize`, `leaving-pr-comments` y `takeover`) en los agentes donde se instalan.
4. **Convención de `t3_background_wait` entre harnesses:** `babysit-pr` lo nombra para esperar `origin pr checks --watch` en segundo plano dentro de T3; conviene verificar si en la versión actual de T3 esa herramienta sigue existiendo o si alcanza con el aviso nativo del comando en segundo plano en todos los harnesses.
