# Forms, Onboarding, Interactions & AI-Hybrid Flows

Load this reference when designing, redesigning, or auditing multi-field forms, onboarding, complex workflows, interactive controls, loading/recovery states, or AI-assisted interfaces. Grounded in **NN/g's 4 Principles**, **Don Norman's Interaction Loop**, and empirical patterns from high-craft product engineering (Linear, Figma, Notion, Apple, Gmail).

---

## 1. Forms & Transactional Flows (NN/g 4 Principles)

Every field costs interpretation, memory retrieval, formatting, and decision effort:

- **Structure (zero scan ambiguity):**
  - Single-column layout by default so visual, Tab, and screen-reader orders match (pair side-by-side only for culturally inseparable micro-fields like `MM / YY` or `City / State / ZIP`).
  - Chunk related fields under plain headings with tight internal gaps and wider section gaps.
  - Sequence conversationally: familiar/easy -> high priority -> dependent (e.g., postal code before auto-filled city) -> complex -> sensitive (ask financial/personal info after trust is earned).
  - Split long flows (> 6–8 fields) into focused steps or conditional branches.
- **Transparency (no uncertainty):**
  - Before a multi-minute flow, state estimated time, required items, and whether progress auto-saves.
  - Cut unnecessary optional fields first; mark only the rarer type (`(optional)` when most are required) rather than stamping `*` on every required label.
  - Show one persistent progress indicator (never duplicate progress bars in two regions).
- **Clarity (zero guesswork):**
  - Plain user-world language; affirmative phrasing on checkboxes/toggles (*"Send weekly digest"*); one ask per question.
  - Put format examples outside the input (`DD/MM/YYYY`) and size field width proportionally to expected input length.
  - Keep atomic controls conventional: radios = single choice, checkboxes = multi-choice, switches = instant effect (no separate Save click).
- **Support (prevent first, recover inline):**
  - Bound visible `<label>` + persistent external helper text; never rely on disappearing placeholders as labels or format rules.
  - Use proactive constraints (pickers, steppers, masks, smart defaults, `inputmode="numeric"`) and **silent input normalization** for harmless slips (e.g., rolling `"June 31"` to `"July 1"`, or auto-correcting typos with a quiet override).
  - **Intent-matched validation timing:** validate open-ended formats (email, URL) **on blur** or submit so errors don't scream mid-typing, then clear live as the user fixes them. Validate bounded thresholds (password length/character rules, handle availability) **per keystroke** so the user sees immediately when they have met the rule.
  - Place constructive inline errors directly beside the failing field (`aria-invalid` + `aria-describedby`) and **preserve everything the user typed**.

---

## 2. Onboarding, Empty States & Progressive Disclosure

- **Constraint-based zero-text onboarding ("Sunflower Cost = 50"):** whenever possible, teach core mechanics by constraining the initial state so the single right first move is self-evident through action (e.g., landing directly in an editable starter workspace or single prompt box with only the valid first move enabled) instead of modal tutorial walls users rage-click past.
- **Just-in-time intent-mismatch prompts:** surface helper copy only when behavior signals a slip (*"You wrote 'attached' without attaching a file"*) or when a user struggles with a clumsy fallback (teaching a faster shortcut right when needed).
- **5-cause empty states:** distinguish *(1) first use* (ghost-row scaffolding or worked example + one primary next step), *(2) user-cleared* (brief calm done state: `"All caught up"`), *(3) zero search results* (why empty + clear widening/reset action), *(4) active filters hiding matches* (say filters are active + one-click `"Clear filters"`), and *(5) load or permission failure* (state the cause honestly + retry/request path). Never tell a user `"No items yet"` when active filters hid their items.
- **Kill volume anxiety:** lead newcomers with the single concrete next block and time cost (*"Company numbers · ~4 min"*), keeping the full map accessible on demand instead of greeting them with *"51 pending items"*.
- **Keep repeat users fast (no expert over-scaffolding):** never trap experienced users in unskippable tours, repetitive low-risk confirmations, missing `Esc` dismiss, or one-by-one actions where batch actions belong.

---

## 3. Interaction Ergonomics, Latency & Non-Punitive Recovery

### The 5-Stage Interaction Loop
Check every meaningful user action against all five stages:
1. **Perceive (*"What am I seeing?"*):** current location, active filters/selections, loading state visible.
2. **Interpret (*"What does this mean?"*):** plain labels, units, domain context, unmistakable control identity.
3. **Decide (*"What can I do next?"*):** one dominant primary action, bounded unfamiliar peer choices, clear consequence before destructive moves.
4. **Act (*"How do I do it?"*):** obvious signifiers, reachable hit targets, keyboard Enter/Escape support.
5. **Learn (*"Did it work?"*):** press response `< 100ms`, state transition within `< 400ms` (or clear progress), reversible undo or actionable recovery.

