# Opening the Visual Language (MAYA & Anti-Generic Craft)

Load this reference when **Visual language** is open: designing a greenfield screen/product, or running an owner-approved restyle. When Visual language is closed on an existing product, the product's own tokens, components, and signatures govern everything on this page.

**Contents:** [1. Clarity vs. Character](#1-clarity-and-character-are-separate-axes) · [2. Abduction-2 Framing](#2-abduction-2-domain-framing-before-choosing-any-layout) · [3. AI Defaults](#3-ai-defaults-worth-naming-explicitly) · [4. Hierarchy & Container Grammar](#4-hierarchy-container-grammar--separation-craft) · [5. Pre-Delivery Checks](#5-four-pre-delivery-checks-when-visual-language-is-open)

---

## 1. Clarity and Character Are Separate Axes

Models tend to collapse clarity and character into one axis, ending up either clear-but-generic or theatrical-but-confusing:

- **Extraneous effort -> drive toward zero:** one unmistakable starting point, crisp boundaries, familiar controls.
- **Brand character -> push to the MAYA edge:** Hekkert et al. (2003), *"Most Advanced, Yet Acceptable"* — people prefer interfaces that combine high typicality (instant mental-model recognition) with deliberate novelty.

In practice: keep **atomic interactions** familiar (buttons act like buttons, inputs clearly accept text, pickers and shortcuts behave conventionally) and put originality into **spatial architecture, atmosphere, light, materials, typography voice, and 1–2 functional signatures** that aid comprehension.

---

## 2. Abduction-2 Domain Framing (Before Choosing Any Layout)

Jumping from *"it's a dashboard"* to *"sidebar + 4 metric cards"* accepts a closed default frame. Spend four lines reframing around the product's actual world first:

```text
Domain:      3–5 tangible objects, materials, tools, or rhythms from this world
Color world: natural surfaces, light source, and 1 deliberate commitment accent
Signature:   1 visual or spatial element unique to this product that helps the user orient
Rejecting:   3 category defaults, each paired with its domain-native replacement
```

**Litmus test:** remove the product name from those four lines. If a reader could no longer tell what product it belongs to, deepen the framing.

**Tone & safety guardrails:**
- Translate domain metaphors into materials, proportion, light, and structure — not literal costume vocabulary or distracting wallpaper.
- **Safe-surface ornamentation:** place warmth, personality, and playful micro-rewards strictly in zero-risk moments (post-action confirmations, state-communicating micro-interactions, self-terminating milestone rewards) — never adjacent to primary or destructive buttons.
- **Zero-latency materiality:** subtle depth, glass, or texture only help when they stay instantaneous; drop any visual effect that introduces frame drops or lag.

---

## 3. AI Defaults Worth Naming Explicitly

Naming concrete generic patterns works far better than saying "avoid a generic AI look" (which mostly swaps one default for another). None of these is forbidden when deliberately motivated, and none applies to an existing product's intentional signature — they are simply what appears when nothing was decided:

- Sidebar + identical card grid regardless of what the screen is actually for.
- Single-hue monochrome palettes (all slate, all beige, all purple) or dark ground paired with a neon accent.
- Wrapping every small item in its own bordered card, or nesting cards 3+ levels deep.
- Single-side colored accent stripes down the left edge of cards, rows, or callouts.
- Generic purple-to-blue gradients, glowing orbs, and glassy blur behind running text.
- Decorative dot grids, ruled lines, or noisy textures placed directly behind live lists, controls, or readable text.
- Centered hero with a pill badge above the headline, or one highlighted/gradient word inside the headline.
- Repeated rows of three identical "icon inside a tinted square" feature cards.
- Pills or badges wrapped around ordinary metadata, or a greeting (*"Good morning, Alex!"*) occupying a tool's largest heading slot.
- Fade-and-rise animations on every section, pulsing status dots, marquees, or scale-on-hover on static cards.
- Fake browser windows, fake device frames, or terminal dots drawn around content that is itself the screen.
- Emoji standing in for calibrated UI icons.
- Uppercase micro-kickers stacked above every heading + explanatory subtitles beneath every title.
- On dark surfaces, pure `#FFFFFF` on `#000000` (halation + OLED scroll smearing) or ultra-faint borders (`< Lc 15`) where panels and inputs melt together.

After a first render, inspect which generic defaults crept in instead and eliminate them.

---

## 4. Hierarchy, Container Grammar & Separation Craft

### Grayscale-First Hierarchy & One Accent Discipline
- Establish layout, scale, weight, and surface planes in grayscale first; add accent last (~60% dominant canvas, ~30% secondary structural surfaces, ~10% intentional accent). If nothing wins a squint in grayscale, color will not rescue it.
- **One accent per micro-fragment:** extend the discipline down into individual widgets and cards — spend accent once on the active row, marked item, or focal bar while keeping supporting chips, metadata, and dots in calm neutral ink.
- **Emphasize by de-emphasizing:** quiet secondary metadata and chrome so the primary focal point wins effortlessly. Separate ranks across three levers at once (size, weight, luminance) rather than size alone.
- **Vary spatial rhythm:** tight inside a group (`4–8px`), clear between sibling blocks (`16–24px`), generous between major regions (`32–64px`). Calibrate density to task: high-throughput triage tools benefit from calm compact scan density over inflated airy padding that multiplies scrolling.
- Use `text-wrap: balance` on headlines, `text-wrap: pretty` on prose, and `font-variant-numeric: tabular-nums` on every counter, price, date, numbered list, or KPI.
- Keep short atomic values (names, IDs, dates, phone numbers, amounts) on a single line (`whitespace-nowrap`), and omit redundant labels on values that identify themselves (`€64,200`, `22 Nov 2026`).

### Container Grammar & Semantic Shape Integrity
- Container geometry signals function in ~100ms: segmented pill bar = mutually exclusive view switcher; isolated solid button = action; small muted pill = read-only tag; switch = independent boolean.
- **Preserve canonical control shapes:** never distort standard shapes for aesthetic theme matching (e.g., making multi-select checkboxes round collides with radio-button mental models).
- **Affordance guardrail against over-minimalism:** completely flat, unindicated interactions work only for universal platform habits (vertical scroll, tap); non-standard gestures or draggable regions need minimal directional cues (peeked edges, grab handles, subtle depth).

### Separation Without Carditis or Invisible Edges
- **Inside a group:** proximity and alignment first.
- **Between major regions:** commit consistently to one separation strategy — tonal canvas step, hairline rule, or clean space (avoid stacking a thin border and a wide drop shadow on the same static surface).
- **Shadows belong strictly to floating layers:** reserve drop shadows for elements that genuinely float above the page (menus, popovers, dialogs, dragged items).
- **Dark mode:** shadows disappear on dark planes, so convey elevation with **stepped lightness planes** (e.g., deep charcoal canvas -> raised panel -> interactive control; avoid pure `#000000` on scrolling views due to OLED pixel wake smearing) paired with visible edges (`>= Lc 15`), soft off-white ink, and body text `>= 14–15px`.
- **Concentric radii:** for nested rounded surfaces, keep `outerRadius ≈ innerRadius + padding`.

### Purpose-Shaped Silhouettes (Kill Cloning)
Each distinct object or section should be recognizable by silhouette before reading a word, and product previews must depict the **real domain artifact** users act on (a real diff, invoice, schedule, or ledger — never generic placeholder KPI/chat widgets):
- *Dashboards & SaaS:* an urgent decision reads as an actionable block; a queue reads as checkable rows; a calendar reads as a spatial time grid; a metric reads as a tabular figure + target/trajectory. Secondary utilities live on demand in drawers or popovers.
- *Landings & websites:* hero = clear proposition + 1 dominant action + tangible visual; process = visual sequence or live interactive preview; comparison = asymmetric side-by-side; pricing = clear recommended tier without cloning identical floating boxes.

### Multi-Viewport Scale & Crop Discipline
- Calibrate pixel sizes in a real browser, never from image-generation mockups (which inflate headlines and buttons to poster scale).
- **Phone (`390px`):** thumb-reachable primary actions, `>= 16px` inputs (prevents iOS zoom), zero horizontal overflow, priority-ordered reflow.
- **Laptop (`1440px`):** comfortable density (`14–15px` body, `40–44px` controls, `1120–1280px` frame).
- **Wide / 2K (`2560px`):** let atmospheric surfaces span full-bleed while constraining working frames (`1320–1560px`) and prose (`45–75ch`).
- **Fade-crop & fold hygiene:** when cropping a preview with a fade, fade only trailing context — never the focal row or CTA; verify laptop/tablet/mobile folds don't slice a key preview by a narrow sliver; add a clear terminal anchor at the bottom of ultra-minimal pages so users know rendering finished.

---

## 5. Four Pre-Delivery Checks (When Visual Language Is Open)

1. **Swap:** replace the typeface with system default and the layout with a sidebar + card grid. If nothing of the product's soul breaks, sharpen the framing and signature.
2. **Squint:** blurred (`~4px`), the starting point, region boundaries, and primary action remain unmistakable, and no decoration shouts louder than the task.
3. **Signature:** point to the concrete places where the signature lives and actively helps the reader orient (not decorative wallpaper).
4. **Motive:** every bold choice has a stateable reason. Cut unmotivated defaults; protect deliberate craft.
