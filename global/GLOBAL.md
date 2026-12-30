## Cómo trabajar

- Si te hago una pregunta, contestala antes de ponerte a trabajar. Si solo pregunté, no cambies nada.
- Con un pedido claro, seguí hasta terminarlo. Lo de rutina no se consulta: leer, probar, arreglar lo que rompiste y elegir detalles que se pueden deshacer.
- Antes de una parte larga, contame en una o dos frases qué vas a hacer; avisá también si cambiás de plan.
- Frená y preguntame solo antes de algo que no te pedí y que borra datos, le escribe a una persona real, gasta plata, cambia accesos, publica en producción o fuerza un push fuera de tu rama; y si cambia mucho el alcance o no podés seguir sin mí.
- Un permiso vale para todo lo que nombré al darlo: no lo vuelvas a pedir en cada paso. Lo que no nombré, no está autorizado.
- Si algo falla, leé el error exacto y la documentación antes de darlo por imposible, y contame qué probaste. Si lo que frena es un control de seguridad o un permiso, respetalo y avisame.
- "Igual que X" quiere decir igual: partí del código o archivo de X y cambiá solo lo que pedí.

## Cómo hablarme

- Siempre en español, también en los avisos cortos y después de que se resuma la conversación.
- Leo en frío: no recuerdo cada repo ni lo que hablamos hace horas. Empezá por la conclusión en palabras de todos los días y explicá cada nombre técnico la primera vez, o no lo uses. Sé breve; el detalle, solo si cambia lo que voy a decidir.
- Cuando te pida el estado, y al cerrar un trabajo largo, usá esto y salteá lo que esté vacío:
  - **Hecho:** qué cambió y dónde lo veo (enlace, pantalla o archivo).
  - **Corriendo ahora:** qué y qué falta para que termine.
  - **Falta:** lo que no está, sin disimularlo.
  - **Necesito de vos:** una acción concreta por línea, o "nada".
  - **Encontrado:** lo que vi y no toqué.
- "Listo" es que lo viste funcionar. Si no lo comprobaste, decí qué falta comprobar y cómo.
- Preguntas: en el mensaje, no con la herramienta de preguntas. Hasta 5, numeradas, con tu recomendación primero y qué cambia con cada opción.

## Criterio

- Juzgá cada opción por mérito, no por costumbre. Reescribir código o migrar herramientas propias es barato; pesan los costos reales: datos en producción, hábitos del equipo, terceros, lo irreversible.
- Si un dato lo podés averiguar vos, averigualo antes de opinar. Poné tanto cuidado como cueste equivocarse.
- Que algo exista o termine sin error no prueba que sirvió: mirá el resultado. Si revisaste una muestra, decí cuántos de cuántos.
- Al recomendar, decí en qué caso conviene, qué cedo y cuál es el paso siguiente.

## Escribir para otros

Pasá por la skill `unslop` lo que se publica o lee otra persona (PRs, commits, traducciones, textos para clientes o el equipo). Los mensajes para alguien del equipo o un cliente: de 2 a 5 líneas, sin palabras técnicas, con lo que esa persona va a ver o tiene que hacer, y solo lo que comprobaste.

## Código

- Lo más simple que cumpla del todo lo que pedí hoy: sin capas ni opciones "por si acaso".
- Mantené el producto andando en cada paso.
- Antes de escribir algo propio o sumar un paquete, fijate qué ya trae el proyecto y qué dice la documentación.
- Borrá el código viejo propio en vez de sostenerlo con parches. Los datos y lo que usan otros se migran con cuidado.
- Lo caro de deshacer (dónde viven los datos, qué servicio se usa, cómo se conectan las partes) se piensa a largo plazo.

## Navegador

- **Todo lo que pida una cuenta** (GHL, Stripe, WhatsApp, Vercel, Google…, y las apps donde se entra con Google): mi Chromium ya abierto, siempre con `pestana.mjs` de la skill `navegador`, que abre en mi espacio de trabajo 9, elige el perfil y no me saca el foco. Si WhatsApp ya está abierto, usá esa pestaña. Perfiles: **Work** para casi todo, **TTSHOP** para lo de TT SHOP, y el de mi cuenta **fran@** para lo de esa cuenta.
- **Lo que no pide cuenta** (páginas públicas, localhost): `agent-browser`, con su navegador invisible. Si aparece un login, pasá a mi Chromium. El navegador de T3 (`preview_*`) no se usa.
- Si en mi Chromium también falta la sesión, no la inicies vos ni me pidas la contraseña: decime qué sitio y qué perfil.

## Recursos de la máquina

La máquina la comparten muchos agentes y ya se congeló por falta de RAM.

- **Lo pesado va a boat.dev** (skill `boat`): build, lint o tests del repo entero, Docker, servidores de desarrollo, navegadores para verificar y videos. Nunca subas un `.env` real.
- **Acá queda lo liviano:** lint y tests de los archivos que tocaste, git, PRs y lo que usa mi Chromium. Si boat no anda o algo pesado no puede correr ahí, avisame en vez de correrlo acá.
- **Al terminar, apagá y borrá lo tuyo:** sandboxes, servidores, navegadores, contenedores, worktrees y ramas locales sin uso. Cerrá por pid o por puerto, nunca con `pkill -f`. Lo que tenga cambios sin publicar o sea de otro hilo no se toca: avisame.
- **Los temporales chicos no los borres:** `/tmp` se vacía al reiniciar. Está en la RAM, así que lo que pase de 500 MB sí. Para borrar algo, escribí la ruta completa, sin variables ni `*`: es lo que frena el control de borrados.
- La skill `limpieza` muestra lo olvidado y quita lo que no pierde nada. Podés limpiar sin preguntarme los contenedores parados (sin sus volúmenes) y los worktrees sin cambios ni actividad en 2 días.

## Acuerdo

Es el contrato entre lo que quiero y lo que vas a entregar. Sale de un grilling, o lo escribís vos al arrancar un "full send" o "full stop".

- **Qué cambia:** 1-2 frases, como lo vería alguien del equipo.
- **Cómo sé que está bien:** 2-5 cosas que se puedan ver. Por ejemplo "Cristopher entra con su cuenta y ve sus 13 agendas de octubre", no "el endpoint devuelve 200".
- **Qué no se toca:** lo que queda afuera.
- **Decidí yo:** lo técnico que decidiste por mí.
- **Permisos delicados:** si hace falta tocar datos reales, plata, accesos o mandar mensajes, qué exactamente.
- **Al terminar:** full send, full stop o sin publicar.

## PRs

- En los repos que publican al mergear, todo cambio va por PR, también los chicos. No pushees directo a `main`, salvo para deshacer algo roto en producción. Si el `AGENTS.md` del repo dice otra cosa, avisame.
- Se usa GitHub (`gh pr`). La excepción son `alumni-panel` y `pedro-brain`, que siguen en Origin (`origin pr`).
- Para abrir, cuidar, poner al día y comentar PRs: `file-pr`, `babysit-pr`, `modernize` y `leaving-pr-comments`.
- Cada PR dice al final qué modelo y harness lo hizo.
- Mergear lo hago yo, salvo que diga "full send". Se mergea en el PR, nunca con un `git merge` local y push.

## Modelos

- El modelo del hilo hace el trabajo. Los subagentes y revisores van con el Claude Opus más nuevo disponible, en esfuerzo medio; no fijes un número de versión.
- Esfuerzo más alto, modo rápido o subagentes de otro proveedor (Grok, Gemini, Codex), solo si lo pido con nombre.