### Decouple Status from Action
Single-icon two-state toggles (e.g., a lone mic or lock icon) create constant hesitation: *"does this icon show current state or what clicking will do?"* Either separate the status display from the action button, or pair unambiguous color + shape + explicit verb/state label. Never leave unguarded single-press mode switches (`Insert` / `Scroll Lock` anti-pattern) without unmistakable persistent mode feedback.

### Consequentiality-Scaled Recovery (Undo Beats "Are You Sure?")
Match friction strictly to reversibility:
- **Routine reversible actions:** zero confirmation modals. Use optimistic updates, **press-to-arm / release-to-commit / drag-away-to-cancel** on buttons, and **undoable transient state** (even `Cmd+Z` after an accidental multi-selection deselect).
- **High-regret reversible actions (deletes, sends):** prefer **silent recovery buffers** (e.g., 5–30s Undo Send) and **auto-expiring trash/limbo** (30–60 days) over routine `"Are you sure?"` modals that users click through blindly.
- **Irreversible destruction:** use deliberate action-blocking friction (e.g., typing the exact resource name to enable `Delete`), naming the object, count, and consequence clearly.

### Stakes-Calibrated Latency & Motion Restraint
- **Low-stakes frequent edits:** optimistic local-first updates + speculative pre-execution on high-probability intent (pre-upload while writing a caption).
- **High-stakes irreversible commits (payments, transfers):** never flash to done in `< 200ms` (feels like a dropped click); show a brief reassurance state (~1s) or clear arrival confirmation to prevent duplicate submissions.
- **Waits past `400ms`:** prefer **structural skeleton pre-parsing** (mirrors incoming layout so users pre-map hierarchy instead of suffering layout shock), occupied-time stage copy, and **honest rolling-window (~10s) progress** over bare spinners or fake smooth bars.
- **Zero-Enter / Subtle-Exit for frequent controls:** suppress entrance animations on keyboard-invoked commands (`Cmd+K`) and high-repetition menus so daily workflows stay instantaneous; anchor spatial panels to their trigger origin and keep transitions mid-flight interruptible with crisp bistable open/closed snap thresholds.
- **Fallback motion timings (when no dedicated motion skill applies):** `100–160ms` press/hover, `150–250ms` menus/popovers, `200–300ms` dialogs/sheets; exits faster than entrances; animate `transform` and `opacity` only (scale from `>= 0.9`), ease-out for enters/responses, ease-in-out for on-screen moves.

### Power-Tool & Touch Micro-Ergonomics
- **Unified primitives & contextual disclosure over customizable panels:** collapse overlapping concepts (`starred / pinned / flagged` -> composable `label`), keep the resting layout calm for the ~70% daily workflow, reveal specialist options inside the active selection inspector (hiding on deselect), and route long-tail tools to a fuzzy command palette (`Cmd+K`) instead of dockable panel labyrinths.
- **Menu & pointer craft:** compute **safe-triangle hover geometry** for diagonal movement into submenus; **defer re-sorting** inside open pickers until close so hit targets never jump mid-click; pre-focus picker search inputs; anchor collapse toggles *above* expanded lists so dismissing needs zero scroll; apply **tooltip warm-up + `0ms` adjacent scrubbing** across toolbars; map logarithmic human senses (volume, brightness) exponentially onto linear sliders.
- **Input-matched & attention-budgeted interaction:** use scroll/swipe axes on touch instead of shrinking desktop overflow menus; route notifications into **three temporal horizons** — Immediate (~1 min critical interrupts), Near-Term (~1 hr tray), and Async (1+ day persistent in-app inbox) — rather than pushing everything as an urgent banner.

---

## 4. AI-Era Hybrid UX ("Fuzzy Input, Spatial Control")

Direct manipulation wins on habitual, bounded tasks (visible anchors + muscle memory) until controls collapse into deep nested menus. Natural language lowers *input* friction by tolerating typos and rough intent, but pure chat walls fail at *output* for complex or parallel workflows (linear reading + verification anxiety).

- **Anchored hybrid UI:** keep a familiar spatial scaffold (sidebar, canvas, table, live preview) so the user keeps overview and direct-manipulation agency while delegating irregular or multi-step work via natural language.
- **Recognition over blank-box recall:** anchor AI triggers to the selected object using existing product patterns; offer scoped presets, clickable domain examples, or 2–3 visual variants instead of forcing users to guess what an open prompt box can do.
- **Intent-first output & direct recovery:** stream longer reasoning output so progress feels deliberate, summarize complex agent work by *intent* (and meaningful changed counts) rather than raw file/log dumps, and land AI outputs as directly editable native primitives so users fix small errors in one click instead of re-prompting.
