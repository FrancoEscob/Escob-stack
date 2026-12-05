---
name: visual-cognitive-load
description: >-
  Cognitive-load design for user interfaces and screen copy (SaaS, dashboards,
  tables, charts, KPI grids, landings, websites, forms, onboarding). Use when
  designing a new screen or flow, redesigning, editing, or refactoring existing
  UI components (charts, KPI cards, tables, filter bars, modals, mobile or
  dark-mode layouts), polishing a specific element, auditing a UI for clutter or
  hierarchy, writing or tightening UI copy, or when a screen feels overwhelming,
  flat, or AI-generated. Not for faux marketing UI demos (stageshow), dedicated
  motion or gesture engineering (animate, remove-animations, choreograph,
  gestures), or standalone non-UI writing (unslop).
---

# Visual Cognitive Load

A screen taxes a person twice: once for the real task, and once for how the interface presents it. This skill removes the second tax so someone sees at a glance where to look, what matters, and what to do next, while keeping the product's creative identity intact.

Read these modes as **dynamic protocols, not rigid scripts**. Scale how much you run to what a wrong call would cost. A clear, localized polish request needs a look, the fix, and a verification pass, not a full design ceremony. A structural redesign or greenfield product earns alignment, a contract, and a preview before building.

**Decision boundaries:** handle local, reversible work autonomously (inspecting code and renders, running the probe, tightening craft within agreed layers). Bring decisions that belong to the owner to the owner: what is non-negotiable, what wins first when not everything fits, opening a closed visual language, removing content, or keeping an element below a perceptual floor.

**Calibrate restraint to the surface, not the brand:**
- **Operate** (dashboards, tools, forms, settings): scanability, convention, and task velocity outrank visual expression.
- **Read** (docs, guides, changelogs): reading comfort and scannable hierarchy lead.
- **Persuade** (landings, pricing, campaigns) & **Experience** (showcases): earn attention; let domain craft and signature lead while keeping extraneous friction near zero.

---

## The Five Layers

Every screen breaks into five layers, from deepest cause to surface finish. Use them to locate problems and agree on what a change may touch.

| Layer | Holds | Typical friction here |
|---|---|---|
| **Content** | Which facts, actions, and words exist on screen | Unanchored numbers, jargon, synonym drift, redundant or AI-slop copy |
| **Structure** | Order, grouping, emphasis, what is said once, 3-layer disclosure (first glance / scroll / on demand) | No clear entry point, competing CTAs, accidental duplication, cross-screen decision fragmentation, working-memory overload |
| **Form & Interaction** | Each piece's silhouette and behavior: metric, table, chart, queue, form, control, states, recovery, latency | Different objects drawn with the same card; ambiguous state/action toggles; mystery triggers; nag modals instead of Undo |
| **Visual language** | Brand identity: palette, typefaces, light/atmosphere, texture, container grammar, 1–2 functional signatures | Generic template look, distorted control shapes, or decorative cosplay competing with active work |
| **Polish** | Spacing, contrast, type sizes, hit areas, optical alignment, responsive scale, motion timing | Low APCA contrast, cramped touch targets, overflow, alignment drift, sluggish enter animations on frequent controls |

- **Fix problems at their cause** (the deepest layer where friction originates), then work outward. Polishing a layout problem leaves it broken; restyling a screen whose trouble is small spends its identity for nothing.
- **Emphasis is structure.** What wins the first glance is an ordering decision drawn with the product's existing scale, weight, and contrast tokens, so hierarchy stays fixable even when Visual language is closed.
- **Existing visual language stays closed** unless the owner explicitly opens it.
- **No bolt-ons:** when adding a new feature to an existing screen, re-triage its Structure and 3-layer disclosure (within open layers) rather than bolting another card or badge onto the margin.
- **Effort per click beats click count:** three effortless, confident clicks beat one crowded screen that forces deliberation.

---

## Six Mechanisms That Tire Readers

Recognize these across dashboards, forms, SaaS tools, and landing pages:

