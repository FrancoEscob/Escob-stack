# Revisión: `texto-investigacion-decisiones`

Evaluación de 2 skills propias (`unslop`, `research`, editadas en su lugar) y 7 de terceros (`diagnosing-bugs`, `grilling`, `grill-me`, `grill-with-docs`, `to-questionnaire`, `watch-video`, `social-fetch`, solo recomendación sin editar archivos) contra [docs/guia-de-prompting.md](../guia-de-prompting.md) y [global/GLOBAL.md](../../global/GLOBAL.md).

---

## Skills propias (editadas)

### `unslop`
- **Veredicto:** ajustada.
- **Qué se cambió y por qué:**
  - Se sacó `disable-model-invocation: true` (campo no portable de Claude Code que además impedía que Claude cargara la skill cuando `global/GLOBAL.md` le pide pasar textos publicados por `unslop`) y se reemplazó `"Must always apply."` por una descripción acotada a texto para otras personas (PRs, commits, docs, posts, mensajes a clientes/equipo) o limpieza pedida explícitamente, excluyendo respuestas casuales de chat, notas internas y código. Así `GLOBAL.md` dispara el paso de publicación y la skill no se activa de más en cada turno.
  - Se agregó criterio de terminado, guardia contra sobre-corrección (evitar frases cortadas o adjetivos "calmados" al sacar palabras de relleno), soporte explícito para equivalentes en español manteniendo la skill en inglés, y se flexibilizó la regla de guiones para no prohibir paréntesis (contradecía el estilo de Franco y generaba coma-splices en Claude). Se quitó la nota heredada de "Rule numbers are stable ids" y los huecos en la numeración tras verificar con grep que ninguna skill del pack cita números de regla.
- **Vínculos agregados o corregidos:** se agregó en la descripción la frontera con `visual-cognitive-load` (microcopy de pantallas durante diseño de UI).
- **Dudas:** ninguna. *(Nota para pruebas de disparo: validar con 8-10 frases positivas como "armá la descripción del PR" o "limpiá este mail para clientes" y 8-10 negativas como "arreglá este bug" o "explicame qué hace esta función".)*

### `research`
- **Veredicto:** ajustada.
- **Qué se cambió y por qué:**
  - Se conservaron todas las reglas de la auditoría de 25 usos (fuentes primarias, prensa/blogs/foros como pista, verificación de números/fechas/precios/plazos, separación hecho/inferencia/hueco, y no lanzar otro subagente si ya sos el subagente).
  - Se afinó la regla de subagentes explicando el motivo (delegar desde una sesión principal con trabajo paralelo para no llenar el contexto, pero hacer directo una consulta chica de una página sin trabajo paralelo, evitando sobre-delegación en modelos nuevos). Se sumó fecha de lectura y marcado de páginas sin fecha en la regla 3, una sección explícita `Done when` verificable, y se movió la atribución MIT a un comentario al pie para dejar la primera pantalla 100% operativa.
- **Vínculos agregados o corregidos:** se agregaron `social-fetch` (posts o hilos puntuales) y `watch-video` (charlas/demos/videos oficiales) tanto en la frontera negativa de la descripción como en `Related skills`; se aclaró que `anthropic-skills:deep-research` es una skill externa opcional fuera del pack.
- **Dudas:** ninguna.

---

## Skills de terceros (solo recomendación, no editadas)

### `diagnosing-bugs`
- **Veredicto:** recomendación para terceros — **mantener con ajuste menor en `description` de `sources.json`**.
- **Análisis y por qué:** el cuerpo de Matt Pocock es sólido (redactar secretos, loop rápido y reproducible, minimizar caso, hipótesis falsables, logs etiquetados `[DEBUG-...]`, rama de performance, limpieza). La `description` actual en `sources.json` ya resuelve bien lo principal (qué hace, cuándo usarla y cuándo saltearla si la causa ya se conoce), pero tiene dos detalles mejorables: la segunda frase (`reports something broken/throwing/failing/slow and the cause is unknown`) puede disparar las 6 fases ante un stack trace trivial donde leer el error alcanza, y cita frases literales solo en inglés (`"diagnose"/"debug this"`).
- **Descripción sugerida en `sources.json`:**
  `"Diagnosis loop for hard bugs and performance regressions whose root cause is not obvious yet. Use when asked to diagnose or debug a failure, or when something is broken, throwing, failing, or slow and reading the error does not reveal why. Skip when the cause is already identified (by a review, error, or another agent): write a failing test and fix it directly."`
