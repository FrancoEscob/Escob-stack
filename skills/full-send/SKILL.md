---
name: full-send
description: "Lleva un cambio de punta a punta sin frenar: Acuerdo, implementación, prueba, revisión, PR, merge a producción y comprobación en vivo. Usala solo cuando Franco diga explícitamente \"full send\"; si dice \"full stop\" o no autorizó el merge, no la uses."
---

# Full send

Si Franco dijo "full send" es porque no va a mirar este hilo. Llevá el trabajo desde donde está hasta un PR mergeado y comprobado en producción (o frenado en `full-stop` si cae en "Cuándo frenar"). Nadie lee mensajes intermedios. Sin un "full send" explícito, no asumas esta autonomía.

Permisos incluidos:

- Mergear el PR cuando pase "Puerta". En los repos de Franco mergear a `main` publica en producción; por eso después lo comprobás ahí.
- Hacer rebase y `--force-with-lease` sobre la rama de este PR.
- Probar sin preguntar: correr la app, usar el navegador disponible con la cuenta de prueba y sacar capturas (reemplaza cualquier regla de pedir permiso antes de probar).

Lo listado en "Cuándo frenar" solo está autorizado si el Acuerdo lo nombra en **Permisos delicados** y Franco lo aprobó.

## Flujo

0. **Acuerdo.** Si en el hilo ya hay un Acuerdo (por ejemplo de `grilling`), es tu contrato; si Franco pidió grilling primero, esperá su OK antes de tocar código. Si no hay Acuerdo, escribí uno al arrancar siguiendo la sección **Acuerdo** de las instrucciones globales (con **Al terminar: full send**). Si el trabajo va a tocar algo de "Cuándo frenar", nombralo en **Permisos delicados** y pedí ese OK ahora, una sola vez, junto con cualquier otra decisión o acceso. Con el OK, no lo vuelvas a pedir después.
1. **Cambio.** Si estás en `main`, creá una rama primero. Hacé el cambio más chico que cumpla el Acuerdo.
2. **Prueba.** Ver "Prueba".
3. **Revisión.** Usá `review-loop`. Si el cambio es grande o toca algo de "Cuándo frenar", usá `council`.
4. **PR.** Abrilo con `file-pr`.
5. **Cuidado del PR.** Usá `babysit-pr` hasta que pase "Puerta".
6. **Merge.** Cuando pase "Puerta", mergeá desde el PR.
7. **Comprobación en producción.** Esperá a que el deploy de `main` quede `READY` y probá el cambio en el dominio real con la cuenta de prueba y captura. Si falla, primero deshacelo: abrí un PR con `git revert <sha del merge>` y mergealo enseguida sin esperar a Bugbot. Después avisá.
8. **Reporte.** Entregá con el formato de "Reporte".

Seguí activo del paso 1 al 8 sin cortar antes de terminar. Para esperar checks, Bugbot o el deploy, dejá puesto el aviso que explica `babysit-pr` y recién ahí terminá el turno: el aviso te despierta. Sin un aviso puesto, el trabajo queda trabado, porque nadie va a volver a escribirte. Si frenás antes del merge, cortá primero la vigilancia del PR (ver `babysit-pr`).

## Prueba

Prueba es evidencia vista por vos en esta sesión (salida de comando, reproducción, captura) que cubre cada punto de "Cómo sé que está bien" del Acuerdo y cada cambio del diff.

- **Bug:** reproducí el fallo, aplicá el arreglo y mirá pasar la misma reproducción. Si todavía no se conoce la causa, usá `diagnosing-bugs`.
- **Checks del repo:** corré los que correría CI (están en su `AGENTS.md`; en DashboardM, `pnpm check:all`).
- **Test de regresión:** si el bug o comportamiento nuevo no tiene cobertura y el repo tiene suite de tests, agregá un test puntual que falle sin el cambio.
- **UI:** abrí la app o el preview del PR con la cuenta que corresponda; un test verde con mocks no prueba lo que ve el equipo. Para capturas en el PR, ver `file-pr`.
- **Datos:** contrastá con una consulta de solo lectura a la fuente real (GHL, warehouse), no solo con lo que muestra la pantalla.

Si no encontrás cómo probar algo, no tenés confianza: frená.

## Puerta

Mergeá solo si todo esto se cumple sobre el último commit del PR:

- La prueba cubre cada punto del Acuerdo y cada cambio del diff.
- Los checks están en verde (`origin pr checks` / `gh pr checks`), incluidos el build de Vercel y los checks requeridos.
- Bugbot terminó y cada hallazgo está arreglado o contestado con su razón.
- `review-loop` o `council` aprobó, o cada desacuerdo quedó escrito con su razón.
- Si el cambio se ve, la descripción del PR incluye capturas de antes y después (o explica por qué no se pudieron sacar, ver `file-pr`).
- Ninguna persona pidió cambios sin resolver.
- La rama está al día con `main` y el repo permite mergear (`origin pr requirements` sin bloqueos / `gh pr view --json mergeable`).
- El PR no lleva trabajo de otro agente ni cambios ajenos.

Mergeá en el PR con `origin pr merge <n> --squash` o `gh pr merge <n> --squash` (o el método de los últimos mergeados del repo), como indican las instrucciones globales (**PRs**). No uses `--admin`, `--bypass-rules` ni `--base-ok`: saltear las protecciones del repo deja pasar código sin checks.

## Cuándo frenar

Aunque Franco haya dicho "full send", no mergees solo en estos casos si el Acuerdo aprobado no los nombra; completá el flujo de `full-stop` y frená con el PR listo:

- SQL o migraciones contra bases remotas; ingest, sync, backfill o cron.
- Algo que manda mensajes a leads, clientes o al equipo (GHL, email, WhatsApp, Slack).
- Plata, facturación, permisos, roles o login.
- Borrar datos.
- El primer deploy de algo nuevo, y `alumni-panel` (se publica con `vercel deploy --prod` desde una rama, fuera del merge).

Frená y preguntá también si no podés probar el cambio, si la puerta no pasa y no lo podés arreglar solo, si el objetivo es ambiguo de una forma que cambia el resultado, o si otro PR, hilo o commit ya resolvió lo mismo.

Para preguntar: dejá de vigilar el PR (`babysit-pr`), escribí en el chat y terminá el turno. Incluí qué cambio es, qué te traba, las opciones con tu recomendación primero, y los links al PR y al hilo. Todo lo demás decidilo vos y anotalo en el reporte.

## Reporte

Español llano, sin tablas, sin siglas ni nombres de archivos arriba. Arrancá por el estado: **Mergeado y comprobado**, **Listo para mergear** (si frenaste por "Cuándo frenar") o **Trabado: <por qué>**.

```
**Mergeado y comprobado.** <qué cambió, como lo vería el equipo, en 1-2 frases>
PR: <link>

**El Acuerdo**
- ✅ <punto> — <cómo lo comprobé> (captura)
- ❌ <punto> — <qué falta y por qué>

**Hecho:** lo que decidí por vos, una línea por cosa.
**Falta:** nada, o qué.
**Necesito de vos:** nada, o la acción concreta.
**Encontrado:** lo que vi y no toqué.
**Deshacer:** PR con `git revert <sha del merge>`
**Mensaje para el equipo:** (solo si lo van a notar)

Detalle: commit del merge, deploy, revisión (rondas y veredicto), hallazgos de Bugbot.
```
