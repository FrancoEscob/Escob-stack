---
name: full-send
description: Usala si Franco dice "full send".
---

# Full send

Si Franco dijo "full send" es porque no va a mirar este hilo. Llevá el trabajo
desde donde está hasta un PR mergeado y comprobado en producción, sin él. Nadie
lee tus mensajes intermedios. Si Franco no lo pidió de forma clara, no asumas
esta autonomía.

Franco te da permiso para:

- Mergear el PR cuando pase la puerta. En sus repos mergear a `main` publica en
  producción; por eso después lo comprobás ahí.
- Hacer rebase y `--force-with-lease` sobre la rama de este PR.
- Usar sin preguntar las pruebas que necesites: correr la app, el navegador de
  T3, browser-harness con la cuenta de prueba, capturas. Esto reemplaza
  cualquier regla de "preguntar antes de probar".

No te da permiso para lo que está en "Cuándo frenar".

## Pasos

0. **Acuerdo.** Si en el hilo hay un Acuerdo (salió de un grilling), es tu
   contrato. Si Franco pidió grilling primero, no arranques hasta que diga OK.
   Si no hay Acuerdo, escribí uno corto al principio de tu primer mensaje con
   el formato de las instrucciones globales (si no lo tenés: Qué cambia · Cómo
   sé que está bien, los criterios de aceptación en cosas que se puedan ver ·
   Qué no se toca · Decidí yo · Al terminar). Lo que necesites de Franco (una
   decisión, un acceso) pedilo ahora, no a la mitad.
1. **Hacé el cambio** más chico que cumpla el Acuerdo. Si estás en `main`,
   creá una rama primero. Arreglá el caso que pasó, no todos los que podrían
   pasar.
2. **Probalo.** Ver "Prueba".
3. **Revisión.** Usá `sol-loop`. Si el cambio es grande o toca algo de
   "Cuándo frenar", usá `council`.
4. **Abrí el PR** con `file-pr`. Antes, rebase sobre el último `main`. Sumá a
   la descripción una línea con cómo lo probaste.
5. **Cuidá el PR** con `babysit-pr`: Bugbot, el preview de Vercel, los checks
   y los comentarios. Arreglá lo real y probá cada arreglo antes de pushearlo.
6. **Mergeá** cuando pase la puerta.
7. **Comprobá en producción.** Esperá a que el deploy de `main` quede `READY`
   y probalo en el dominio real con la cuenta de prueba, con captura. Si falla,
   primero deshacelo: PR con `git revert <sha del merge>`, mergeado enseguida
   sin esperar a Bugbot. Después avisá.
8. **Reporte.** Ver "Reporte".

Seguí activo del paso 1 al 8. Si terminás el turno con checks o Bugbot
pendientes, el trabajo se corta, porque nadie te va a volver a escribir.
Esperá con el watcher de `babysit-pr`, así algo te despierta cuando el PR
cambia. Nunca con polling ni `sleep` en bucle. Si parás antes del merge,
dejá de vigilarlo primero (ver `babysit-pr`).

## Prueba

Prueba es algo que viste vos en esta sesión: salida de un comando, una
reproducción, una captura. Tiene que cubrir cada punto de "Cómo sé que está
bien" del Acuerdo y cada cambio del diff.

- Bug: reproducí el fallo, aplicá el arreglo y mirá pasar la misma
  reproducción.
- Corré los checks del repo, los que correría un CI (están en su `AGENTS.md`;
  en DashboardM, `pnpm check:all`).
- Si ese comportamiento no tiene test y el repo tiene dónde ponerlo, agregá
  uno que falle sin el arreglo.
- UI: abrí la app o el preview del PR y mirala con la cuenta que corresponda.
  Un test verde con mocks no prueba lo que ve el equipo. Sacá capturas de
  antes y después, y ponelas en el PR si tenés cómo subirlas.
- Datos: contrastá con una consulta de solo lectura a la fuente real (GHL,
  warehouse), no solo con lo que muestra la pantalla.

Si no encontrás cómo probar algo, no tenés confianza: frená.

## Puerta

Mergeá solo si todo esto es cierto sobre el último commit del PR:

- La prueba cubre cada punto del Acuerdo y cada cambio del diff.
- Los checks están en verde (`origin pr checks` / `gh pr checks`): el build
  de Vercel y cualquier check requerido.
- Bugbot terminó y cada hallazgo está arreglado o contestado con su razón.
- `sol-loop` o `council` aprobó, o cada desacuerdo quedó escrito con su razón.
- Ninguna persona pidió cambios sin resolver.
- La rama está al día con `main` y el repo dice que se puede mergear
  (`origin pr requirements` sin bloqueos / `gh pr view --json mergeable`).
- El PR no lleva trabajo de otro agente ni cambios ajenos.

Mergeá en el PR, con `origin pr merge <n> --squash` o `gh pr merge <n>
--squash` (o el método que usen los últimos mergeados del repo). Nunca con un
`git merge` local y push a `main`: el PR queda abierto para siempre y nadie
sabe qué se publicó. Nunca con `--admin`, `--bypass-rules` ni `--base-ok`.

## Cuándo frenar

Esto no se mergea solo aunque Franco haya dicho "full send". Hacé todo lo de
`full-stop` y frená con el PR listo:

- SQL o migraciones contra bases remotas; ingest, sync, backfill o cron.
- Algo que manda mensajes a leads, clientes o al equipo (GHL, email,
  WhatsApp, Slack).
- Plata, facturación, permisos, roles o login.
- Borrar datos.
- El primer deploy de algo nuevo, y alumni-panel (se publica con
  `vercel deploy --prod` desde una rama, fuera del merge).

Preguntá también si no podés probar el cambio, si la puerta no pasa y no lo
podés arreglar solo, si el objetivo es ambiguo de una forma que cambia el
resultado, o si otro PR, hilo o commit ya resolvió lo mismo.

Para preguntar: dejá de vigilar el PR, preguntale en el chat y terminá el
turno. El mensaje tiene que entenderse solo: qué cambio
es, qué te traba, las opciones con tu recomendación primero, el link al PR y
al hilo. Todo lo demás decidilo vos con criterio y anotalo en el reporte.

## Reporte

Español llano, sin siglas ni nombres de archivos arriba. Sin tablas.

```
**Mergeado y comprobado.** <qué cambió, como lo vería el equipo, en 1-2 frases>
PR: <link>

**El Acuerdo**
- ✅ <punto> — <cómo lo comprobé> (captura)
- ❌ <punto> — <qué falta y por qué>

**Blocked on me:** nada, o la pregunta.
**Changed:** lo que decidí por vos, una línea por cosa.
**Found:** lo que vi y no toqué.
**Deshacer:** PR con `git revert <sha del merge>`
**Mensaje para el equipo:** (solo si lo van a notar)

Detalle: commit del merge, deploy, revisión (rondas y veredicto), hallazgos de Bugbot.
```

El estado va al principio: **Mergeado y comprobado**, **Listo para mergear**
(si frenaste por "Cuándo frenar") o **Trabado: <por qué>**.