- **Vínculos:** ninguno roto (menciona `GLOSSARY.md` condicionado a si existe).
- **Dudas:** `scripts/hitl-loop.template.sh` es interactivo en bash por diseño (último recurso humano) y en Windows requiere Git Bash o WSL; no bloquea mantenerla.

### `grilling`
- **Veredicto:** recomendación para terceros — **evaluar internalizarla como propia (preferido) o cambiar `description` en `sources.json` y aclarar prioridad en `GLOBAL.md`**.
- **Análisis y por qué:** el método del árbol de decisiones y la frontera por rondas es muy valioso, pero hoy contradice directamente a `global/GLOBAL.md` ("Grilling"): `grilling` pide preguntar toda la frontera de una vez (`Ask the whole frontier in one round`), usa emojis decorativos (`❓`, `➡️`) y empuja a despachar un subagente por cada hecho a consultar; `GLOBAL.md` fija tope de 5 preguntas por tanda, las 3 categorías (mías / arquitectura con ADR / implementación en "Decidí yo") y cierre con Acuerdo. Según `docs/guia-de-prompting.md`, cuando dos archivos se contradicen el modelo elige uno al azar. Además la descripción actual solo nombra frases `'grill'` en inglés.
- **Opciones concretas:**
  1. *(Recomendada)* Hacer una `grilling` propia que combine el árbol/frontera de Matt con las reglas de Franco y el Acuerdo, y sacar esas 14 líneas de procedimiento de `GLOBAL.md` (que hoy se cargan en todas las sesiones aunque no haya grilling).
  2. Si queda en `sources.json`, actualizar `description` a: `"Interview the user in rounds to stress-test a plan, decision, or idea before building. Use when asked to grill, ask clarifying questions, or align on requirements before touching code; follow the Grilling and Acuerdo rules in global instructions. Not for questions another person must answer (use to-questionnaire)."` y agregar en `GLOBAL.md` que sus reglas (en particular el tope de 5 preguntas y sin emojis) prevalecen sobre el formato de la skill.
- **Vínculos:** conviene enlazar la frontera con `to-questionnaire` (entrevistar a Franco vs armar cuestionario para otra persona).
- **Dudas:** decidir si se internaliza como propia o se mantiene sincronizada con `mattpocock/skills`.

### `grill-me`
- **Veredicto:** recomendación para terceros — **sacarla**.
- **Análisis y por qué:** son 7 líneas que solo hacen `Call the Skill tool with "grilling".` con `disable-model-invocation: true`. La tool `Skill` y ese campo solo existen en Claude Code: en Codex, Antigravity y Grok no funcionan (y Antigravity ya trae su propio slash command `/grill-me`). No aporta nada sobre invocar `grilling` directo.
- **Vínculos:** si se saca, actualizar `global/GLOBAL.md` (línea 36) y `README.md` (línea 22).
- **Dudas:** solo tendría sentido conservarla si Franco tiene el reflejo fijo de escribir `/grill-me` en Claude Code y acepta que no funciona en los otros agentes.

### `grill-with-docs`
- **Veredicto:** recomendación para terceros — **sacarla**.
- **Análisis y por qué:** está rota en este pack. Su único cuerpo es `Call the Skill tool twice, for "grilling" and "domain-modeling".`, pero **`domain-modeling` no existe en el pack** y la tool `Skill` solo existe en Claude Code. Además `README.md` (línea 22) describe mal qué hace ("leyendo antes la documentación del repo", cuando en realidad intenta crear ADRs y glosario), y guardar ADRs en `docs/adr/` ya está cubierto por `global/GLOBAL.md` (línea 43) durante cualquier grilling.
- **Vínculos:** al sacarla, eliminar sus menciones en `global/GLOBAL.md` (línea 36) y `README.md` (línea 22).
- **Dudas:** ninguna.