- **Hunting:** nothing wins a squint, several elements shout equally, or multiple autonomous animations compete for peripheral gaze.
- **Holding:** working-memory tax from weighing more than `4 ± 1` unfamiliar peer groups at once (ordered lists and expert tables are exempt), labels detached from values, legends far from data, or forcing users to jump across tabs/modals to gather inputs for one decision.
- **Re-checking:** the same fact, status, or alert echoed unintentionally in multiple regions, making the reader verify whether copies agree. (Intentional pairing, like a status word backing up a color, does real work.)
- **Decoding:** jargon, unanchored numbers, inconsistent domain nouns, unfamiliar icons without labels, distinct object types drawn identically, or chart encodings mismatched to the comparison.
- **Guessing:** triggers without clear *information scent*, ambiguous two-state icon toggles, silent mode switches, or controls lacking immediate feedback.
- **Straining:** faint APCA contrast, sub-12px text, tiny hit areas, dark-mode halation or `#000000` OLED smearing, stretched prose, or shrinking text to cram a viewport.

---

## Modes of Work

Choose the mode that matches the request, and scale it to context.

### 1. Design (New Screen or Flow)

Use when creating a screen, flow, or product from scratch.

1. **Inspect existing facts first:** read the repo's design system, neighboring screens, tokens, and data model so you ask only what the repo cannot answer.
2. **Adaptive alignment (grilling scaled to ambiguity):** when goals or trade-offs are open, align with the owner in plain everyday words using numbered questions, each carrying a concrete recommendation worded so `"yes"` accepts it. Skip when the brief is already crisp; ask one tight round for a screen; run multi-round design-tree grilling for a major product or when invited. Focus only on what is unsettled:
   - *First-glance goal:* the primary decision, message, or action upon landing (may be a pair, e.g., anomaly + fix).
   - *3-layer triage:* what earns **First glance** (focal + `<= 4` peer groups), what flows on **Scroll** (supporting depth), what lives **On demand** (drawer, popover, subview with clear *scent*), and what gets cut.
   - *Purpose-shaped form:* distinct silhouettes per feature so objects tell themselves apart before reading.
   - *Stress states:* empty/zero data, multiple alerts, long text, and target widths.
   - *Visual language boundary:* whether to inherit an existing system or open creative direction.
