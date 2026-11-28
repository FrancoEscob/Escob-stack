# UI & Cognitive Load Skill Set

Read `visual-cognitive-load/SKILL.md` first: it is the primary framework for design, hierarchy, data visualization, copy, and verification (Screen Contract, Contract Tests, DOM probe).

Use the companion skills only where they add craft the primary one does not cover, and never to override it:

- `unslop/`: no AI tells in labels, empty states, alerts, and microcopy (the primary skill's `references/ui-copy-unslop.md` covers interface copy; this one covers any longer writing).
- `remove-animations/`: restraint gate. Strip gratuitous fade-ins, hover scales, and slow decorative motion on high-frequency data surfaces.
- `animate/`: only when motion clarifies spatial continuity (collapsible nav, drawers, transitions): easing, duration, interruptibility.
- `choreograph/` and `gestures/`: only for drawers, sheets, or multi-part transitions.
- `vercel-react-view-transitions/`: when a state change needs motion to stay readable (switching records, opening a detail, page ↔ modal) in React 19 / Next 16.
- `emil-design-eng/`: invisible interaction polish (press and hover feedback, popover transform origin, tooltip grouping, optical alignment, subtle elevation).
- `mobile-native/`: touch targets, sticky-hover guards, safe areas, native feel at 390px.
- `break-ui/`: stress the layout with worst-case data (long names, huge figures, missing or partial states, zero items).
- `vercel-composition-patterns/`: clean React composition without boolean-prop sprawl.
- `web-design-guidelines/`: focus rings, keyboard navigation, semantic HTML, contrast hygiene.