### `to-questionnaire`
- **Veredicto:** recomendación para terceros — **queda tal cual (opcional: ajustar `description` en `sources.json`)**.
- **Análisis y por qué:** es una skill corta (54 líneas), muy bien escrita, con "Done when" claro en los 3 pasos, buena separación ("Grill the send, not the subject") y plantilla concreta. Dos salvedades menores: trae `disable-model-invocation: true` (y `allow_implicit_invocation: false` en `agents/openai.yaml`), por lo que en Claude Code y Codex solo corre cuando Franco la invoca explícitamente, y guarda `to-questionnaire-<slug>.md` en el directorio actual (ojo si se ejecuta dentro de un repo de código).
- **Descripción opcional en `sources.json`:** `"Turn a decision or gap the user cannot answer alone into a Markdown discovery questionnaire for someone else (teammate, client, vendor) to fill in async or in a meeting. Use when questions must go to a third party; for interviewing the user themselves, use grilling."`
- **Vínculos:** frontera natural con `grilling`; como el cuestionario lo lee otra persona, pasa por `unslop` vía `GLOBAL.md`.
- **Dudas:** confirmar si Franco prefiere que siga siendo solo invocación manual o si quiere que el agente pueda activarla solo (en cuyo caso no alcanza con `description` en `sources.json` porque upstream mantiene `disable-model-invocation: true`).

### `watch-video`
- **Veredicto:** recomendación para terceros — **mantener, pero reemplazar `description` en `sources.json`**.
- **Análisis y por qué:** el cuerpo conserva conocimiento práctico difícil de deducir (evitar `en.*` en `yt-dlp` por 429, `--merge-output-format mp4`, limpieza de VTT con captions repetidos, detección de loops de alucinación de Whisper, pin de `av>=17,<18` para `faster-whisper`, doble pasada visual en ventanas de bugs) y `yt-dlp` + `ffmpeg` ya están instalados en este Linux. Sin embargo, su `description` actual tiene 950 caracteres y mete ruido que no aplica al pack de Franco (`MLX-Whisper` de Apple Silicon, `second-brain`, sintaxis `/watch-video` y rutas de trabajo). En el cuerpo también arrastra menciones a 6 skills inexistentes, `brew install`, `Claude vision` y un modelo viejo (`gemini-3.5-flash`).
- **Descripción sugerida en `sources.json`:**
  `"Extract transcript, visual key moments, or multimodal analysis from a video (YouTube, Loom, Vimeo, Riverside, Zoom, X/IG/TikTok video, or local MP4/MOV). Use when asked to watch, transcribe, summarize, or find key moments in a video. For a social post's text and engagement without analyzing video content, use social-fetch."`
- **Vínculos:** enlaza bien con `social-fetch` (existe en el pack), pero en el cuerpo y en Step 9 nombra 6 skills que **no existen** en el pack (`second-brain`, `/decide`, `project-manager`, `slide-deck`, `jab-hook`, `skillify`) y le pide al agente ofrecer guardar en `SecondBrain` al final de cada corrida.
- **Dudas:** si el ofrecimiento de `second-brain` o el sesgo macOS/Gemini 3.5 molestan en el uso real, más adelante conviene adaptarla a propia (como se hizo con `research`).

