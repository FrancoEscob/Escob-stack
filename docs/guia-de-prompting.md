# Cómo escribirles instrucciones y skills a los modelos nuevos

Leído entre el 22 y el 27 de noviembre de 2026. Actualiza y completa `visual-cognitive-load/research/guias-de-prompting-2026.md` (22/11, solo Anthropic y OpenAI): suma Google, xAI, los estándares compartidos y dónde lee cada agente.

Cómo leerla: lo que no tiene marca sale de una página oficial. **[inferencia]** es lectura nuestra. **[secundaria]** es prensa o blog, solo como pista. Las fuentes que no se pudieron leer están marcadas al final.

**Qué cambió desde el 22/11.** Las páginas de Anthropic siguen diciendo lo mismo y suman detalle: cómo evitar que el agente corte antes de terminar, la frase de «el código es tuyo» y cómo pedir reportes legibles. El post de OpenAI «Rethinking skills and prompts» no muestra fecha y habla de «GPT-5.6 Sol», no de 6.2. OpenAI no tiene una guía aparte para GPT-6.2 Sol: la de 6.2 cubre Astra y Sol juntos. Google y xAI no publicaron una guía general de prompting para Gemini 4 ni para Grok 4.7; lo que hay está más abajo.

---

## 1. Lo que coinciden todos los labs

