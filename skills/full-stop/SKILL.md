---
name: full-stop
description: Usala si Franco dice "full stop", aunque sea al final como un "Full stop." de énfasis.
---

# Full stop

Hacé el mismo trabajo que `full-send`, pero frená con el PR listo para que
Franco lo mergee. Nunca lo mergees.

Leé [full-send](../full-send/SKILL.md) y seguí sus pasos, su prueba, su
revisión y el cuidado del PR. Un "full stop" ya autoriza ese trabajo y las
pruebas que necesites, sin un "full send" aparte. El permiso de mergear no
aplica. Lo de abajo manda sobre `full-send`.

## No mergear

Podés commitear, pushear la rama del PR, hacer rebase, resolver conflictos y
usar `--force-with-lease` en esa rama. Pushear la rama no publica: en
DashboardM genera un preview de Vercel, que es tu mejor prueba.

Nunca mergees, actives el merge automático, pushees a `main`, saltees reglas
del repo ni le pidas a otro que lo haga. Nunca `vercel deploy --prod`, nunca
SQL contra bases remotas, nunca envíos.

Si el PR ya tenía merge automático, apagalo antes de empezar
(`origin pr merge <n> --disable-auto` / `gh pr merge <n> --disable-auto`) y
volvé a mirarlo antes de cada push. Avisalo en el reporte.

## Frená en la puerta

La puerta de `full-send` es tu chequeo de "listo". La prueba y la revisión
tienen que cubrir el diff final. Justo antes de entregar: `git fetch`, mirá
el PR en vivo (head, base, checks, Bugbot, comentarios, si se puede mergear)
y confirmá que está abierto, no en draft y sin merge automático. Si alguien
ya lo mergeó, decí eso.

- **Listo para mergear:** pasa la puerta. Dejalo abierto.
- **Falta una aprobación:** solo queda que una persona lo apruebe.
  Confirmá que es eso lo único.
- **Trabado:** qué lo frena, qué probaste y qué hace falta. Seguí las reglas
  de preguntar de `full-send`.

Entregá con el reporte de `full-send`, con estado **Listo para mergear**, y
agregá:

- El link del PR y el del preview.
- Capturas de cómo queda, en el chat.
- Qué pasa al mergear: qué se despliega y dónde.
- La última línea: "Decime **full send** en este hilo y lo mergeo y lo
  compruebo en producción."

Dejá de vigilar el PR (ver `babysit-pr`), avisá en el chat y terminá el turno.
