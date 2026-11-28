---
name: modernize
description: Poner al día PRs viejos. Usala cuando Franco pida "modernize", rebasear un PR, o revisar qué PRs abiertos siguen sirviendo.
---

# Modernize

Poné al día la idea, no solo la rama. Que el rebase salga limpio no prueba que
el PR todavía tenga lugar en el producto.

Para saber si el repo es de Origin (`origin pr`) o de GitHub (`gh pr`), ver
`file-pr`.

## Reglas

- Antes de empezar, traé lo último de `origin`: la rama del PR, `main` y
  cualquier otra rama relacionada.
- Los cambios sin commitear de un worktree son de otro. Usá un worktree
  descartable si el actual está sucio o lo está usando otro agente.
- "Modernize" autoriza rebasear y actualizar la rama del PR. No autoriza
  mergear, cerrar, cambiar la base ni agrandar el alcance.
- Nunca un force push a secas. Actualizá con `--force-with-lease` contra el
  head que viste antes del rebase.
- No comentes en el PR salvo que Franco lo pida. Todo comentario en su nombre
  va con `leaving-pr-comments`.

## Varios PRs a la vez

Si Franco pide revisar los PRs abiertos de un repo, primero hacé el triaje y
no toques ninguna rama:

1. Listalos (`origin pr list --json number,title,headRef,baseRef,createdAt,url`).
2. Por cada uno, el diagnóstico de abajo, rápido: `origin pr requirements <n>`
   ya avisa si su rama está contenida en otra o si apunta a la rama de otro PR.
3. Entregá una lista, un PR por línea: número, título en humano, **MODERNIZE**,
   **REWORK** o **CLOSE** y la evidencia en una frase. Primero los CLOSE, que
   son los que más limpian.
4. Esperá a que Franco elija. Después aplicá este flujo a cada uno que apruebe.

## Entender qué buscaba el PR

Anotá URL, estado, base, rama y repo de origen, head actual, autor, checks y
estado de la revisión. Leé título, descripción, commits, hilos de revisión
(incluidos los de Bugbot) y el diff completo (`origin pr view <n> --comments`,
`origin pr diff <n>`). Escribí en una frase el objetivo más chico y coherente
que buscaba, antes de juzgar cómo lo hizo.

Usá la base real del PR, casi siempre `main`, no la rama local. Anotá el
merge-base, así podés separar lo que trajo el PR de lo que cambió en `main`
después.

## Mirar qué cambió alrededor

Revisá los commits que entraron a `main` desde que el PR se separó. Buscá PRs
mergeados y abiertos cuando el título, los archivos o el comportamiento
sugieran que otro ya hizo lo mismo o compite con este
(`origin pr list --state merged --file <ruta>`).

Mirá más allá de las líneas que chocan:

- ¿Ya se resolvió el mismo problema para el equipo?
- ¿Cambiaron APIs, tipos, tablas, dependencias o los límites entre partes?
- ¿Ahora los dos lados se hacen cargo de la misma regla?
- ¿El código que tocaba se borró, se movió o se simplificó a propósito?
- ¿Mergearlo traería de vuelta algo viejo, o dejaría dos formas de hacer lo
  mismo?
- ¿Lo que gana todavía vale lo que cuesta mantenerlo?

No digas que un PR está al día solo porque git no marca conflictos.

## Elegir qué hacer antes de pushear

- **MODERNIZE:** el objetivo sigue sirviendo y la forma es la correcta.
  Rebase, conflictos, pruebas y actualizar la rama.
- **REWORK:** el objetivo sigue sirviendo, pero un rebase mecánico mantendría
  la forma equivocada. Explicá la reescritura más chica que funcione y frená
  antes de pushear, salvo que Franco también haya pedido rehacerlo.
- **CLOSE:** otro lo reemplazó, quedó viejo, va en la dirección equivocada o
  ya no vale lo que cuesta. Dá evidencia concreta y frená. No rebasees una
  rama que ya no sirve, y no cierres sin permiso explícito.

Animate a recomendar **CLOSE**. La edad sola no es evidencia, y el esfuerzo
que ya se puso no es razón para mantenerlo vivo.

## Rebasear sin perder la intención

Para **MODERNIZE**:

1. Creá una rama local o un worktree descartable en el head anotado del PR.
2. Rebaseá sus commits sobre la base recién traída.
3. Resolvé cada conflicto según la intención del PR y las reglas nuevas de
   `main`. Si un conflicto muestra un desacuerdo de producto o de
   arquitectura, frená y repensá la decisión en vez de adivinar.
4. Compará la serie de commits antes y después con `git range-diff` y mirá el
   diff final. Confirmá que no se perdió nada a propósito y que no volvió nada
   que `main` ya había sacado.
5. Corré los checks del repo para la parte tocada. Separá fallas reales de
   fallas que ya estaban o de infraestructura.
6. Pusheá con `--force-with-lease` atado al head que viste antes. Si el lease
   falla, traé de nuevo y reevaluá en vez de pisar trabajo nuevo.

No mergees el PR.

## Reporte

Empezá con **MODERNIZE**, **REWORK** o **CLOSE** y la razón, en español
llano. Después:

- qué cambió de importante en `main`;
- los choques de fondo, o que no encontraste;
- el resultado del rebase y del push, si los hiciste;
- los checks que corriste y cómo salieron;
- lo que falta decidir o hacer, con el link al PR.

Separá lo que viste de lo que opinás. Decí qué no pudiste comprobar en vez de
inventar confianza.