**1. Escribí solo lo que el modelo no puede deducir.**
Por qué: cada línea compite por la atención del modelo en todas las tareas, aunque no venga al caso. Los archivos largos se cumplen peor: Anthropic dice que los archivos de instrucciones largos «reduce adherence».
Quién lo dice: Anthropic («Claude is already very smart»; un `CLAUDE.md` debería tener «only what Claude couldn't work out from the code itself»). OpenAI («Keep your AGENTS.md lean»). Agent Skills («Would the agent get this wrong without this instruction? If the answer is no, cut it»). xAI (las reglas cortas y concretas se cumplen «more reliably than long ones»). Google («Be precise and direct»).

**2. Decí el resultado y qué cuenta como terminado, no la receta.**
Por qué: los modelos nuevos se toman las recetas viejas al pie de la letra. OpenAI: «overly specific guidance can now hinder results where it previously helped».
Quién lo dice: OpenAI (el resultado, para quién es, el contexto y «what counts as done»). Anthropic («Prefer general instructions over prescriptive steps»; los pasos numerados solo cuando el orden importa). Google, en la guía de Gemini 4 Carbon (acordar «measurable goals and key milestones» antes de una corrida larga y después dejarlo trabajar). Codex («Done when: what should be true before the task is complete»).

**3. Dale una forma de comprobar su trabajo.**
Por qué: con una señal concreta (tests, un script, una captura) el modelo itera solo hasta que pasa, en vez de suponer.
Quién lo dice: Google, en Carbon («give it a concrete signal to check»; armar un script de verificación y medir contra él). OpenAI («terminado» incluye correrlo, mirar el resultado y arreglar fallas). Anthropic y Agent Skills (ciclo de validar, corregir y repetir).

**4. Nombrá los límites: qué hace solo y qué necesita tu OK.**
Por qué: un «preguntá siempre» o un «nunca» suelto frenan trabajo que querías que siguiera. Lo que sí necesita confirmación es lo destructivo o irreversible.
Quién lo dice: Anthropic (un «never» es absoluto para Fable 5.2; una regla de aprobación amplia hizo que retuviera la mitad de sus pedidos de rutina). OpenAI (reemplazar «always ask» por límites; preguntar ante cambios grandes de alcance, bloqueos reales, decisiones del usuario o «before irreversible or destructive actions»). Google (Carbon trabaja solo «while pausing for your confirmation before taking irreversible steps»).

**5. Explicá el motivo en vez de gritar.**
Por qué: con el motivo, el modelo generaliza a casos que no previste. Las MAYÚSCULAS y los «CRITICAL: You MUST» hacen que los modelos nuevos se pasen de rosca.
Quién lo dice: Anthropic («Claude can generalize from the explanation»; cambiar «CRITICAL: You MUST use this tool» por «Use this tool when…»). Google (evitar «unnecessary or overly persuasive language»; ojo: sus plantillas todavía usan «MUST»). OpenAI (revisar el «ask first» enfático heredado).

**6. Al cambiar de modelo, limpiá lo heredado.**
Por qué: las precauciones se acumulan en memorias, notas y archivos de instrucciones, y el modelo nuevo las cumple todas. Muchas compensaban defectos de modelos anteriores.
Quién lo dice: Anthropic (borrar las precauciones cuyo motivo ya no vale y reescribir los absolutos con alcance y motivo). OpenAI (un cambio de modelo es «a good opportunity to clean your house»; pedirle al modelo que audite sus instrucciones). Claude Code trae `/doctor prompt-audit` para eso.

**7. Cargá por partes.**
Por qué: lo que vale siempre va en las instrucciones globales; un procedimiento va en una skill, que se lee solo cuando hace falta; el detalle va en archivos aparte, que se abren cuando se necesitan.
Quién lo dice: todos. Anthropic y Agent Skills (progressive disclosure). OpenAI (el `SKILL.md` como «minimal router»). Google/Antigravity («rule for constraints and invariants», skill para flujos de varios pasos).

**8. Lo que tiene que cumplirse siempre no va en texto.**
Por qué: las instrucciones son contexto, no configuración. Un «siempre corré el typecheck» funciona «most of the time, not every time».
Quién lo dice: Anthropic (usar hooks o permisos). OpenAI (dejar formato y lint «to CI»).

**9. El reporte final tiene que entenderse solo.**
Por qué: quien lo lee no vio lo que hizo el agente.
Quién lo dice: Anthropic (escribir para «an intelligent but low-context reader», lo importante primero). OpenAI (la respuesta final como «the user's first look at your work»).

---

## 2. Lo propio de cada modelo

**Claude (Opus 5.5 y Fable 5.2)**
- Un «nunca» es absoluto. Escribí «pedí aprobación antes de borrar archivos» en vez de «nunca borres archivos».
- Sigue las reglas de estilo al pie de la letra: un límite duro («20 palabras por oración») deja el texto cortado. Sacá las que no necesitás.
- Decirle «actuá con más libertad» es vago: nombrá los pasos de rutina que puede hacer solo.
- Puede cortar antes de terminar (anuncia el próximo paso y no lo hace, ofrece seguir, lista decisiones que no lo bloquean). Funciona nombrar esos cortes y nombrar cuándo sí querés que pare.
- «Sos el dueño y responsable a largo plazo de este código» hace que reorganice y junte código duplicado, pero gasta mucho más y cambia cosas que nadie pidió. Ponela solo si querés eso; «no refactors» no la anula.
- Revisá las líneas que le piden delegar en subagentes: con Fable 5.2 pueden hacer que delegue de más.
- Para pensar más o menos, usá el nivel de esfuerzo, no frases como «pensá con cuidado» o «respondé sin deliberar». Y no le pidas que escriba su razonamiento en la respuesta: puede rechazarlo.
- Para diseño (Opus 5.5): «evitá el look genérico de IA» cambia un default por otro. Funciona nombrar los patrones concretos a evitar.
- En Claude Code, `CLAUDE.md` llega como un mensaje después del system prompt, no dentro de él.

**GPT-6.2 (Astra y Sol)**
- La misma guía vale para los dos. Sol es «go-to model for everyday work»; Astra, para lo más exigente.
- Pedí como a un colega que conoce el proyecto y decí qué vas a mirar al revisar («el ícono tiene que reconocerse a 24 píxeles»).
- Ya es conciso: revisá los «sé conciso» heredados.
- Sacá los empujones a testear o verificar: lo hace solo y genera tests de más. Que agregue tests solo si se piden, si el repo lo exige o para atrapar una regresión concreta.
- Las referencias a documentos, en contexto: «usá `database.md` para cambios de esquema», no «antes de cada edición leé estos tres documentos».
- Que haga supuestos razonables y reversibles, los diga y siga.
- Para trabajo en paralelo: «usá subagentes cuando haga falta», y en la skill o el `AGENTS.md`, cuándo aplica.
- OpenAI avisa que una skill del repo la leen agentes con otros modelos: lo que ayuda a uno más chico puede atar a uno más capaz.

**Gemini 4 (Neon y Carbon)**
- Google no publicó una guía general de prompting para Gemini 4. Lo más concreto es la guía para desarrolladores de Carbon (10/11/2026); para Neon solo hay notas de cambios técnicos.
- Antes de una corrida larga: compartí el objetivo, pedile que pregunte por casos borde y criterios de éxito, que confirme que tiene herramientas y documentos, y después dejalo correr.
- Dale un script de verificación con un valor de partida y que itere contra él.
- Para diseño: 1 o 2 referencias visuales, o un `DESIGN.md` corto con tipografía, colores y reglas de layout.
- Usalo como coordinador y verificador, con modelos más rápidos para las partes en paralelo.
- Al terminar, que revise dónde se trabó y proponga cambios al `AGENTS.md` o a una skill.
- Técnico: Gemini 4 ignora `temperature`, `top_p` y `top_k`. Las herramientas se declaran con function calling, no pidiendo JSON crudo en el system prompt.
- La página general de prompting de Google: formato consistente (XML o Markdown, uno solo) y, con mucho contexto, la pregunta al final.

**Grok 4.7 y Grok Build**
- xAI no publicó una guía de prompting para Grok 4.7. Su guía de buenas prácticas habla de la API (razonamiento, caché, parámetros); lo único de escritura es poner lo fijo primero (system prompt, ejemplos, documentos).
- El lanzamiento (21/09/2026) dice que «works longer on difficult tasks, checks its own work more carefully». Inferencia: valen las mismas reglas de no sobre-pedir verificación.
- Grok Build carga los archivos de reglas completos, sin límite de tamaño: el largo lo controlás vos.
- Lee también `CLAUDE.md`, `.claude/rules/` y las skills de Claude Code. **[inferencia]** Si tenés `AGENTS.md` y `CLAUDE.md` con lo mismo, Grok carga los dos: duplicado o contradicciones.

---

## 3. Cómo escribir una skill

**Descripción (lo único que el agente ve antes de decidir usarla)**
- Qué hace y cuándo usarla. Lo principal primero: Claude Code corta descripción más `when_to_use` en 1.536 caracteres, y Codex acorta descripciones cuando hay muchas skills.
- En tercera persona para el «qué» (Anthropic y Antigravity: «Genera tests…», no «Puedo ayudarte…»). Después, «Usala cuando…» con las palabras que diría la persona.
- Decí también cuándo no (Codex). Una skill que se dispara de más se arregla haciendo la descripción más específica.
- Corta: «as short as possible while making it clear when the model should use them» (OpenAI). Máximo 1.024 caracteres (estándar).
- Tensión: Agent Skills recomienda ser «pushy» en la descripción; Anthropic y OpenAI avisan que los modelos nuevos se disparan de más con lenguaje insistente. **[inferencia]** Para Claude y GPT actuales, precisa antes que insistente; si no se dispara, agregá situaciones, no énfasis.
- Probala: unas 20 frases, 8 a 10 que deberían dispararla y 8 a 10 que no (las mejores son las que casi), 3 corridas cada una.

**Cuerpo**
- Lo que el agente no sabe: convenciones del proyecto, trampas, qué herramienta usar. Una sección de «gotchas» suele ser lo que más rinde.
- Un camino por defecto con una salida, no un menú de opciones.
- Libertad según lo frágil: texto general donde hay varios caminos válidos; comando exacto donde un error rompe algo.
- Un método que sirva para la clase de problema, no la respuesta a un caso.
- Lo más importante, arriba: después de compactar, Claude Code conserva solo los primeros 5.000 tokens de cada skill.
- Redactá las reglas para toda la tarea («corré los tests después de cada edición», no «corré los tests»): Claude Code no vuelve a leer la skill en cada turno.
- Una palabra para cada cosa, sin fechas que vencen, plantilla cuando el formato importa, lista de control solo para flujos realmente largos.
- Tensión: la página de skills de Claude Code dice «State what to do rather than narrating how or why»; las guías de prompting dicen que el motivo ayuda a generalizar. **[inferencia]** Una línea de motivo donde la regla se puede aplicar mal; sin relatos.

**Largo**: `SKILL.md` de menos de 500 líneas y unos 5.000 tokens (estándar y Anthropic). Si crece, a archivos aparte.

**Referencias**: a un solo nivel desde `SKILL.md` y diciendo cuándo leer cada una («leé `references/errores.md` si la API devuelve algo distinto de 200»). Las de más de 100 líneas, con índice arriba.

**Scripts**: decí si se ejecuta o se lee. Que acepten `--help`, no pidan nada interactivo, devuelvan JSON y den errores que digan cómo arreglarlo. Rutas relativas a la carpeta de la skill y con `/`. Cada número mágico, con su motivo.

**Enlazar una skill con otra**: ningún lab documenta un mecanismo. **[inferencia]** Nombrá la otra skill por su `name` y cuándo pasar a ella («para abrir el PR, usá la skill `file-pr`»). No copies su contenido ni apuntes a sus archivos internos por ruta, que cambia según el agente. Evitá cadenas largas, y no escribas «/file-pr» como si fuera universal: en Codex se invoca con `$`.

**Campos que andan en todos lados**: `name` (igual al nombre de la carpeta, minúsculas y guiones, hasta 64), `description`, `license`, `compatibility`, `metadata` y `allowed-tools`. Los extra de Claude Code (`disable-model-invocation`, `context: fork`, `paths`, `when_to_use`) dan error al subir la skill a claude.ai o a la API. Grok Build acepta varios y no aplica `model` ni `effort`.

## 3b. Cómo escribir instrucciones globales

**Qué va**: lo que vale en cualquier proyecto y el modelo no puede adivinar. Cuándo seguir sin preguntar, qué necesita tu confirmación, cómo querés los reportes, tus convenciones (cómo se nombran ramas, quién mergea) y los comandos o herramientas propios.

**Qué no va**:
- Procedimientos de varios pasos: a una skill.
- Reglas de una parte del código: a reglas por carpeta.
- Lo que el modelo deduce del repo.
- Lo que tiene que cumplirse siempre: a un hook o a permisos.
- «Pensá con cuidado», «delegá en subagentes», «antes de cada cosa leé X» y las precauciones de modelos anteriores.

**Largo**: Anthropic, menos de 200 líneas por archivo. Codex suma todos los `AGENTS.md` y corta a los 32 KiB. Antigravity corta cada archivo en 24 KB y comparte 20.000 tokens entre reglas globales. Grok no corta.

**Tono**: normal, como a un colega. Cada «nunca» con alcance y motivo. Concreto y comprobable: «corré `npm test` antes de commitear», no «testeá tus cambios». Revisá que dos archivos no se contradigan: el modelo elige uno al azar.

---

## 4. Checklist para revisar una skill (sí o no, con evidencia)

1. ¿La descripción dice qué hace y cuándo usarla, con lo principal en los primeros 200 caracteres?
2. ¿La descripción dice cuándo no usarla, o es lo bastante precisa para no pisar otra skill del pack?
3. ¿Se probó el disparo con frases que deberían activarla y con casi-aciertos que no?
4. ¿Cada párrafo pasa la prueba de «sin esto, el agente lo haría mal»? (Señalá uno que no.)
5. ¿Ninguna línea existe solo por un caso que pasó una vez?
6. ¿Los «nunca» y «siempre» tienen alcance y motivo, y no hay MAYÚSCULAS de énfasis?
7. ¿Está claro qué cuenta como terminado y cómo se comprueba?
8. ¿Están nombrados los pasos que hace solo y los que piden confirmación, en vez de un «preguntá antes» general?
9. ¿`SKILL.md` tiene menos de 500 líneas y lo más importante en la primera pantalla?
10. ¿Cada referencia está a un nivel y dice cuándo leerla?
11. ¿Los scripts se ejecutan sin preguntas interactivas y sus errores dicen cómo seguir?
12. ¿Funciona en los agentes donde se instala: campos portables, rutas relativas y sin depender de `/comando`?

---

## 5. Dónde lee cada agente (Linux; Windows abajo)

**Claude Code**
- Instrucciones: `~/.claude/CLAUDE.md`, `./CLAUDE.md` o `./.claude/CLAUDE.md`, `./CLAUDE.local.md`, `~/.claude/rules/` y `.claude/rules/`. De organización: `/etc/claude-code/CLAUDE.md`.
- `AGENTS.md`: lo lee solo si no hay `CLAUDE.md` en la carpeta o más arriba (v2.1.277+). Si no, importalo con `@AGENTS.md`.
- Skills: `~/.claude/skills/`, `.claude/skills/` (hasta la raíz del repo), las de plugins y `/etc/claude-code/.claude/skills/`. Sigue enlaces simbólicos.
- No documenta que lea `.agents/skills/`.
- Windows: `~/.claude` es `%USERPROFILE%\.claude`; organización, `C:\Program Files\ClaudeCode\CLAUDE.md`.

**Codex**
- Instrucciones: `~/.codex/AGENTS.override.md` o `AGENTS.md` (o donde diga `CODEX_HOME`). Después, uno por carpeta desde la raíz del repo hasta la actual; el más cercano pisa.
- Skills: `.agents/skills/` en la carpeta actual, sus padres y la raíz del repo, `~/.agents/skills/`, `/etc/codex/skills/` y las que trae de fábrica.
- Windows: `%USERPROFILE%\.codex`.

**Antigravity (app, CLI e IDE)**
- Instrucciones: `AGENTS.md` o `GEMINI.md` (también dentro de `.agents/`) y `.agents/rules/*.md`, desde la carpeta hasta la raíz del repo. Globales: `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/…` y `~/.gemini/config/rules/`.
- Skills: `.agents/skills/` (todavía acepta `.agent/skills/`) y `~/.gemini/config/skills/`. La CLI suma `~/.gemini/skills/` y `~/.gemini/antigravity-cli/skills/`; el IDE, `~/.gemini/antigravity/skills/`.
- No documenta `~/.agents/skills/`.
- Windows: no documentado.

**Gemini CLI** (reemplazada por Antigravity CLI para cuentas gratis desde el 18/06/2026)
- Instrucciones: `~/.gemini/GEMINI.md` más los de la carpeta y sus padres. Con `context.fileName` también lee `AGENTS.md`.
- Skills: `~/.gemini/skills/` o `~/.agents/skills/`, y `.gemini/skills/` o `.agents/skills/` (gana `.agents`).

**Grok Build**
- Instrucciones: global en `~/.grok/`; la página no dice el nombre del archivo. Por carpeta, desde la raíz del repo: `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, `CLAUDE.local.md`, `.grok/rules/*.md`, `.claude/rules/` y `.cursor/rules/`.
- Skills: `.grok/skills/`, `~/.grok/skills/`, `~/.agents/skills/` y las de Claude Code (sin decir rutas).
- Windows: no documentado.

**Carpeta compartida.** `.agents/skills/` en el repo la leen Codex, Antigravity y Gemini CLI. `~/.agents/skills/` la leen Codex, Gemini CLI y Grok Build. Claude Code no lee ninguna de las dos: necesita `~/.claude/skills/` (un enlace simbólico sirve). Agent Skills recomienda `.agents/skills/` como convención entre agentes, pero el estándar no fija carpetas.

---

## 6. Fuentes

Leídas el 27/11/2026 salvo otra fecha. «s/f» = la página no muestra fecha.

Anthropic
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (s/f)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (s/f)
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (s/f)
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (s/f)
- https://code.claude.com/docs/en/memory (s/f)
- https://code.claude.com/docs/en/skills (s/f)
- https://code.claude.com/docs/en/best-practices (s/f; solo la sección sobre `CLAUDE.md`)
- https://code.claude.com/docs/en/claude-directory (s/f; solo la ruta en Windows)
- https://www.anthropic.com/research/components-of-agent-memory (6/11/2026)
- https://www.anthropic.com/engineering (índice; no hay posts de 2026 sobre cómo escribir skills)

OpenAI
- https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra (s/f)
- https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra (s/f)
- https://developers.openai.com/api/docs/guides/prompt-guidance (s/f; cubre GPT-6.2 Astra y Sol)
- https://developers.openai.com/api/docs/models/gpt-6.2-sol.md (s/f)
- https://openai.com/index/practical-guide-building-gpt-6/ (2/10/2026)
- https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra.md (s/f)
- https://learn.chatgpt.com/guides/best-practices.md (s/f)
- https://learn.chatgpt.com/docs/agent-configuration/agents-md (s/f; antes developers.openai.com/codex/guides/agents-md)
- https://learn.chatgpt.com/docs/build-skills (s/f; antes developers.openai.com/codex/skills)
- https://learn.chatgpt.com/docs/windows/windows-app.md (s/f; ruta en Windows)

Google
- https://aistudio.google.com/learn/gemini-4-carbon-developer-guide (10/11/2026; se leyó con un navegador porque la página se arma con JavaScript)
- https://aistudio.google.com/docs/whats-new-gemini-4-neon.md y https://aistudio.google.com/docs/whats-new-gemini-4-carbon.md (s/f)
- https://aistudio.google.com/docs/prompting-strategies (s/f; antes ai.google.dev/gemini-api/docs/prompting-strategies)
- https://aistudio.google.com/docs/coding-agents.md (s/f)
- https://blog.google/innovation-and-ai/technology/developers-tools/gemini-4-carbon-developers/ (10/11/2026)
- https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/ (10/11/2026)
- https://antigravity.google/docs/skills y https://antigravity.google/docs/rules (s/f)
- https://geminicli.com/docs/cli/gemini-md/ (actualizada 18/06/2026) y https://geminicli.com/docs/cli/skills/ (actualizada 30/04/2026)
- https://9to5google.com/2026/11/18/gemini-4-neon/ (18/11/2026) [secundaria: solo para la fecha y los nombres de la familia]

xAI
- https://docs.x.ai/developers/grok-4-7.md (s/f)
- https://x.ai/news/grok-4-7 (21/09/2026)
- https://docs.x.ai/developers/model-capabilities/text/best-practices.md (s/f)
- https://docs.x.ai/build/features/project-rules (s/f)
- https://docs.x.ai/build/features/skills-plugins-marketplaces.md (s/f)

Estándares
- https://agentskills.io/specification (s/f)
- https://agentskills.io/skill-creation/best-practices.md, …/optimizing-descriptions.md y …/using-scripts.md (s/f)
- https://agentskills.io/client-implementation/adding-skills-support.md (s/f)
- https://agents.md/ (s/f)

No se pudieron leer o no existen
- https://aistudio.google.com/docs/gemini-4 (antes ai.google.dev/gemini-api/docs/gemini-4): 404.
- https://docs.x.ai/build/features/skills: 404. Se usó la página de skills, plugins y marketplaces.
- Guía de prompting propia de GPT-6.2 Sol, de Gemini 4 Neon o de Grok 4.7: no se encontró ninguna.
- https://www.anthropic.com/research/harness-design-long-running-apps (24/03/2026): no se leyó.
- https://the-decoder.com/gpt-6-astra-needs-leaner-prompts-and-fewer-guardrails-openai-recommends/ (secundaria de la guía anterior): no se volvió a leer.
- «Gemini 4 Argon Prompting Guide» (Leanpub): libro de terceros, no se usó.
