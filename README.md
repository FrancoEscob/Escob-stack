# SKILLS

Las skills de diseño de interfaces (UX/UI) que uso con agentes de código, juntas y listas para instalar. La principal es `visual-cognitive-load`; las demás suman oficio en temas puntuales sin pisarla. Cómo se combinan está en [SKILL-SET.md](SKILL-SET.md), que es lo que lee el agente.

## Qué hay

**Principal**
- `visual-cognitive-load`: diseñar, rediseñar, pulir y auditar pantallas para que se entiendan de un vistazo, con contrato de pantalla, pruebas E2E por fila y una sonda que mide contraste, áreas táctiles y desbordes. Propia ([repo](https://github.com/FrancoEscob/visual-cognitive-load)).

**Texto**
- `unslop`: saca las marcas de texto escrito por IA. Propia.

**Movimiento** (de [Emil Kowalski](https://github.com/emilkowalski/skills), MIT)
- `remove-animations`: saca animaciones que sobran en pantallas de uso diario.
- `animate`: anima solo cuando el movimiento ayuda a entender un cambio.
- `choreograph`: transiciones de varias partes.
- `gestures`: paneles y hojas que se arrastran.
- `vercel-react-view-transitions`: transiciones nativas de React 19 / Next 16 (`<ViewTransition>`). De [Vercel](https://github.com/vercel-labs/agent-skills), MIT.

**Oficio y control de calidad**
- `emil-design-eng`: detalles de interacción: respuesta al tocar, alineación óptica, elevación. Emil Kowalski, MIT.
- `mobile-native`: que una web se sienta nativa en el celular. Emil Kowalski, MIT.
- `break-ui`: pone a prueba la pantalla con datos extremos. Emil Kowalski, MIT.
- `web-design-guidelines`: foco, teclado, HTML semántico y contraste. Vercel, MIT.
- `vercel-composition-patterns`: componentes React que no se llenan de props booleanas. Vercel, MIT.

**Decidir antes de construir** (de [Matt Pocock](https://github.com/mattpocock/skills), MIT)
- `grilling`: entrevista por rondas: todas las preguntas que ya se pueden contestar, numeradas y con recomendación.
- `grill-me` y `grill-with-docs`: atajos que arrancan `grilling` (la segunda, leyendo antes la documentación del repo).
- `to-questionnaire`: cuando una decisión la tiene que contestar otra persona, la convierte en un cuestionario.

## Instalar

```bash
python3 scripts/install.py           # muestra qué haría
python3 scripts/install.py --apply   # enlaza cada skill en ~/.claude/skills y ~/.agents/skills
```

No pisa nada: si una skill ya está instalada de otra forma, avisa y la deja como está.

## Actualizar

```bash
python3 scripts/sync.py            # trae todas desde su fuente
python3 scripts/sync.py animate    # o solo algunas
```

De dónde sale cada una está en `sources.json`, y el commit exacto que se trajo en `sources.lock.json`. Para sumar una skill, se agrega su fuente a `sources.json` y se corre `sync.py`; para cambiar una de terceros, conviene hacerlo en su fuente o anotar acá por qué se separa.

`visual-cognitive-load` sale hoy de la rama `v6-pruebas-de-contrato`. Cuando pase a `main`, se cambia el `ref` en `sources.json`.

## Licencias

- Emil Kowalski: MIT, texto en `licenses/emilkowalski__skills.txt`.
- Matt Pocock: MIT, texto en `licenses/mattpocock__skills.txt`.
- Vercel: MIT, declarada en el encabezado de cada `SKILL.md` (su repo no trae un archivo LICENSE).
- `visual-cognitive-load` y `unslop`: propias.
