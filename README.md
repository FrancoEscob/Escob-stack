# Escob-stack

Mi pack de skills para agentes de código: las que uso de verdad, en un solo lugar, para Linux y Windows. Lo que no está acá no lo uso.

## Qué hay

**Instalar este pack**
- `setup`: instala o actualiza el pack y las instrucciones globales en una máquina. Propia.

**Forma de trabajar** (propias)
- `full-send`: hace la tarea de punta a punta, revisada, con PR, y la mergea.
- `full-stop`: lo mismo, pero frena con el PR listo para que yo decida el merge.
- `review-loop`: revisión del cambio por otra instancia de Claude Opus, en dos rondas como mucho, hasta que no quedan objeciones.
- `council`: para cambios grandes, opinan tres revisores independientes con encargos distintos y se resuelven los desacuerdos.
- `takeover`: retoma el trabajo de otro agente o persona y termina el objetivo original.

**PRs** (propias)
- `file-pr`: abre un PR corto y claro, con capturas de antes y después si algo se ve distinto.
- `babysit-pr`: cuida el PR abierto (revisión automática, preview, checks) hasta dejarlo listo. No lo da por listo sin capturas.
- `modernize`: pone al día PRs viejos: primero decide si todavía tienen sentido.
- `leaving-pr-comments`: cómo comentar en un PR en mi nombre.

**Decidir antes de construir** ([Matt Pocock](https://github.com/mattpocock/skills), MIT)
- `grilling`: entrevista por rondas de hasta 5 preguntas, con recomendación, que termina en un Acuerdo. Adaptada.
- `to-questionnaire`: cuando una decisión la tiene que contestar otra persona, la convierte en un cuestionario.

**Investigar, depurar y MCP**
- `diagnosing-bugs`: método para encontrar la causa de un bug que nadie diagnosticó todavía. [Matt Pocock](https://github.com/mattpocock/skills), MIT; acá solo cambia la descripción, para que no se use cuando la causa ya se conoce.
- `research`: investiga documentación, APIs, productos o normas en fuentes oficiales y deja lo encontrado en un archivo. Adaptada de la de Matt Pocock después de auditar 25 usos reales.
- `good-mcp-server`: audita, corrige y prueba servidores MCP contra 22 criterios (instrucciones, vocabulario, anotaciones, seguridad, errores, pruebas con agentes frescos). [Glassray](https://github.com/glassray/good-mcp-server), MIT.

Revisar código no tiene skill a propósito: la de Matt se probó contra las alternativas y perdió, y además tapaba el `/code-review` que trae Claude Code. A mano: `/code-review` en Claude Code. En los flujos de trabajo revisa `review-loop`.

**Diseño de interfaces**
- `visual-cognitive-load`: la principal. Diseñar, rediseñar, pulir y auditar pantallas para que se entiendan de un vistazo, con contrato de pantalla, pruebas por fila y una sonda que mide contraste, áreas táctiles y desbordes. Propia ([repo](https://github.com/FrancoEscob/visual-cognitive-load)).
- `stageshow`: interfaces falsas que parecen reales (con datos inventados y cursor animado), para mostrar cómo queda algo sin exponer datos. [Benji Taylor](https://github.com/benjitaylor/skills), sin licencia declarada.
- De [Emil Kowalski](https://github.com/emilkowalski/skills), MIT: `emil-design-eng` (detalles de interacción), `remove-animations` (saca animaciones que sobran), `animate` (anima solo cuando ayuda a entender), `choreograph` (transiciones de varias partes), `gestures` (paneles que se arrastran), `mobile-native` (que se sienta nativa en el celular), `break-ui` (prueba la pantalla con datos extremos), `learn-taste` (convierte correcciones de diseño de una sesión en reglas permanentes).
- De [Julien Thibeaut / ibelick](https://github.com/ibelick/skills), MIT: `extract-taste` (mide cualquier referencia visual — URL, imagen, video — en tokens, reglas numéricas y canvas vivo en código), `create-design-md` (documenta el sistema visual real de un producto en `DESIGN.md`).
- De [Jakub Krehel](https://github.com/jakubkrehel/skills), MIT: `better-ui` (valores ópticos exactos para superficies, radios concéntricos, sombras e iconos).
- De [Vercel](https://github.com/vercel-labs/agent-skills), MIT: `web-design-guidelines` (foco, teclado, contraste), `vercel-composition-patterns` (componentes React prolijos), `vercel-react-view-transitions` (transiciones nativas de React).

Cómo se combinan las de diseño está en [SKILL-SET.md](SKILL-SET.md).

**Navegador**
- `navegador`: cómo usar mi Chromium abierto en el perfil correcto y sin robarme el foco, o un navegador propio invisible. Propia.

**Máquina**
- `boat`: cómo correr lo pesado en un sandbox de boat.dev. Propia.
- `limpieza`: muestra lo que dejaron olvidado los agentes y quita lo que no pierde trabajo. Propia.

**Texto e información**
- `unslop`: saca las marcas de texto escrito por IA. Propia.
- `watch-video`: transcripción y momentos clave de un video (YouTube, Loom, MP4…). [Corey Haines](https://github.com/coreyhaines31/makerskills), MIT.
- `social-fetch`: trae el contenido de un post a partir del link (X, LinkedIn, Instagram, TikTok, Reddit…). Corey Haines, MIT.

## Instalar o actualizar en una máquina

Clonar el repo y pedirle a cualquier agente: "seguí la skill `setup` de este repo" (`skills/setup/SKILL.md`). Detecta qué agentes hay (Claude Code, Codex, Grok, Gemini/Antigravity), enlaza las skills en la carpeta que lee cada uno y escribe el bloque común de instrucciones en las globales de cada agente. Funciona en Linux y Windows.

A mano: `python3 scripts/setup.py` muestra el plan sin tocar nada; `--aplicar` lo hace. Archivar las skills que no son del pack (`--archivar`) y sacar texto viejo de las instrucciones (`--limpiar`) son opcionales y nunca borran: todo queda en `~/.skills-archivo/<fecha>/`.

Las instrucciones globales viven en `global/`: `GLOBAL.md` es el bloque común y `agentes/<agente>.md` lo propio de cada uno.

## Actualizar las de terceros

```bash
python3 scripts/sync.py            # trae todas desde su fuente
python3 scripts/sync.py animate    # o solo algunas
```

De dónde sale cada una está en `sources.json`, y el commit exacto que se trajo en `sources.lock.json`. Las propias no están ahí: viven y se editan en este repo, salvo `visual-cognitive-load`, que tiene su repo propio y se trae desde su `main`.

## Licencias

- Emil Kowalski, Matt Pocock, Corey Haines, Julien Thibeaut (ibelick), Jakub Krehel y Glassray: MIT, textos en `licenses/`.
- Vercel: MIT, declarada en el encabezado de cada `SKILL.md` (su repo no trae un archivo LICENSE).
- Benji Taylor (`stageshow`): su repo no declara licencia, así que no se incluye acá: `setup` la baja de su repo al instalar.
- Las propias: sin licencia, privadas.
