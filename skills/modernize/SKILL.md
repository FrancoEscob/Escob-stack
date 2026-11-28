---
name: modernize
description: Evalúa si uno o varios PRs viejos siguen teniendo sentido frente al estado actual de main y rebasea los que sí sin perder su intención. Usala cuando Franco pida "modernize", poner al día o rebasear un PR viejo, o hacer triaje de PRs abiertos. No para cuidar un PR recién abierto (babysit-pr) ni para retomar trabajo en curso (takeover).
---

# Modernize

Poné al día la idea, no solo la rama. Que un rebase salga limpio no prueba que el PR todavía tenga lugar en el producto. Usá Origin (`origin pr`) o GitHub (`gh pr`) según la sección **PRs** de las instrucciones globales.

**Terminado cuando:**
- **Triaje de varios PRs:** entregaste la lista ordenada (**CLOSE** primero) con el veredicto y la evidencia de cada PR, sin tocar ninguna rama, y frenaste a esperar qué elige Franco.
- **Un PR evaluado como CLOSE o REWORK:** entregaste el veredicto con evidencia concreta (y en **REWORK**, la reescritura más chica que funcione) sin rebasear, pushear ni cerrar.
- **Un PR evaluado como MODERNIZE:** la rama está rebaseada sobre la base actual, verificada con `git range-diff` y los checks del repo, pusheada con `--force-with-lease`, y entregaste el reporte con el link del PR.

**Autonomía:** "modernize" autoriza traer ramas, evaluar en un worktree descartable, rebasear y actualizar la rama del PR con `--force-with-lease` cuando el veredicto es **MODERNIZE**. No autoriza mergear, cerrar, cambiar la base, rehacer (salvo pedido explícito) ni agrandar el alcance. No comentes en el PR salvo que Franco lo pida; si corresponde comentar, usá `leaving-pr-comments`.

## Reglas de seguridad en git

- Traé primero lo último de `origin`: la rama del PR, `main` y cualquier rama relacionada.
- Los cambios sin commitear de un worktree pertenecen a otra tarea: usá un worktree descartable si el actual está sucio o lo usa otro agente.
- Actualizá la rama con `--force-with-lease` atado al head que viste antes del rebase (por ejemplo `--force-with-lease=<rama>:<sha-anterior>`), nunca `--force` a secas, para no pisar commits nuevos que hayan entrado mientras trabajabas. Si el lease falla, traé de nuevo y reevaluá.

## Varios PRs a la vez

Si Franco pide revisar los PRs abiertos de un repo, hacé primero el triaje sin tocar ramas:

1. Listalos (`origin pr list --json number,title,headRef,baseRef,createdAt,url` o `gh pr list --json number,title,headRefName,baseRefName,createdAt,url`).
2. Hacé un diagnóstico rápido de cada uno. En Origin, `origin pr requirements <n>` ya avisa si la rama está contenida en otra o apunta a la rama de otro PR.
3. Entregá una lista, un PR por línea: número, título en humano, **MODERNIZE**, **REWORK** o **CLOSE** y la evidencia en una frase. Poné primero los **CLOSE**, que son los que más limpian.
4. Esperá a que Franco elija y aplicá el flujo completo solo a los que apruebe.

## Entender qué buscaba el PR y qué cambió alrededor

Leé el contexto completo del PR (`origin pr view <n> --comments`, `origin pr diff <n>`, hilos de Bugbot y checks; o equivalentes con `gh`). Anotá el head actual, la base real del PR (casi siempre `main`, no la rama local) y el `merge-base` para separar lo que trajo el PR de lo que entró a `main` después. Antes de juzgar la implementación, escribí en una frase el objetivo más chico y coherente que buscaba.

Revisá los commits que entraron a `main` desde ese `merge-base` y buscá PRs mergeados o abiertos que toquen los mismos archivos o el mismo problema (`origin pr list --state merged --file <ruta>` o `gh pr list --state merged`). Mirá más allá de los conflictos de líneas:

- ¿Ya se resolvió el mismo problema para el equipo?
- ¿Cambiaron APIs, tipos, tablas, dependencias o límites entre módulos?
- ¿Ahora ambos lados aplican la misma regla o dejaría dos formas de hacer lo mismo?
- ¿El código que tocaba se borró, movió o simplificó a propósito?
- ¿Lo que aporta todavía vale lo que cuesta mantenerlo?

## Veredicto antes de pushear

- **MODERNIZE:** el objetivo sigue sirviendo y el enfoque sigue siendo el correcto. Rebaseá, verificá y actualizá la rama.
- **REWORK:** el objetivo sigue sirviendo, pero un rebase mecánico conservaría una forma equivocada. Explicá la reescritura más chica que funcione y frená antes de pushear (salvo que Franco ya haya pedido rehacerlo).
- **CLOSE:** otro PR lo reemplazó, quedó obsoleto, va en otra dirección o ya no justifica el costo. Dá evidencia concreta y frená: no rebasees una rama que no sirve ni cierres sin permiso explícito.

Animate a recomendar **CLOSE**: ni la edad sola es prueba ni el esfuerzo ya invertido justifica mantenerlo vivo.

## Rebasear sin perder la intención (solo MODERNIZE)

1. Creá una rama local o un worktree descartable en el head anotado del PR.
2. Rebaseá sus commits sobre la base recién traída.
3. Resolvé cada conflicto respetando la intención del PR y las reglas actuales de `main`. Si un conflicto expone un desacuerdo de producto o arquitectura, frená y consultá en vez de adivinar.
4. Compará la serie de commits antes y después con `git range-diff` y revisá el diff final para confirmar que no se perdió nada buscado ni volvió código que `main` ya había borrado.
5. Corré los checks del repo para la parte tocada, separando fallas reales de fallas previas o de infraestructura.
6. Pusheá con `--force-with-lease` atado al head anotado. Si después Franco quiere cuidarlo hasta el verde, seguí con `babysit-pr`.

## Reporte

Arrancá con **MODERNIZE**, **REWORK** o **CLOSE** y la razón. Después:

- qué cambió de importante en `main`;
- choques de fondo (o confirmar que no hay);
- resultado del rebase y del push, si se hicieron;
- checks corridos y resultado (y qué quedó sin comprobar, si algo no pudo correrse);
- qué falta decidir o hacer, con el link al PR.
