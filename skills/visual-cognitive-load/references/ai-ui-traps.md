# Empirical LLM UI Traps (`cog/*`)

Stable trap IDs grouped by the **5 Layers** for diagnosis, audits, and self-review. Each entry names a recurring failure mode LLMs introduce, why it raises cognitive load, and its positive replacement. Cite IDs during **Audit** or **Redesign** findings when they apply; never treat them as overrides over an owner's deliberate product signature.

---

## 1. Content Traps

| ID | Symptom | Cognitive Cost | Positive Replacement |
|---|---|---|---|
| `cog/self-explaining-ui` | Paragraphs beneath headings explaining how the screen works, subtitles restating headings, labels on self-identifying values (`Date: 22 Nov 2026`), stacked kickers, or greetings (`"Good morning!"`) taking the primary heading slot. | Redundancy Effect (Sweller); slows Layer-Cake scanning and wastes the top hierarchy tier. | Let plain headings, self-evident controls, and self-identifying values speak; cut filler copy and tool greetings. |
| `cog/unanchored-figure` | Numbers or deltas shown without baseline, period, unit, or target (`+500%`, `142`). | Forces decoding and false anchoring; reader cannot judge whether the figure is good or bad. | Pair figures with baseline, unit, period, or target threshold, and pair relative deltas with absolutes. |
| `cog/jargon-wall` | Internal schema names, unexplained acronyms, raw formulas, or mixed synonyms (`team` vs `workspace`) for the same concept. | Raises decoding load and breaks mental models. | Use 1:1 domain nouns in the user's vocabulary; put formula details behind an on-demand cue. |
| `cog/ai-copy-slop` | Generic fluff, inflated verbs, self-congratulatory virtue words (*calm, thoughtful*), invented proof figures, or stock frames. | Erodes trust and forces readers to hunt through noise for concrete facts. | State real mechanisms, actions, or facts in plain active voice (see `ui-copy-unslop.md`). |
| `cog/ambiguous-icon` | Unfamiliar or lookalike icons (competing Share icons, paperclip vs link) standing alone without text labels. | Adds ~500ms decoding latency and misclicks where no universal metaphor exists. | Pair non-universal icons with concise text labels, or use text alone. |

---

## 2. Structure Traps

| ID | Symptom | Cognitive Cost | Positive Replacement |
|---|---|---|---|
| `cog/flat-hierarchy` | Headings, values, labels, and body sit too close in size, weight, and luminance; nothing wins a squint. | Zero pre-attentive entry point (Treisman / Ware); triggers *Hunting*. | Separate tiers across size, weight, and luminance together; quiet secondary elements. |
| `cog/competing-salience` | Multiple filled bright buttons, loud badges, or noisy backgrounds competing inside one decision zone. | Attention dilution and slow serial search (*"if everything pops, nothing does"*). | Commit to one primary action per decision zone and ~10% accent budget; calm surfaces behind active work. |
| `cog/echo` | The same fact, status, alert, or control stated unintentionally in multiple blocks of the same view. | Forces *Re-checking* to verify whether copies agree; wastes prime viewport space. | State each fact once at its authoritative location (deliberate emphasis/status pairing is distinct from accidental echo). |
| `cog/volume-anxiety` | Greeting users with daunting raw counts (*"51 pending items"*), 20 equal-weight KPIs, or a 30-field form wall. | Working-memory overload (`> 4 ± 1` unfamiliar peer chunks, Cowan) drives abandonment. | Lead with the single next block or critical exceptions; disclose full breadth via scroll or on-demand views. |
| `cog/false-grouping` | Items grouped by what fits neatly into a symmetric grid rather than by the decision they serve. | Forces readers to jump across unrelated blocks to complete one task. | Group by shared decision and sequence; separate unrelated decisions with clear whitespace or region steps. |
| `cog/context-switch` | Users must jump across separate tabs, modals, or records to gather facts needed for a single decision. | Multiplies cross-screen *Holding* load and error rate. | Co-locate all inputs required for one decision within the same working view or side-by-side inspector. |
| `cog/widget-squatting` | Secondary on-demand utilities (help chat, long logs, settings, secondary queues) occupying permanent main-canvas columns. | Fractures single *locus of attention* (Raskin) and bloats visual complexity. | Move secondary utilities to contextual drawers, popovers, or floating triggers with clear *scent*. |
| `cog/mystery-trigger` | Vague `...` menus, unlabeled icons, or generic *"More"* links hiding important actions or content. | Weak *information scent* (Pirolli & Card) causes hesitation and pogo-sticking. | Label triggers with specific verbs, counts, or previews of what opens. |
| `cog/label-value-gap` | Labels, units, legends, or error messages placed far from the figure, chart line, or input they belong to. | Split-Attention Effect (Sweller); forces repetitive eye travel (*Holding*). | Couple labels, units, inline errors, and direct chart callouts right beside their targets. |
| `cog/wrong-layer-fix` | Polishing spacing/colors when the problem lives in Content or Structure — or restyling a product whose issue is minor polish. | Leaves root load intact or destroys working brand identity for nothing. | Diagnose across all 5 layers and fix at the deepest layer causing the friction. |

---

## 3. Form & Interaction Traps

