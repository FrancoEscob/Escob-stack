---
name: council
description: Convoca a tres revisores independientes en paralelo, cada uno con un encargo distinto, para revisar un cambio grande o sensible en rondas, o contrastar opciones de diseño. Usala si Franco dice "council" o "consejo", o cuando full-send o full-stop tocan cambios grandes o delicados; para revisiones normales usá review-loop.
---

# Council

Revisa un cambio grande o sensible con tres revisores que no vieron tu trabajo, en paralelo, en rondas, hasta que los tres estén conformes sobre el diff actual sin hallazgos **bloquea** ni **debería** abiertos — o hasta agotar el presupuesto o quedar un desacuerdo para que decida Franco (agotar el presupuesto no es aprobación). También sirve para contrastar enfoques cuando Franco quiere explorar otra idea.

## Preparación

Antes de convocar sobre un PR o rama existente, contestá los comentarios pendientes (Bugbot incluido; para comentar en el PR usá `leaving-pr-comments`), arreglá lo que ya sabés que está mal y corré los checks: dales la versión al día. Si Franco quiere tirar lo hecho y explorar otra idea, no arregles código que se va a reemplazar.

## Convocatoria

Convocá tres instancias nuevas del Claude Opus más nuevo, en paralelo, cada una con un encargo distinto: por ejemplo, que el cambio cumpla el Acuerdo, qué se rompe alrededor, y seguridad, datos y permisos. Lo que hace útil al consejo es que miren cosas distintas sin leerse entre sí. Si Franco nombra modelos, usá esos; si alguno no está disponible, avisá en vez de reemplazarlo.

- **En T3:** llamá a `orchestrator_capabilities` para resolver el modelo real (sin hardcodear versiones) y lanzá un `delegate_task` por encargo (`role: "review"`, `mode: "async"`, `clientRequestId` distinto por delegado y por ronda). No uses `t3_thread_send` para rondas nuevas.
- **Brief:** los hijos no tienen tu historia. Incluí el repo, la base (`git merge-base HEAD origin/<base>`, normalmente `origin/main`), el Acuerdo (o el objetivo y qué queda fuera) y los checks que corriste.
- **Para revisión de código:** solo lectura — sin editar, commitear, pushear ni lanzar subagentes. Pediles una nota sobre 10 y hallazgos con severidad: **bloquea** (el caso del Acuerdo está mal), **debería** (bug real que alguien va a ver) o **detalle** (lo demás).
- Mientras corre una ronda, no edites los archivos bajo revisión (invalida el diff que leen) y esperá las notificaciones sin hacer polling.

## Rondas y alcance

Cada pasada completa de los tres delegados es una ronda. Máximo 2 rondas; extendé a 3 solo si el cambio toca seguridad, permisos, plata o pérdida de datos y queda un **bloquea** abierto con evidencia.

Peleá por mantener el alcance chico: las rondas hacen crecer el cambio de a un arreglo barato por vez. Si estás de acuerdo con un hallazgo real dentro del Acuerdo, arreglalo, corré los checks y abrí una ronda nueva (`delegate_task` frescos con el brief inicial, el resumen de qué se arregló o rechazó con evidencia y el diff nuevo, pidiendo revisar solo lo pendiente y lo cambiado). Rechazá en una línea lo que sea fuera de alcance o **detalle** y anotalo como pendiente.

Si un desacuerdo persiste o se acaba el presupuesto, presentá ambas posturas en 2-3 líneas cada una para que decida Franco.

## Entrega

Si el trabajo termina en un PR, poné el resultado en la descripción antes de la línea de autoría (ver `file-pr`). Editá la descripción; no lo publiques como comentario:

```markdown
## Council

Rondas: 2

| Delegado | Ronda 1 | Ronda 2 |
| --- | --- | --- |
| <modelo>, cumple el Acuerdo | 7/10 | 9/10 |
| <modelo>, qué se rompe alrededor | 8/10 | 10/10 |
| <modelo>, seguridad y datos | 7/10 | 9/10 |
```

En el chat va lo mismo como lista, sin tabla:

```
Council: 2 rondas
- Cumple el Acuerdo: 7/10 → 9/10
- Qué se rompe alrededor: 8/10 → 10/10
- Seguridad y datos: 7/10 → 9/10
```

Usá el nombre real del modelo que corrió cada delegado. Si alguno no dio nota, escribí `sin nota` en vez de inventarla.
