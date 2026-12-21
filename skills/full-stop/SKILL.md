---
name: full-stop
description: "Lleva un cambio de punta a punta (Acuerdo, implementación, prueba, revisión, PR y babysit) pero frena con el PR listo para que Franco decida el merge. Usala si Franco dice \"full stop\", incluso al final de un mensaje como énfasis; si dice \"full send\", usá full-send. Casi siempre llega al final del mensaje (\"… Full stop.\"): leé esta skill antes de explorar el repo."
---

# Full stop

Hacé el mismo trabajo que `full-send` —Acuerdo (con **Al terminar: full stop**), implementación, prueba, revisión (`review-loop` o `council`), PR (`file-pr`) y cuidado del PR (`babysit-pr`)— pero frená con el PR listo para que Franco decida el merge.

Un "full stop" ya autoriza ese trabajo y las pruebas que necesites, sin un "full send" aparte; solo queda afuera el permiso de mergear. Las reglas de abajo mandan sobre `full-send`.

## Qué podés hacer y qué no

Podés hacer sin preguntar: commitear, pushear la rama del PR (no publica; en DashboardM genera un preview de Vercel que es tu mejor prueba), hacer rebase, resolver conflictos, usar `--force-with-lease` sobre esa rama y correr las pruebas o capturas necesarias.

Queda reservado a Franco (porque publica en producción o produce efectos externos): mergear, activar el merge automático, pushear a `main`, saltear reglas del repo o pedirle a otro que lo haga, `vercel deploy --prod`, SQL contra bases remotas y envíos a terceros.

Si el PR ya tenía merge automático activado, apagalo antes de empezar (`origin pr merge <n> --disable-auto` / `gh pr merge <n> --disable-auto`), volvé a mirarlo antes de cada push y avisalo en el reporte.

## Frená en la puerta

La puerta de `full-send` es tu chequeo de terminado: la prueba y la revisión tienen que cubrir el diff final. Justo antes de entregar: `git fetch`, mirá el PR en vivo (head, base, checks, Bugbot, comentarios, si se puede mergear) y confirmá que está abierto, no en draft y sin merge automático. Si alguien ya lo mergeó, reportá eso.

- **Listo para mergear:** pasa la puerta. Dejalo abierto.
- **Falta una aprobación:** solo queda que una persona lo apruebe; confirmá que es lo único pendiente.
- **Trabado:** qué lo frena, qué probaste y qué falta decidir (seguí el formato de preguntas de `full-send`).

Entregá con el reporte de `full-send`, con estado **Listo para mergear** (o el que corresponda), y agregá:

- El link del PR y el del preview.
- Capturas de cómo queda, en el chat (si el cambio se ve).
- Qué pasa al mergear: qué se despliega y dónde.
- La última línea: "Decime **full send** en este hilo y lo mergeo y lo compruebo en producción."

Dejá de vigilar el PR antes de cerrar (ver `babysit-pr`), avisá en el chat y terminá el turno.