| ID | Symptom | Cognitive Cost | Positive Replacement |
|---|---|---|---|
| `cog/feature-homogenization` | Distinct domain objects (metrics, task queues, schedules, alerts) drawn with the exact same card template, or generic KPI/chat mockups instead of the real domain artifact. | Forces reading to tell object types apart; weakens mental models (Norman). | Give each entity class a purpose-shaped silhouette matching its job and real domain artifact. |
| `cog/status-action-collision` | Single-icon two-state toggle where the user cannot tell if the icon shows *current state* or *what clicking will do*. | Micro-hesitation and accidental inverse toggles under pressure. | Separate status readout from action trigger, or pair unambiguous color + shape + verb/state label. |
| `cog/placeholder-trap` | Disappearing placeholders used as labels/format rules, premature errors on keystroke 1, distant error banners, or wiping input on failure. | Recall over recognition + Split-Attention (NN/g). | Visible bound `<label>`, external helper text, intent-matched inline errors beside the field, preserve input. |
| `cog/interaction-dead-ends` | `<div onClick>` lacking keyboard/focus, missing hover/pressed/loading/empty states, hover-only critical data, or switches requiring Save. | Breaks the *Act* and *Learn* stages of the interaction loop. | Native semantic controls, `< 100ms` press feedback, visible `:focus-visible`, complete states, no hover-only essentials. |
| `cog/silent-mode-trap` | Unguarded single-press toggles or hidden gestures that silently alter core behavior without persistent mode feedback, or routine `"Are you sure?"` modals replacing Undo. | Triggers confusion/panic on accidental activation and click-through fatigue on routine edits. | Surface persistent mode indicators; replace routine confirmation modals with instant **Undo** or timed recovery buffers. |
| `cog/color-only` | Status, trend, or error state conveyed solely through color hue without text, icon, shape, or sign. | Fails colorblind users and raises ambiguity in grayscale or glare. | Pair every semantic color with an explicit label, icon, symbol, or pattern. |
| `cog/chart-mismatch` | Pie charts for fine/multi-slice comparisons, non-zero bar baselines, 3D distortion, dual Y-axes, or heavy table grids burying data. | Perceptual distortion (Cleveland & McGill / Knaflic) and chartjunk clutter. | Match encoding to comparison task; zero baselines on bars; direct labels; gray context + 1 focal accent; clean whitespace tables. |

---

## 4. Visual Language Traps

| ID | Symptom | Cognitive / Brand Cost | Positive Replacement |
|---|---|---|---|
| `cog/template-slop` | Unmotivated AI defaults: left-colored alert stripes, purple-blue gradients, metadata pill spam, cloned 3-icon-in-tinted-square rows, fake browser/terminal frames, emoji as icons, or decorative textures behind live UI text. | Signals generic generation and competes visually with readable content. | Replace unmotivated defaults with domain-native surfaces, calm backgrounds behind active UI, shadows only on floating layers, and calibrated SVG icons. |
| `cog/theme-cosplay` | Literal sci-fi/playful jargon, decorative backdrops behind work, or distorted canonical control shapes (e.g., round checkboxes) forced for visual styling. | Breaks MAYA typicality, professional trust, and learned control mental models. | Express identity through materials, light, typography, and safe-surface craft while keeping controls and copy conventional. |

---

## 5. Polish Traps

| ID | Symptom | Cognitive Cost | Positive Replacement |
|---|---|---|---|
| `cog/carditis` | Borders, backgrounds, and shadows nested 3+ levels deep around small items that belong together. | High contour congestion and edge density (Rosenholtz / Palmer & Rock). | Group inside modules by proximity; use one clean separation strategy between outer regions. |
| `cog/invisible-boundaries` | Over-correction against carditis: ultra-faint borders (`< Lc 15`) or zero tonal separation between dark panels and inputs. | Broken Figure-Ground; controls and regions melt into the canvas. | Use stepped surface lightness planes and edges at `>= Lc 15` (or `dL* >= 12`). |
| `cog/low-contrast` | Body text or small labels below APCA legibility minimums (`< Lc 75` body/`< 14px`, `< Lc 60` larger labels). | Visual *Straining* and slower reading speed. | Lift contrast using product tokens or adjust size/weight; escalate to owner if fixing breaks rank or identity. |
| `cog/dark-halation` | Pure `#FFFFFF` text on `#000000` canvas (halation + OLED smearing), or tiny `< 14px` dense light-on-dark body copy. | Retinal blooming, OLED motion blur, and lower acuity in negative polarity (Piepenbrock). | Pair soft off-white ink with deep charcoal surfaces, `>= 14–15px` body copy, and relaxed line-height. |
| `cog/small-target` | Interactive controls below `44x44px` effective hit area on touch or `< 24x24px` on pointer. | Motor friction and mis-taps (Fitts's Law). | Expand native hit areas (or touch-media padding) without bloating visual chrome. |
| `cog/competing-motion` | Multiple autonomous animations looping on one screen, or slow entrance animations delaying keyboard/frequent work controls. | Peripheral distraction (*Hunting*) and cumulative latency tax. | Cap autonomous motion to one loop per viewport (pausable > 5s); open keyboard/frequent menus instantaneously. |
| `cog/optical-misalignment` | Edges or toolbar icons drifting by `>= 2px`, off-center text/icons in controls, mismatched heights across same-row controls, hover borders shifting layout, or raw Unicode arrows inside buttons. | Extra alignment axes and micro-shifts raise visual entropy (Miniukovich). | Align via shared inset tokens, matched row heights, `tabular-nums`, stable hover borders, and calibrated SVG icon sets. |
| `cog/viewport-scale-drift` | Horizontal overflow, clipped text, stretched prose (`> 75ch`), fold-sliced previews, or shrinking text/padding below floors to cram content. | Breaks scanning rhythm across `390px`, `1440px`, and `2560px` screens. | Cap prose at `45–75ch`, cut or split overflowing sections rather than shrinking below minimums, and verify real renders at every target width. |
