# Revisión tanda `diseno`

Evaluación de `visual-cognitive-load` (propia, editada en `/home/franescob/Projects/visual-cognitive-load/skill/visual-cognitive-load/` en rama `v6-pruebas-de-contrato`), `SKILL-SET.md` (editado en la raíz de `SKILLS`) y las 11 skills de diseño de terceros (solo recomendación para `sources.json`, sin editar sus archivos).

---

## 1. Skills propias y guía del pack

### `visual-cognitive-load`
- **Veredicto:** ajustada (cambios puntuales; identidad, 5 capas, 5 modos, contrato de pantalla, pruebas de contrato y sonda conservados intactos).
- **Qué se cambió y por qué:**
  - En `SKILL.md`: se agregó cláusula de exclusión en `description` (Checklist #2) para no pisar a `stageshow`, las skills dedicadas de movimiento/gestos y `unslop`. Se sacaron tres absolutos sin alcance/motivo (Checklist #6): `(non-negotiable)` + contradicción interna con la propuesta provisional en Modo 2, `Never replace factual copy...` sin motivo en Modo 3, y `Never skip the tests.` sin alcance de modo/fallback en Contract Tests.
  - En `SKILL.md` (`## Handoffs`): se reemplazaron las 3 skills fantasma que no existen en el pack (`make-logo`, `anydesign`, `gridlines`) por las companion skills reales del pack, dejando explícito que ante conflicto en jerarquía o copy gana `visual-cognitive-load`.
  - En `references/`: `anti-generic-maya.md` (102 líneas) y `cognitive-science.md` (101 líneas) superaban las 100 líneas sin índice arriba (Checklist #10); se sumó un índice compacto en una línea en ambas y se quitó la mención en backticks a `gridlines` en `cognitive-science.md`. `ai-ui-traps.md`, `dashboards-and-tables.md`, `interactions-and-flows.md` y `ui-copy-unslop.md` quedaron sin cambios (todas < 85 líneas y limpias).
- **Vínculos agregados o corregidos:**
  - Eliminados (no existen en el pack): `make-logo`, `anydesign`, `gridlines`.
  - Agregados en `## Handoffs` (y exclusiones clave en `description`): `stageshow`, `remove-animations`, `choreograph`, `gestures`, `vercel-react-view-transitions`, `web-design-guidelines`, `vercel-composition-patterns` (además de los que ya estaban: `animate`, `emil-design-eng`, `break-ui`, `mobile-native`, `unslop`).
- **Dudas:**
  - `visual-cognitive-load` vive en su propio repo: si planeás compartirla públicamente fuera de tu pack, los nombres concretos en `description` (`stageshow`, `unslop`, etc.) quedan atados a tu pack. Hoy ya usaba nombres de companion skills en `Handoffs`, así que sigue la misma convención, pero conviene tenerlo en cuenta.
  - En `scripts/cognitive-probe.js:18`, si alguien pasa `--scope ".selector-que-no-existe"`, el script cae silenciosamente a `document.body` y reporta `scope: null` sin avisar en consola que el selector no matcheó. No se tocó el script en esta pasada; conviene decidir si querés que falle con exit != 0 o imprima un warning claro.
  - Checklist #3 (prueba de disparo con ~20 frases): quedó sin correr en esta pasada (ver sección de problemas transversales).

#### Diff resumido en `/home/franescob/Projects/visual-cognitive-load` (`v6-pruebas-de-contrato`, sin commitear)
3 archivos modificados (`+20 / -6` líneas; `SKILL.md` pasa de 184 a 194 líneas):
- `skill/visual-cognitive-load/SKILL.md`:
  - `description` (L5-11): añade `Not for faux marketing UI demos (stageshow), dedicated motion or gesture engineering (animate, remove-animations, choreograph, gestures), or standalone non-UI writing (unslop).`
  - Modo 2, paso 1 (L89): quita `(non-negotiable)` y reemplaza `Code explains the render; never propose structural redesigns from JSX/CSS alone` por `Code hides visual weight, spacing, and real data density, so do not finalize structural redesigns from JSX/CSS alone:` manteniendo intacto el fallback provisional.
  - Modo 3, paso 2 (L107): `Never replace factual copy or invent claims unasked during a polish pass.` -> `Do not replace factual copy or invent claims unasked during a polish pass, because that silently changes product meaning.`
  - `Contract Tests` / Runner (L137): `Never skip the tests.` -> `In Design and Redesign, do not skip contract tests; if no runner can reach the screen, mark affected rows \`pending\` with why and bring it to the owner.`
  - `## Handoffs` (L185-194): reemplaza la lista vieja (que citaba `make-logo`, `anydesign`, `gridlines`) por 4 grupos con todas las skills de diseño reales del pack y regla de precedencia.
- `skill/visual-cognitive-load/references/anti-generic-maya.md`: suma línea `**Contents:**` arriba (L5).
- `skill/visual-cognitive-load/references/cognitive-science.md`: suma línea `**Contents:**` arriba (L5) y quita `; backing \`gridlines\`` en L73.

---

### `SKILL-SET.md` (en la raíz de `SKILLS`)
- **Veredicto:** ajustada.
- **Qué se cambió y por qué:**
  - Faltaba `stageshow`, seguía usando rutas con barra (`animate/`, `visual-cognitive-load/SKILL.md`) en vez del `name` portable de cada skill, y hardcodeaba `Next 16` (fecha/versión que vence).
  - Se reorganizó por tipo de trabajo (Copy, Faux Product Illustrations, Motion & Micro-Interactions, Mobile/Stress/Code Hygiene) con regla explícita de precedencia ante contradicciones reales del pack (`web-design-guidelines` en Title Case/comillas curvas, `remove-animations` sobre animaciones en superficies frecuentes, y `overscroll-behavior` entre `mobile-native` y `web-design-guidelines`).
- **Vínculos agregados o corregidos:** se agregó `stageshow`; se pasaron todas las referencias a `name` exacto sin barra; se actualizó `Next 16` a `React 19.3+ / Next.js App Router`.
- **Dudas:** ninguna.

---

## 2. Skills de terceros (solo recomendación para `sources.json`)

Resumen rápido: **2 quedan tal cual**, **9 necesitan override de `description` en `sources.json`** (4 de ellas citan skills que no existen en el pack, y 1 — `web-design-guidelines` — choca de frente con `visual-cognitive-load`). No recomiendo sacar ninguna hoy, salvo revisar `web-design-guidelines` y `emil-design-eng` si en la práctica ves que igual disparan de más.

### `stageshow` (Benji Taylor)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json` (ajuste leve).
- **Por qué:** su foco (miniaturas/ilustraciones de UI falsa y demos con cursor animado para marketing/feature cards) es muy distinto de `visual-cognitive-load`, pero la descripción actual usa lenguaje insistente (`even if they never say "faux UI"`) y podría competir cuando alguien pide un hero de landing con preview de producto.
- **Descripción sugerida para `sources.json`:**
  `"Build miniature faux product UI as a still illustration or animated cursor demo (app windows, dashboards, phones, terminals, bento tiles) for marketing pages, feature cards, or docs heroes. Use when asked for a mocked product shot, UI illustration, or animated walkthrough. Not for real working app screens or full landing-page layout (use visual-cognitive-load)."`
- **Vínculos:** agrega exclusión hacia `visual-cognitive-load`.
- **Dudas:** ninguna.

### `emil-design-eng` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json` (o evaluar sacarla si no usás sus recetas exclusivas).
- **Por qué:** es el monolito original de Emil (684 líneas) y hoy se pisa con `visual-cognitive-load` (`UI polish, component design`, `building or reviewing a UI component`) y con 5 skills más chicas del mismo Emil ya instaladas (`remove-animations`, `animate`, `choreograph`, `gestures`, `mobile-native`). Su valor único real es el resto: `clip-path`, crossfade con `blur(2px)`, `transform-origin` de popovers, tooltips instantáneos consecutivos (`data-instant`) y criterios de API de componentes (principios Sonner).
- **Descripción sugerida para `sources.json`:**
  `"Micro-interaction craft for UI components: button press feedback, popover transform-origin, instant subsequent tooltips, clip-path reveals, blur crossfades, and Sonner-style component API defaults. Use only when no narrower skill fits: use visual-cognitive-load for layout/hierarchy/copy/audits, remove-animations to strip motion, animate for single transitions, choreograph for multi-part motion, gestures for drag/swipe, and mobile-native for phone browser fixes."`
- **Vínculos:** deriva explícitamente a `visual-cognitive-load`, `remove-animations`, `animate`, `choreograph`, `gestures`, `mobile-native`.
- **Dudas:** su cuerpo sigue teniendo 684 líneas, un `Initial Response` rígido y `MUST use a markdown table` en reviews. Si en el uso real solo necesitás las 6 skills específicas de Emil, esta es la primera candidata a sacar.

### `remove-animations` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** el propósito es excelente y no se pisa con nadie, pero la descripción actual nombra 3 skills que no existen en el pack (`find-animation-opportunities`, `improve-animations`, `review-animations`).
- **Descripción sugerida para `sources.json`:**
  `"Audit and remove unnecessary UI animations (keyboard shortcuts, high-frequency surfaces, functional data, purposeless decoration) and clean up orphaned motion code. Edits code strictly to subtract. Use when an app feels slow, over-animated, or needs motion toned down. For adding motion use animate; for micro-interaction polish use emil-design-eng."`
- **Vínculos:** reemplaza `find-animation-opportunities`, `improve-animations`, `review-animations` por `animate` y `emil-design-eng`.
- **Dudas:** el cuerpo igual menciona `improve-animations` en el reporte (no se edita porque viene del upstream).

### `animate` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** nombra 2 skills inexistentes (`review-animations`, `improve-animations`) y la frase abierta `build a transition` se pisa con `choreograph`, `gestures` y `vercel-react-view-transitions`.
- **Descripción sugerida para `sources.json`:**
  `"Build a single purposeful UI animation or transition from scratch: decide whether it should animate, choose CSS/WAAPI/Motion, properties, easing, duration, interruptibility, and reduced motion. Use when adding or fixing one element's animation. Not for stripping motion (remove-animations), multi-element sequences (choreograph), drag/swipe physics (gestures), or React ViewTransition API (vercel-react-view-transitions)."`
- **Vínculos:** saca `review-animations` e `improve-animations`; enlaza con `remove-animations`, `choreograph`, `gestures`, `vercel-react-view-transitions`.
- **Dudas:** el cuerpo referencia `../pick-ui-library/SKILL.md` y `animate-expo`, que no están en el pack (efecto menor, solo al leerla).

### `choreograph` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** sus triggers `"too much going on"`, `"feels slow to open"` y `"multi-step"` son demasiado amplios y roban pedidos de `visual-cognitive-load` (saturación visual) o `remove-animations` (UI sobre-animada); además `view swap` y `siblings close the gap` rozan `vercel-react-view-transitions`.
- **Descripción sugerida para `sources.json`:**
  `"Coordinate multiple elements animating together: role casting, overlap vs. sequence, non-uniform stagger, shared timing families, and mid-flight interruption. Use when building or fixing staggered lists, hero entrances, multi-part icon/panel animations, or AnimatePresence/useAnimate sequences. Not for single-element transitions (animate), stripping excess motion (remove-animations), React ViewTransition (vercel-react-view-transitions), or visual clutter (visual-cognitive-load)."`
- **Vínculos:** agrega límites claros con `animate`, `remove-animations`, `vercel-react-view-transitions`, `visual-cognitive-load`.
- **Dudas:** ninguna.

### `gestures` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> queda tal cual.
- **Por qué:** descripción concreta y precisa sobre drag, swipe, fling, hold-to-confirm, Vaul y seguimiento 1:1 del dedo. No nombra skills fantasma en `description` ni compite con `visual-cognitive-load`. El roce menor en `pull-to-refresh` y `touch-action` con `mobile-native` se resuelve acotando `mobile-native`.
- **Vínculos:** sin cambios en `description` (el cuerpo nombra `pick-ui-library` y `animation-performance`, inexistentes en el pack, sin impacto en el disparo).
- **Dudas:** ninguna.

### `mobile-native` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** cita `animate-expo` (no existe en el pack) y el trigger `"Use when a web app is being built for or reviewed on mobile"` es demasiado amplio: puede dispararse en lugar de `visual-cognitive-load` al diseñar o auditar pantallas mobile, y `"a bottom sheet... or any touch interaction"` se pisa con `gestures`.
- **Descripción sugerida para `sources.json`:**
  `"Platform CSS and meta-tag fixes that make a web app feel native on phones: sticky hover, tap highlight flash, 100dvh/100svh, 16px inputs, touch-action: manipulation, overscroll-behavior, notch safe areas, button user-select, theme-color, and real-device checks. Use for phone browser quirks or PWA polish. Not for mobile layout/hierarchy/copy (visual-cognitive-load), drag/sheet physics (gestures), or animations (animate)."`
- **Vínculos:** quita `animate-expo`; separa claramente de `visual-cognitive-load`, `gestures`, `animate`.
- **Dudas:** contradice a `web-design-guidelines` en `overscroll-behavior: none` sobre `html` (ver problemas transversales).

### `break-ui` (Emil Kowalski)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** el cuerpo y el rol (stress-test con datos extremos realistas + toggle `Demo data / Worst case`) no se pisan con nada, pero la última oración de su descripción manda las críticas de diseño visual a `emil-design-eng` (en este pack corresponden a `visual-cognitive-load`) y cita la inexistente `review-animations`.
- **Descripción sugerida para `sources.json`:**
  `"Stress-test a UI component or screen with realistic worst-case data (long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, non-Latin text, emoji) behind a dev-only 'Demo data / Worst case' toggle, then report every break and fix. Use when asked to break, stress-test, or find data edge cases in a UI. Not for visual hierarchy or UX audits (use visual-cognitive-load)."`
- **Vínculos:** corrige `emil-design-eng` -> `visual-cognitive-load` y saca `review-animations`.
- **Dudas:** ninguna.

### `web-design-guidelines` (Vercel)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json` (prioridad alta) o evaluar sacarla.
- **Por qué:** es la colisión más fuerte de toda la tanda. Sus triggers actuales (`"review my UI"`, `"audit design"`, `"review UX"`, `"check my site against best practices"`) compiten directo contra `visual-cognitive-load` (Modo 4: Audit) y promueven revisar UI leyendo código estático sin mirar el render. Además, `references/command.md` contradice a `visual-cognitive-load` y `unslop` pidiendo Title Case y comillas curvas. Lo valioso que sí suma es el chequeo estático de accesibilidad/ARIA, foco, HTML semántico, `Intl.*`, formularios e hidratación.
- **Descripción sugerida para `sources.json`:**
  `"Static source-code compliance audit for web accessibility, semantic HTML, ARIA, focus-visible rings, form attributes, Intl i18n formatting, image CLS, and React hydration safety. Use only when asked specifically to audit accessibility/ARIA or run a static HTML/React hygiene check. Not for visual design, hierarchy, UX, or copy reviews (use visual-cognitive-load), and never override sentence-case or straight-quote copy rules."`
- **Vínculos:** cede explícitamente visual/UX/copy a `visual-cognitive-load`.
- **Dudas:** vale preguntarse si la usás lo suficiente como skill separada o si preferís sacarla; si queda, este override en `sources.json` es indispensable.

### `vercel-composition-patterns` (Vercel)
- **Veredicto:** recomendación para terceros -> queda tal cual.
- **Por qué:** descripción limpia (287 caracteres), bien enfocada en arquitectura de componentes React (compound components, evitar boolean props, React 19 `use()` sin `forwardRef`). Cero solapamiento con `visual-cognitive-load` ni con las skills de movimiento/mobile.
- **Vínculos:** no necesita cambios.
- **Dudas:** ninguna.

### `vercel-react-view-transitions` (Vercel)
- **Veredicto:** recomendación para terceros -> cambiar solo `description` en `sources.json`.
- **Por qué:** `"animate enter/exit of components, animate list reorder"` se pisa con `animate` y `choreograph`, y `"add page transitions, animate route changes"` empuja a animar rutas internas que `remove-animations` manda borrar si son de alta frecuencia (además el cuerpo dice *"Implement all applicable patterns"*).
- **Descripción sugerida para `sources.json`:**
  `"Implement native browser transitions in React 19.3+ / Next.js App Router using <ViewTransition>, addTransitionType, and view-transition CSS pseudo-elements (shared-element morphs, Suspense reveals, directional hierarchical navigation, list reorder without third-party motion libraries). Use only when the task calls for React's View Transition API. Not for high-frequency internal tabs/routes (see remove-animations), general CSS/Motion animations (animate), or multi-part choreography (choreograph)."`
- **Vínculos:** agrega fronteras con `remove-animations`, `animate` y `choreograph`.
- **Dudas:** ninguna.

---

## 3. Matriz de enrutamiento: cuál debe dispararse en cada caso

| Pedido del usuario | Skill que debe dispararse | Por qué no otra |
|---|---|---|
| "Diseñá / rediseñá esta pantalla, dashboard, tabla, form o landing" | `visual-cognitive-load` | Dueña de capas, contrato de pantalla, pruebas de contrato y sonda |
| "Revisá / auditá mi UI / esto se ve saturado o genérico de IA" | `visual-cognitive-load` | No `web-design-guidelines` (estática, sin render) ni `emil-design-eng` |
| "Mejorá el copy de estos botones, empty states o la landing" | `visual-cognitive-load` (Modo 5) | `unslop` queda para texto largo fuera de pantalla (PRs, docs, posts) |
| "Armá un mockup/ilustración animada del producto con cursor para el hero" | `stageshow` | Es UI falsa ilustrativa, no una pantalla real de la app |
| "La app se siente lenta / tiene demasiadas animaciones" | `remove-animations` | Gate de sustracción pura; no `choreograph` |
| "Animá este botón / popover / modal / transición" | `animate` | Una sola animación con gate de frecuencia y curvas |
| "Coordiná la entrada de estos 4 elementos / stagger / crossfade" | `choreograph` | Relación entre varias piezas que se mueven juntas |
| "Armá un bottom sheet / swipe-to-dismiss / drag-to-reorder" | `gestures` | Tracking 1:1 del dedo y física al soltar |
| "Agregá `<ViewTransition>` / shared element morph en Next.js / React 19" | `vercel-react-view-transitions` | API nativa de React, evitando rutas internas de uso frecuente |
| "Pulí el origin del popover, tooltips instantáneos o un efecto con `clip-path`" | `emil-design-eng` | Fallback de micro-interacciones que no cubren las skills más acotadas |
| "En Chrome anda bien pero en el celular falla (hover pegado, 100vh, notch, zoom en inputs)" | `mobile-native` | Capa de plataforma mobile CSS/meta, no diseño de layout (`visual-cognitive-load`) |
| "Probá qué se rompe con nombres largos, mails largos, 0 items o 1.000 filas" | `break-ui` | Fixture worst-case + toggle de desarrollo |
| "Chequeá accesibilidad, ARIA, teclado, focus rings, HTML semántico o hydration en este código" | `web-design-guidelines` | Pasada estática de código, subordinada al estilo de copy de `visual-cognitive-load` |
| "Refactorizá este componente que tiene 12 props booleanas" | `vercel-composition-patterns` | Arquitectura de componentes React, no diseño visual |

---

## 4. Problemas que cruzan varias skills

1. **Contradicción directa de estilo de texto (`web-design-guidelines` vs. `visual-cognitive-load` + `unslop`):**
   - `web-design-guidelines/references/command.md` exige **Title Case** (L145) y **comillas curvas** `“` `”` (L65).
   - `unslop` (reglas 17 y 19) y `visual-cognitive-load/references/ui-copy-unslop.md` (L54) exigen **sentence case** y **comillas rectas**.
   - Se documentó la precedencia en `SKILL-SET.md` y `visual-cognitive-load/SKILL.md`, y conviene reforzarla en el override de `description` de `web-design-guidelines` en `sources.json`.

2. **Contradicción técnica en `overscroll-behavior: none` (`mobile-native` vs. `web-design-guidelines`):**
   - `mobile-native` (§6) recomienda `html, body { overscroll-behavior: none; }` para apps y soltarlo solo en documentos scrolleables.
   - `web-design-guidelines` (L107) pide meter `overscroll-behavior: none` solo dentro de `@media (pointer: fine)` para conservar el pull-to-refresh en touch.
   - Se zanjó el criterio en `SKILL-SET.md`: en shells de app manda `mobile-native`; en páginas/documentos de lectura se conserva el pull-to-refresh nativo.

3. **Tensión entre agregar y sacar transiciones (`vercel-react-view-transitions` vs. `remove-animations`):**
   - `vercel-react-view-transitions` instruye *"Implement all applicable patterns... Only skip if the app has no use case"*, incluyendo transiciones de ruta.
   - `remove-animations` ordena borrar toda animación en navegación de alta frecuencia (100+ veces/día) y cambios de ruta internos en apps.
   - Quedó aclarado en `SKILL-SET.md` y en la descripción sugerida para `vercel-react-view-transitions`.

4. **Skills fantasma heredadas de los repos de Emil Kowalski:**
   - Al traer solo 7 de las skills de `emilkowalski/skills`, quedaron menciones a 6 skills no instaladas (`find-animation-opportunities`, `improve-animations`, `review-animations`, `animate-expo`, `pick-ui-library`, `animation-performance`).
   - En los `description` (lo que el agente lee en todos los turnos) se limpia fácil vía overrides en `sources.json`. Las menciones dentro de los cuerpos no se pueden editar sin bifurcar, pero tienen impacto bajo porque solo aparecen si la skill ya se disparó.

5. **Sincronización pendiente tras editar `visual-cognitive-load`:**
   - Los cambios a `visual-cognitive-load` están en `/home/franescob/Projects/visual-cognitive-load/` (rama `v6-pruebas-de-contrato`, sin commitear). Cuando Franco revise y haga commit/push ahí, hay que correr `python3 scripts/sync.py visual-cognitive-load` en `SKILLS` (y `sync.py` tras aplicar los overrides de `description` en `sources.json`) para actualizar `skills/` y `sources.lock.json`.

6. **Pendiente de verificación de disparos (Checklist #3):**
   - Ninguna de las skills de diseño tiene todavía una batería corrida de ~20 frases (8-10 positivos + 8-10 casi-aciertos entre `visual-cognitive-load`, `web-design-guidelines`, `emil-design-eng`, `stageshow`, `choreograph`, `mobile-native`, `break-ui`). Conviene correrla una vez aplicados los overrides en `sources.json`.