3. **Screen Contract Table (context-sized, living):** before coding complex screens or flows, capture the agreed scope in a dynamic table (as many rows as the screen genuinely needs). Each row gets an ID and says how it will be checked, so approving the contract also approves what gets tested (see [Contract Tests](#contract-tests)):

   | ID | Feature / User Story (Actor -> Goal -> Benefit) | Layer (`Focal` / `First glance` / `Scroll` / `On-demand`) | Visual Form | Entry (glance or trigger *scent*) | Observable Outcome | Check (`e2e` / `eye` / `pending: why`) |
   |---|---|---|---|---|---|---|

4. **Creative direction (when visual language is open):** load [`references/anti-generic-maya.md`](references/anti-generic-maya.md) and write the 4-line MAYA framing (*Domain / Color world / Signature / Rejecting 3 defaults*) before laying out screens.
5. **Build, look, and verify:** write the contract tests first, then build grayscale-first hierarchy with realistic domain data (depicting the real domain artifact, never generic filler widgets). Keep the screen grounded in a real product (preserve navigation and secondary actions rather than designing an isolated island), and commit to fewer, fully resolved elements over half-finished extras. Apply ~10% accent last, then **render the page, open and inspect the actual PNG screenshots with your own eyes** at target widths and themes alongside `scripts/audit.mjs` (never trust JSX or probe JSON alone), fix every visual or perceptual defect you spot, and iterate until every Screen Contract row and craft check holds.

### 2. Redesign (Existing UI)

Use when rethinking or improving a screen, section, or flow that people already use.

1. **Look at the live render before forming opinions:** capture and visually inspect the real rendered screen at the widths, themes, and input modes people actually meet (emulate touch on phone widths), check full scroll and key states, and run the probe. Code hides visual weight, spacing, and real data density, so do not finalize structural redesigns from JSX/CSS alone: if the local preview is missing env/dependencies or cannot boot, fix it or ask the owner for screenshots before diagnosing or proposing layout changes. If you still cannot see it, make the screenshot your first question and mark any structural proposal provisional until you have looked.
2. **Inventory & diagnose by layer:** for anything bigger than a single component, list what is on screen (piece, question it answers, form, and unintended echoes) and tag each real finding with its deepest layer and evidence.
3. **Align with the owner in plain words:** send one concise message with the captures and the findings that matter most (up to ~5), avoiding internal jargon. Ask openly what feels tiring or off, and **what is non-negotiable** (guessing here breaks identities and spatial muscle memory). Propose the 4-part **brief** with recommendations (or match the owner's/repo's agreement format):
   - **Where:** exact piece, section, screen, or flow, and sizes served.
   - **Free and untouchable:** which layers open, which specific traits or spatial anchors stay untouched, and whether content may merge, move behind a click, or drop.
   - **What comes first:** what wins the first glance and what follows.
   - **How far:** diagnosis only, options to choose from, or finished build.
   When your strongest finding sits in a closed layer or shared chrome outside the request, report it with evidence and let the owner decide. Promise hard layout targets ("fits in one screen") only after measuring them. When Visual language *is* opened, commit to the new direction rather than half-polishing the discarded look.
4. **Screen Contract delta:** for structural or multi-feature redesigns, keep the same Screen Contract Table and mark per row what changes (`keep / merge / move / remove / new`).
5. **Preview only the decision before rebuilding:** whenever structure or form of something people rely on is changing, show 2–3 true-to-scale options before committing to a full build. With product code at hand, rearrange the real product pieces (temporary toggle or live DOM capture) so unasked visual choices never sneak into a hand-drawn mockup and get copied literally. Use volume-accurate plain blocks only when real pieces are unavailable.
6. **Build, inspect visually, and compare before/after:** write the contract tests first, then implement deepest open layer first using the product's own components and real data. Re-capture the same sizes, themes, and states, **open and visually inspect your actual after screenshots alongside the probe output** (do not stop at passing lint or probe JSON — iterate on any clipping, spacing, density, or hierarchy defect you see), and verify side by side that untouchables stayed intact and opened layers visibly improved. If the after reads like the before, state whether work is unfinished or the brief was too narrow. Hand the before/after captures back with your report.
7. **Keep the brief live:** if the owner redirects course at any point — even after seeing the build — update the affected line and return to the earliest step that depends on it.

### 3. Polish (Targeted Adjustment)

Use for a scoped, named refinement (contrast, spacing, alignment, hit targets, state hygiene, chart cleanup on a specific piece).

1. **Inspect and triage in priority order:** look at the rendered piece at the relevant widths/themes, then fix in order: *(1) broken tasks, misleading states, inaccessible paths -> (2) missing loading/empty/error/disabled/permission states -> (3) hierarchy, responsive, and cross-screen pattern drift -> (4) visual/motion polish -> (5) cleanup*.
2. **Classify drift before editing:** decide whether a flaw is a local defect, a missing shared token, a one-off clone of an existing component, or a conceptual mismatch with neighboring screens. Do not replace factual copy or invent claims unasked during a polish pass, because that silently changes product meaning.
3. **Escalate deeper causes:** if inspecting reveals the real friction sits in Content or Structure, report the evidence and ask whether to open that layer instead of papering over it.
4. **Keep behavior intact:** run the existing tests that touch the piece before and after; write a new one only if behavior changed.

### 4. Audit / Review (Diagnosis Only)

Use when asked to critique, review, or diagnose an existing interface without editing yet.

1. Inspect real renders across target widths/themes and run the probe as a bubble level.
2. Examine the screen through **Six Cognitive Lenses**, prioritizing fixes bottom-up (*Perceptual Efficiency -> Cognitive Coherence -> Emotional Engagement -> Behavioral Alignment*):
   - **First-glance fluency & entry point:** purpose and next action unmistakable without explanatory paragraphs?
   - **Pre-attentive saliency & hierarchy:** one focal point wins in grayscale/squint via size, weight, and luminance?
   - **Chunk budget & 3-layer disclosure:** bounded unfamiliar peer groups (`4 ± 1`; ordered lists/expert tables exempt), clean first-glance / scroll / on-demand split, strong *scent*, each fact stated once, no cross-screen decision fragmentation?
   - **Structural separation & purpose-shaped forms:** no carditis and no invisible edges; distinct domain objects recognizable by silhouette; experts not slowed by unskippable scaffolding or nag modals?
   - **Optical alignment, ergonomics & interaction loop:** crisp shared axes, comfortable multi-viewport scale (no fold-slicing or shrink-to-fit), complete *Perceive -> Interpret -> Decide -> Act -> Learn* loop?
   - **MAYA identity vs. friction:** character lives in atmosphere, type, and functional signatures rather than generic templates or distracting cosplay?
3. Deliver findings grounded in evidence: location, viewport, deepest layer, `cog/*` trap ID from [`references/ai-ui-traps.md`](references/ai-ui-traps.md) when helpful, and a concrete positive fix. If nothing serious turns up, say so honestly and recommend leaving the screen as is.

### 5. UI Copy & Text (`unslop` + Cognitive Clarity)

Use when writing, rewriting, or auditing interface copy, microcopy, or landing-page text.

- Load [`references/ui-copy-unslop.md`](references/ui-copy-unslop.md) and treat words as **Content**-layer cognitive load: triage whether you are facing slop, a real voice to preserve, or a point edit; cut redundant chrome copy, self-explaining UI, vague triggers, and Gen-1/Gen-2 AI tells (`unslop` discipline) without fabricating specifics or over-sterilizing voice.

---

## Contract Tests

Every contract row that a test can check becomes a test before you build, so each promise fails loudly if it is not kept, and the test cannot be bent to fit what got built. Required in Design and Redesign; Polish runs the existing ones.

- **Runner:** use the repo's own E2E harness and its conventions (e.g., the test title starts with the row ID). If there is none, check whether [`e2e`](https://github.com/e2e-inc/e2e) is installed and use it. If not, offer the owner `npx e2e init` (what it adds to the repo, and that it sends anonymous usage data unless `E2E_TELEMETRY_DISABLED=1`); if they decline, use Playwright, or whatever browser automation is at hand. In Design and Redesign, do not skip contract tests; if no runner can reach the screen, mark affected rows `pending` with why and bring it to the owner.
- **What to write:** exact checks (locators and assertions, no model) for every `e2e` row. For the screen's main task add one or two natural-language checks (`agent.act`/`agent.assert` in `e2e`): *"from this card, tell me what the lead wants and who decides"*. If an agent cannot do it plainly, the screen does not read. Each `On-demand` row's test opens that state and saves a screenshot: that capture is the one you inspect.
- **Done has three legs:** `e2e` rows green, `eye` rows judged on clean screenshots (hierarchy, focal point, identity), and the probe clean within `--scope`. Passing tests prove it works, not that it reads: an agent can pass every test and still ship slop.
- **What may stay red: ask "can't, or didn't?"** *Can't:* the cause is out of your reach (missing data, an external service, a decision that is the owner's) and the screen says so honestly (`no data`, never a made-up `0`). Leave it `pending` with what would turn it green. *Didn't:* it was within reach. Fix it, or ask the owner to change that row before delivering. Some rows never ship red, whatever the cause; if one fails out of your reach, stop and bring it to the owner: the screen's main task, a false value shown as true, something that worked before, permissions.
- **Report:** the contract table with ✅ / ❌ / pending per row, pending rows first, each linked to its test and its screenshot.

---

## Domain References (Load Only What Applies)

- **Dashboards, KPIs, charts, or data tables:** [`references/dashboards-and-tables.md`](references/dashboards-and-tables.md) — Knaflic (*Storytelling with Data*), Cleveland & McGill, Tufte, table craft, gray + 1 accent, CVD safety, KPI governance.
- **Forms, onboarding, interaction ergonomics, latency & AI-hybrid flows:** [`references/interactions-and-flows.md`](references/interactions-and-flows.md) — NN/g 4 Principles, 5-Stage Loop, Undo-first recovery, stakes-calibrated latency, power-tool micro-ergonomics, AI hybrid UX.
- **Opening visual language (greenfield or restyle):** [`references/anti-generic-maya.md`](references/anti-generic-maya.md) — MAYA, Abduction-2 framing, concrete AI defaults to reject, container grammar, safe-surface craft, 4 craft checks.
- **Writing or cleaning UI / landing copy:** [`references/ui-copy-unslop.md`](references/ui-copy-unslop.md) — cognitive microcopy, positive copy moves, Gen-1/Gen-2 `unslop` checks, anti-over-sterilization.
- **Named LLM UI failure patterns (`cog/*`):** [`references/ai-ui-traps.md`](references/ai-ui-traps.md) — empirical failure catalog grouped by the 5 Layers.
- **Empirical citations & edge cases:** [`references/cognitive-science.md`](references/cognitive-science.md) — Sweller, DRS 2024, Cowan, Seow (expert tables), Piepenbrock (dark polarity), APCA, Palmer & Rock.

---

## Minimums Worth Measuring & The Probe

These perceptual minimums mark where reading and tapping start to fail. Meet them in everything you add or change, and surface gaps in existing screens as findings:

- **Text size:** `>= 12px` readable text (`>= 14–15px` dense body copy, especially in dark mode); `>= 16px` in touch inputs to prevent mobile browser zoom. Never shrink text/padding below legibility to cram a layout — cut or split instead.
- **Contrast (APCA):** `|Lc| >= 75` for running copy and any text under `14px`; `>= 60` for larger UI labels; `>= 45` for large headings (`>= 24px` bold or `>= 36px`); `>= 15` (or CIE `dL* >= 12`) for structural container and input boundaries.
- **Non-color & non-hover redundancy:** pair every status color with a word, icon, symbol, or pattern; never hide essential values, labels, or actions exclusively behind hover.
- **Hit areas & reach:** `>= 44x44px` effective area on touch; `>= 24x24px` on pointer; native semantic controls with bound visible labels, `:focus-visible`, keyboard reach, and browser zoom never disabled. Vertically center text/icons inside controls, match heights across controls in the same row, and prevent hover borders from shifting layout.
- **Layout & calm motion:** zero horizontal overflow, clipping, or overlap across target sizes (including reserved scroll clearance under sticky headers, mobile action bars, or floating docks); running prose capped at `45–75ch`; at most **one** autonomous motion loop per viewport, with a pause control if it runs past `5s` and a clean `prefers-reduced-motion` resting state.

**When a minimum collides with an existing product, the owner decides:**
- **Rank:** if raising contrast lifts secondary text to primary brightness, offer larger/heavier type at lower contrast or a recorded exception rather than flattening hierarchy.
- **Product contrast model:** if the repo validates tokens under WCAG 2 or a fixed type scale, preserve token roles and report the APCA gap once per color pair. While Visual language stays closed, a failing pair that is a system token used across the product is not patched inside your piece by resizing or recoloring its text: that makes your screen drift from its neighbors. Raise the token once and let the owner decide. Once the owner opens it ("don't follow this project's current rules"), the current tokens are input, not law.
- **Existing identity below a floor:** raise it once as a finding; change it only when opened, and record the exception if kept.

### Bubble-Level DOM Probe

Run the zero-dependency Chrome CDP probe on local builds (or inject [`scripts/cognitive-probe.js`](scripts/cognitive-probe.js) into a signed-in browser session and call `window.__cognitiveProbe()`):

```sh
node <skill-dir>/scripts/audit.mjs <url-or-file>   # --help lists widths, --scope, --theme, --screenshots, and session flags
```

Pass `--scope` with the piece you changed, so the app shell around it does not count. Judge the design on the clean screenshots; the `*-marked.png` ones only show where each finding sits.

Read probe output strictly as a **bubble level**: it offloads mechanical checks (APCA grouped by color pair, text sizes, effective touch areas, faint boundaries, nesting, overflow, outline, repeated figures, loud first-screen elements) so creative judgment stays free. Motivated design choices outrank any note.

---

## Handoffs

This skill owns cognitive diagnosis, alignment, Screen Contract, structure, clarity, data/form/interaction ergonomics, and screen copy. Where these companion skills are installed, hand off specialized passes without duplicating them (and if a companion conflicts with this skill's hierarchy or copy rules, this skill wins):

- **Motion & interaction craft:** strip excess motion (`remove-animations`), build single transitions (`animate`), coordinate multi-part motion (`choreograph`), drag/swipe/sheet physics (`gestures`), React 19 / Next.js native transitions (`vercel-react-view-transitions`), and micro-interaction polish (`emil-design-eng`).
- **Faux product illustrations & cursor demos:** marketing product shots and animated walkthroughs (`stageshow`).
- **Stress, touch & code hygiene:** worst-case data stress toggle (`break-ui`), mobile browser/touch feel (`mobile-native`), static HTML/accessibility/focus checklist (`web-design-guidelines`), and React component composition (`vercel-composition-patterns`).
- **Standalone non-UI writing:** long-form copy, docs, or posts outside screen microcopy (`unslop`).

E2E is not handed off: it lives in [Contract Tests](#contract-tests).
