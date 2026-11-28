# Revisión de instrucciones globales

## 1. Qué cambió en `GLOBAL.md` respecto del borrador y por qué

- **Cómo trabajar**:
  - Se agregó la regla de bloqueos frente a límites de seguridad: antes de dar algo por imposible, leer el error exacto, buscar en la documentación si la herramienta ya trae una función para eso y contar qué se probó; si lo que frena es un control de seguridad, un permiso o algo no autorizado, respetarlo y avisar en vez de buscarle la vuelta. Se redactó en general (sin atarla al incidente puntual) y se integró en esta sección porque define cómo actuar ante trabas sin modificar la sección **Criterio** aprobada por Franco.
  - En el punto de frenar y preguntar se sumaron "ante un cambio grande de alcance" y "o irreversible", alineado con el criterio compartido por Anthropic, OpenAI y Google en `docs/guia-de-prompting.md` (punto 4).
- **Escribir**:
  - Se pasó a imperativo directo ("Usá la skill `unslop`...") para que sea una acción concreta y se recuperó `traducciones` de `~/.grok/AGENTS.md`.
- **Navegador**:
  - Quedó como `PENDIENTE`, aclarando que incluye cómo queda cada agente en Linux y Windows, y quitando la referencia a "lo que dice la parte propia de cada agente" (ya que Claude, Grok y Gemini no definen navegador en sus archivos propios y Codex también lo tiene como pendiente).
- **Sin cambios**:
  - **Criterio** y **Código**: se conservaron textuales tal como las aprobó Franco (no tenían errores claros ni guiones largos).
  - **Grilling**, **Acuerdo**, **PRs** y **Modelos**: no contradicen la guía ni el resto del archivo; se dejaron igual.

## 2. Qué se sacó de los archivos actuales de cada agente y qué quedó en `agentes/`

### Claude (`agentes/claude.md`, desde `~/.claude/CLAUDE.md`)
- **Sacado**:
  - Las 3 líneas iniciales de autonomía y cierre en tres títulos (`Blocked on me`, `Changed`, `Found`): pasaron al bloque común en español (**Cómo trabajar**).
  - El bloque completo de navegador (`preview_*`, `browser-harness`, `chromium-cdp`, `bh`, perfiles "Work"/"TTSHOP", Hyprland workspace 9): estaba duplicado con Codex, dependía de Linux/Hyprland y queda sujeto a la decisión pendiente en **Navegador**.
  - El bloque viejo de `GLOBAL.md` (tenía `GPT-6.1 Sol` y "Sin siglas" en Grilling, que chocaba con explicar nombres exactos la primera vez).
- **Propio que quedó**:
  - Tres reglas respaldadas por la guía de Anthropic para Opus 5.5 y Fable 5.2: nombrar los cortes prematuros que debe evitar, enumerar los pasos de rutina que puede hacer sin consultar y limitar la delegación en subagentes a trabajo paralelo independiente o aislamiento de contexto (para evitar sobre-delegación en Fable 5.2).

### Codex (`agentes/codex.md`, desde `~/.codex/AGENTS.md`)
- **Sacado**:
  - La configuración de `browser-harness` / `chromium-cdp` / `bh` / Hyprland: duplicada con Claude, exclusiva de Linux y pendiente de **Navegador**.
  - El bloque viejo de `GLOBAL.md` (incluía `batch-grill-me`, que ya no existe en el pack, y `GPT-6.1 Sol`).
- **Propio que quedó**:
  - Tres reglas de la guía de OpenAI para GPT-6.2 Astra y Sol: hacer supuestos menores reversibles y anotarlos en una línea, agregar tests nuevos solo cuando se pidan, los exija el repo o atrapen una regresión concreta (GPT-6.2 tiende a generar tests de más), y cuándo usar subagentes en paralelo.
  - La sección **Navegador (Codex)** marcada como `PENDIENTE` junto con **Navegador**, por el plugin propio de Browser Use.

### Grok (`agentes/grok.md`, desde `~/.grok/AGENTS.md`)
- **Sacado**:
  - Las 7 reglas de código en inglés: absorbidas en **Código** de `GLOBAL.md`. Se corrigió la versión vieja que prohibía migraciones en general (en `GLOBAL.md` se distingue borrar código propio de migrar datos y lo que usan terceros) y se eliminó lo genérico que el modelo ya aplica solo (modularidad y separación de responsabilidades).
  - La sección `Writing`: pasó a **Escribir** de `GLOBAL.md`.
  - El bloque viejo de `GLOBAL.md`.
- **Propio que quedó**:
  - La sección `Herdr bridge wake (parent Grok Bot)` con `herdr-job-done`, conservada textual tal cual.

### Gemini / Antigravity (`agentes/gemini.md`)
- No existía archivo global previo en `~/.gemini/`.
- Se dejó vacío con una línea comentada (`<!-- ... -->`) porque Google no publicó una guía general de prompting para Gemini 4, los consejos de Carbon en `guia-de-prompting.md` son prácticas del lado de quien escribe el prompt o ya están cubiertos por **Grilling**, **Acuerdo** y **Criterio**, y no hay herramientas exclusivas de este agente que necesiten instrucciones fijas. El comentario HTML evita inyectar texto sin utilidad si un script concatena el archivo arriba de `GLOBAL.md`.

## 3. Cambios propuestos a Criterio y Código (sin aplicar)

- **Criterio, punto 3 (`Evaluá el efecto real...`)**: hoy menciona `(a mano, con un script o subagentes)`. Según la guía de Anthropic, mencionar subagentes en instrucciones globales puede hacer que Fable 5.2 delegue de más. Si se nota eso en la práctica pese al límite puesto en `agentes/claude.md`, propongo cambiarlo a `(a mano o con un script)` y dejar la política de subagentes solo en la parte de cada agente.
- **Código, punto 2 (`...nunca cambies un producto que anda por complejidad a medio hacer`)**: aunque el alcance es acotado, la guía de Anthropic advierte que Fable 5.2 toma "nunca" de forma literal. Si se quiere alinear el tono al resto, propongo reformularlo en positivo: "Crecé de a pasos sobre algo que ya funciona de punta a punta; mantené el producto andando en cada paso en vez de dejar complejidad a medio hacer."
- **Código, punto 5 (`Las decisiones de arquitectura, pensadas a largo plazo...`)**: leído junto al punto 1 ("lo más simple que cumpla del todo lo que se pide hoy"), algún agente puede dudar dónde termina lo simple y dónde arranca la arquitectura. Si hace falta, propongo precisar el alcance igual que en **Grilling**: "Las decisiones caras de revertir (arquitectura, modelo de datos), pensadas a largo plazo: nada de parches para salir del paso."

## 4. Notas detectadas fuera de `global/` (sin tocar)

- `skills/unslop/SKILL.md` tiene `disable-model-invocation: true` en el encabezado. En Claude Code eso puede impedir que el agente invoque `unslop` por su cuenta aunque **Escribir** en `GLOBAL.md` se lo pida; conviene revisar si corresponde quitar ese campo.
- `skills/council/SKILL.md` todavía nombra `GPT-6.1 Sol` en lugar de "el GPT Sol más reciente".
- Según `docs/guia-de-prompting.md`, Grok Build también lee `CLAUDE.md` en proyectos. Al sincronizar estos archivos en Linux y Windows, conviene verificar que Grok no cargue el bloque global dos veces si conviven `AGENTS.md` y `CLAUDE.md`.
