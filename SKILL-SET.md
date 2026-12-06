# UI & Cognitive Load Skill Set

Start with `visual-cognitive-load`: it is the primary framework for screen design, redesign, hierarchy, data visualization, screen copy, and verification (Screen Contract, Contract Tests, DOM probe).

Use the companion skills only where they add specialized craft `visual-cognitive-load` does not cover. **Precedence:** if a companion conflicts with `visual-cognitive-load` or `unslop` (for example, `web-design-guidelines` suggesting Title Case or curly quotes, or a motion skill animating a high-frequency surface), `visual-cognitive-load` and `unslop` win.

## Routing by Job

**Copy**
- `visual-cognitive-load` (Mode 5, `references/ui-copy-unslop.md`): interface copy, labels, empty states, alerts, microcopy, and landing-page copy.
- `unslop`: standalone long-form writing outside screens (PRs, docs, posts, client messages).

**Faux Product Illustrations & Demos**
- `stageshow`: miniature faux product UI (stills, bento tiles, animated cursor walkthroughs) for marketing pages, feature cards, or docs heroes — not real app screens.

**Taste, Design Language & Optical Surface Craft**
- `extract-taste`: measure any visual reference (URL, image, screenshot, video) into exact tokens, 3–6 numeric rules, and a live code reference under `taste/`. Always pair with `visual-cognitive-load` so hierarchy and legibility win.
- `create-design-md`: document an approved product's real design language into an evidence-based `DESIGN.md` for persistent agent context.
- `learn-taste` (manual): turn a session's design corrections into permanent rules in `DESIGN.md` or project skills.
- `better-ui`: exact optical and surface polish values once structure and interaction are sound (concentric border radii, optical nudges, layered shadows, hairline outlines, icon strokes/states).

**Motion & Micro-Interactions** (pick the narrowest fit)
- `remove-animations`: restraint gate. Strip unnecessary motion on keyboard actions, high-frequency surfaces, and functional data (subtract-only).
- `animate`: build one purposeful transition or animation from scratch (easing, duration, interruptibility, reduced motion).
- `choreograph`: coordinate two or more elements moving together (stagger, overlap vs. sequence, shared timing family).
- `gestures`: physical drag, swipe, fling, hold-to-confirm, and bottom-sheet physics (1:1 tracking, velocity release, Vaul).
- `animation-performance`: frame-budget and GPU/compositor diagnosis when an animation drops frames or janks.
- `review-animations` (manual): strict review gate for animation/motion code diffs.
- `vercel-react-view-transitions`: native React 19.3+ / Next.js App Router `<ViewTransition>` and `addTransitionType` for shared elements, Suspense reveals, and hierarchical route transitions (skip on high-frequency internal tabs/routes).
- `emil-design-eng`: fallback for micro-interaction craft not covered above (`clip-path` transitions, blur crossfades, popover `transform-origin`, instant subsequent tooltips, component API polish).

**Mobile, Stress Testing, Polish Loop & Code Hygiene**
- `break-ui`: stress-test a component or screen with realistic worst-case data behind a dev-only `Demo data / Worst case` toggle.
- `fix-layout-shift`: detect and fix CLS on load (fonts, images, data) and post-interaction on slow networks at mobile and desktop widths.
- `mobile-native`: mobile browser/platform fixes (sticky hover, tap highlight, `100dvh`/`100svh`, `16px` inputs, notch safe areas, `overscroll-behavior`). On app shells, use `overscroll-behavior: none` per `mobile-native`; on scrolling documents, keep native pull-to-refresh.
- `web-design-guidelines`: static code-level accessibility, semantic HTML, ARIA, focus rings, `Intl.*` i18n, and hydration pass (not for visual/UX critique or copy style).
- `vercel-composition-patterns`: React component architecture and composition (compound components, removing boolean-prop sprawl, React 19 APIs).
- **Emil's Polish sequence** (for mature apps): `break-ui` → `fix-layout-shift` → `mobile-native` → `review-animations` → `emil-design-eng` (always under `visual-cognitive-load` precedence).
