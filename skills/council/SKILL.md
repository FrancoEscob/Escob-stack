---
name: council
description: Usala si Franco dice "council" o "consejo".
---

# Council

Antes de convocar, contestá los comentarios pendientes del PR (Bugbot
incluido), arreglá lo que ya sabés que está mal y corré los checks: dales la
versión al día. Si Franco quiere tirar lo hecho y explorar otra idea,
no arregles código que se va a reemplazar.

Convocá tres delegados de proveedores distintos, en paralelo, con esfuerzo
alto. Si Franco nombra miembros, usá esos. Si no: Claude Opus 5.5, GPT-6.1 Sol
y Grok 4.7. Si alguno no está disponible, avisá en vez de reemplazarlo.

En T3: `orchestrator_capabilities` para resolver los modelos y `delegate_task`
uno por modelo. Los hijos no tienen tu historia. El brief lleva el repo, la
base (`git merge-base HEAD origin/main`), el Acuerdo, qué queda fuera y los
checks que corriste.

Para revisión, solo lectura: que no editen, no commiteen, no pusheen y no
lancen subagentes. Pediles una nota sobre 10 y hallazgos con severidad:
**bloquea** (el caso del Acuerdo está mal), **debería** (bug real que alguien
va a ver) o **detalle** (lo demás).

Cada pasada completa es una ronda. Si estás de acuerdo con lo que piden,
arreglalo y pedí una ronda nueva. Máximo 3 rondas; 5 si hay seguridad,
permisos o pérdida de datos con un "bloquea" abierto. Seguí hasta que los tres
estén conformes o se acabe el presupuesto. Que se acabe el presupuesto no es
aprobación.

Peleá por mantener el alcance chico: las rondas hacen crecer el cambio de a
una cosa barata por vez. Rechazá en una línea lo que no sea un bug real en el
caso del Acuerdo y anotalo como pendiente.

Si el trabajo termina en un PR, poné el resultado en la descripción, antes de
la línea de autoría. Editá la descripción; no lo publiques como comentario:

```markdown
## Council

Rondas: 2

| Delegado | Ronda 1 | Ronda 2 |
| --- | --- | --- |
| Claude Opus 5.5 | 7/10 | 9/10 |
| GPT-6.1 Sol | 8/10 | 10/10 |
| Grok 4.7 | 7/10 | 9/10 |
```

En el chat va lo mismo como lista, sin tabla:

```
Council: 2 rondas
- Claude Opus 5.5: 7/10 → 9/10
- GPT-6.1 Sol: 8/10 → 10/10
- Grok 4.7: 7/10 → 9/10
```

Si un delegado no dio nota, escribí "sin nota". No inventes.