### `social-fetch`
- **Veredicto:** recomendación para terceros — **cambiar `description` en `sources.json` ahora y reevaluar cuando se defina el navegador (hoy funciona solo a medias)**.
- **Análisis y por qué:** **depende de `agent-browser`, que hoy no está instalado** (y en `global/GLOBAL.md` la sección `Navegador` sigue `PENDIENTE`). Sin `agent-browser` ni API keys pagas (`SCRAPECREATORS_API_KEY` / `APIFY_API_TOKEN`):
  - **Andan gratis:** Bluesky, Mastodon, Hacker News y Reddit (vía `curl` + `jq` / shreddit `/svc`).
  - **X (Twitter):** Strategy 1 apunta a `bird-search` dentro de un plugin de Claude (`last30days`) inexistente + cookies manuales + macOS Keychain, y Strategy 2 es `agent-browser` (no instalado). Solo funciona gratis si el agente pesca la mención escondida de `api.fxtwitter.com` dentro de Strategy 4 en `references/strategies.md`.
  - **LinkedIn:** `agent-browser` es la única vía gratis, así que hoy falla por completo sin key paga.
  - **Instagram / TikTok / Threads:** solo tags Open Graph por `curl` (suelen bloquearse y no traen texto/métricas completas).
  Además su `description` actual tiene 856 caracteres, cita `/social-fetch`, menciona `agent-browser` y nombra 3 skills inexistentes (`deep-research`, `jab-hook`, `business-brainstorm`).
- **Descripción sugerida en `sources.json`:**
  `"Fetch a social media post or thread by URL (X, LinkedIn, Instagram, TikTok, Bluesky, Reddit, Mastodon, Threads, Hacker News) and return normalized author, text, engagement, and media data. Use when asked to read, pull, or cite a social post. For what is said or shown inside a video, use watch-video."`
- **Vínculos:** enlaza bien con `watch-video` (existe en el pack), pero nombra skills/plugins inexistentes en este pack (`deep-research`, `jab-hook`, `business-brainstorm`, `second-brain`, `swipe-save`, plugin `last30days`).
- **Dudas:** si Franco decide no instalar `agent-browser` ni contratar ScrapeCreators/Apify, conviene sacarla o reemplazarla por una skill propia chica centrada en las APIs gratis (`fxtwitter`, Bluesky, Mastodon, HN, Reddit) + el navegador que elija.

---

## Problemas que cruzan varias skills

1. **Contradicción directa entre `global/GLOBAL.md` y `grilling` (y lugar del procedimiento):** `GLOBAL.md` fija tope de 5 preguntas, 3 categorías de decisión y Acuerdo, mientras `skills/grilling/SKILL.md` pide preguntar toda la frontera en una tanda con emojis `❓`/`➡️`. Al mismo tiempo, `GLOBAL.md` carga 14 líneas de procedimiento de grilling en todos los hilos. Internalizar `grilling` como propia resuelve la contradicción y aligera `GLOBAL.md`.
2. **Vínculos rotos en skills de terceros y en `README.md`:** `grill-with-docs` depende de `domain-modeling` (inexistente) y `README.md` la describe mal; `watch-video` y `social-fetch` referencian `second-brain`, `/decide`, `project-manager`, `slide-deck`, `jab-hook`, `skillify`, `deep-research`, `business-brainstorm`, `swipe-save` y el plugin `last30days` (ninguno está en el pack). *(Ninguna skill de esta tanda menciona `ask-franco` ni `pedro-ops`.)*
3. **Portabilidad entre agentes y sistemas operativos:** `disable-model-invocation: true` (campo solo de Claude Code) sigue en `grill-me`, `grill-with-docs` y `to-questionnaire`; `grill-me` y `grill-with-docs` llaman a `Skill` tool (solo Claude Code); `watch-video` y `social-fetch` usan `/comando`, asumen macOS (`brew`, `MLX-Whisper`, `~/.zshenv`, Keychain) y `watch-video` asume `Claude vision` y `gemini-3.5-flash`.
4. **Dependencia del navegador sin definir:** `social-fetch` (y por extensión `watch-video` para metadatos de X/IG/TikTok) asume `agent-browser`, que no está instalado y figura pendiente en `GLOBAL.md`.
5. **Entrada huérfana en `sources.lock.json`:** `unslop` ya es skill propia (no está en `sources.json`), pero `sources.lock.json` todavía conserva una entrada vieja apuntando a `~/Projects/skills/unslop`. Conviene limpiarla para evitar confusión.
6. **Pruebas de disparo pendientes:** ninguna de las 9 skills tiene aún batería de frases positivas y casi-aciertos (Checklist #3 de `docs/guia-de-prompting.md`) corrida contra los modelos actuales.
