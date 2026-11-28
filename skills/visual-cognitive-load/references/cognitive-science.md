# Cognitive Science Reference (Distilled Operational Rules)

Consult this reference when justifying design trade-offs, resolving edge cases (dark mode, expert lists, dense dashboards), or grounding audit findings in empirical HCI and cognitive psychology.

**Contents:** [1. Cognitive Load Architecture](#1-cognitive-load-architecture) · [2. Working Memory & Foraging](#2-working-memory-decision-speed--information-foraging) · [3. Perception & Complexity](#3-pre-attentive-perception-fluency--visual-complexity) · [4. Polarity & APCA](#4-polarity-dark-mode--apca-contrast) · [5. Eye-Tracking & MAYA](#5-eye-tracking--maya-aesthetics)

---

## 1. Cognitive Load Architecture

- **Cognitive Load Theory — Sweller (1988); Sweller, Ayres & Kalyuga (2011, 2019):**
  - *Intrinsic load* (real task complexity): manage via sequencing, chunking, and defaults; never oversimplify away needed power.
  - *Extraneous load* (interface friction): drive toward zero. Every border, badge, tooltip, or copy block that fails to clarify state or action steals working memory.
  - *Germane load* (mental-model building): protect with consistent patterns, direct feedback, and worked examples.
  - **Split-Attention Effect:** Place labels, inline validation errors, units, and chart callouts directly adjacent to their targets (never in distant banners or far legends).
  - **Redundancy Effect:** Say it once. Cut subtitles that restate headings and labels that repeat self-evident values (e.g., a currency figure already showing `€`).
  - **Worked-Example Effect:** Replace blank empty states with realistic sample items, templates, or one direct action showing what success looks like.

- **Balancing Cognitive Load in Design Work — Clemen Lavrsen & Daalhuizen (DRS 2024, `doi:10.21606/drs.2024.928`):**
  - **Abduction-1 vs. Abduction-2 (Dorst, 2011, 2015):** Accepting a closed frame (*"dashboard = sidebar + 4 cards"*) keeps design effort low but over-constrains and destroys creative potential. Reframing the problem space (*Abduction-2*) adds deliberate **Potential Load** that yields higher uniqueness and elegance (Sun et al., 2014; Calpin & Menold, 2023).
  - **Yerkes-Dodson Law / Flow (Yerkes & Dodson, 1908; Csikszentmihalyi, 2013):** Both overload *and* sterile under-stimulation cause disengagement. Lower extraneous friction while preserving engaging visual character.
  - **Cognitive Offloading & Net Efficiency:** Methods and probes must reduce net cognitive load by offloading mechanical checks (contrast, alignment, nesting) so creative bandwidth stays free.

- **Cognitive Theory of Multimedia Learning — Mayer:**
  - *Coherence:* Exclude decorative media, animations, or text unrelated to the current goal.
  - *Signaling:* Highlight structure and active step explicitly so orientation costs zero effort.
  - *Spatial Contiguity:* Keep visual cues and their text labels physically coupled.

---

## 2. Working Memory, Decision Speed & Information Foraging

- **Working Memory Limit — Cowan (2001, *BBS*) revising Miller (1956):**
  - Active focus of attention holds **`4 +/- 1` meaningful chunks** (not `7 +/- 2`).
  - **Operational bar:** Cap simultaneous peer groups/cards per decision zone at `<= 4–5`, navigation top-level destinations at `<= 5–7`, and primary actions at `1` (+ `1–2` quiet secondary actions; overflow behind a clear menu).

- **Hick-Hyman Law & Its Real Exceptions — Hick (1952), Hyman (1953), Seow (2005, *HCI*):**
  - Decision time grows logarithmically with unfamiliar, unstructured choices: `RT = b * log2(n + 1)`.
  - **Critical exception (Seow, 2005):** The penalty flattens for **familiar, ordered, or clearly categorized lists** (e.g., country pickers, alphabetical tables, power-user command palettes). Apply Hick-Hyman aggressively to **novel decisions and first-time flows**, not by artificially fragmenting familiar searchable lists into tiny paginated drawers.

- **Information Foraging & Information Scent — Pirolli & Card (1999); NN/g:**
  - Progressive disclosure reduces load **only** when the trigger broadcasts strong *scent* (clear label, count, or preview of what opens). Vague icons, hidden "..." menus for primary actions, or deep nesting turn disclosure into *mystery meat* and trigger costly pogo-sticking.

- **Locus of Attention & Modelessness — Jef Raskin (*The Humane Interface*, 2000):**
  - Humans hold one *locus of attention*. Keep secondary utilities (help chat, quick notes, inspectors) in contextual overlays or drawers instead of forcing full-page switches or squatting permanently inside the primary work canvas. Prefer consistent, repeatable gestures (*monotony*) over hidden mode switches.

- **Laws of UX Anchors — Yablonski / Norman / Tufte:**
  - *Tesler's Law:* Absorb inherent complexity in software (smart defaults, prefill, automation) rather than dumping it on the user.
  - *Fitts's Law:* Make frequent actions large and close to the pointer/thumb zone; keep destructive actions smaller, separated, and confirmed.
  - *Doherty Threshold:* Acknowledge input within `< 100ms` (press state) and respond/show progress within `< 400ms` to preserve flow.
  - *Direct Manipulation (Hutchins, Hollan & Norman, 1985/1986):* Shrink the **Gulf of Execution** (actions map directly to domain verbs) and **Gulf of Evaluation** (system state reads at a glance without decoding raw text).
  - *Data-Ink / Action-to-Chrome Ratio (Tufte):* Maximize pixels conveying real content or action; minimize framing chrome.

---

## 3. Pre-Attentive Perception, Fluency & Visual Complexity

- **50 ms First Impression & Processing Fluency — Lindgaard et al. (2006); Reber, Schwarz & Winkielman (2004):**
  - Aesthetic and clarity impressions form within **50 ms** and persist.
  - **Processing Fluency Theory (Reber et al., 2004):** Stimuli processed with lower perceptual effort (clear figure-ground, symmetry, rhythmic alignment, strong focal contrast) are felt unconsciously as **more beautiful, trustworthy, and valuable**.

- **Pre-Attentive Pop-Out — Treisman & Gelade (1980, *FIT*); Colin Ware (*Information Visualization*); Itti & Koch (2001); Leiva et al. (2020, *MobileHCI*):**
  - Parallel detection (`< 250 ms`) occurs only when a target differs on **1 isolated visual channel** (luminance, single accent hue, scale, spatial isolation, or motion). Combining channels across competing items forces slow serial conjunction search — *"if everything pops out, nothing does."*
  - In real UIs (Leiva et al., 2020), top-down reading habits (top-left entry, text anchors) beat decorative graphics. Align pre-attentive salience with real task priority.

- **Perceptual Grouping Hierarchy — Palmer (1992); Palmer & Rock (1994):**
  - **Common Region** (enclosed containers/backgrounds) and **Uniform Connectedness** (lines, solid planes) override **Proximity** and **Similarity**.
  - **Operational consequence:** Use whitespace/proximity first inside groups; use deliberate surface elevation or clean rules between major regions; never nest redundant bordered cards inside bordered cards.

- **Computational Visual Complexity — Rosenholtz et al. (2007); Harper et al. (2009, *ACM TAP*); Tuch et al. (2009–2012); Reinecke et al. (2013, *CHI*); Miniukovich & De Angeli (2014, 2018, *AVI*); Oulasvirta et al. (*Aalto Interface Metrics*, *UIST*):**
  - Visual complexity directly indexes extraneous cognitive load along 3 measurable dimensions (Miniukovich):
    1. **Information Amount:** Element/word count and color variety.
    2. **Information Organization:** Number of distinct alignment axes (fewer shared edges = lower entropy), symmetry, and whitespace balance.
    3. **Information Discriminability:** Figure-ground separation, contour congestion, and feature congestion (Rosenholtz).

---

## 4. Polarity, Dark Mode & APCA Contrast

- **Positive Polarity Advantage — Piepenbrock, Mayr & Buchner (2013–2014):**
  - Higher display luminance (light mode) constricts the pupil, increasing depth of field and retinal sharpness — **an effect that intensifies as font size shrinks**, across both younger and older adults.
  - **Dark-Mode Compensation Rules:** When building dark interfaces:
    1. Never render dense body text below `14px` (prefer `15–16px` on `>= 1800px` / 2K screens) and increase line-height slightly (`1.55–1.65`).
    2. Avoid pure `#FFFFFF` on `#000000` (causes halation/blooming); pair soft off-white/ivory (`#F2F0EB`–`#EAEAEA`) with deep charcoal/obsidian (`#09090C`–`#121318`).
    3. Convey elevation through **stepped surface lightness** (e.g., base -> `+4–6%` -> `+8–10%` in OKLCH), because drop shadows vanish on dark surfaces.
    4. Keep interactive inputs and module borders perceptually visible (`>= Lc 15–30`) so fields never melt into the canvas.

- **APCA Contrast Scale (WCAG 3.0 Draft — Polarity-Aware `|Lc|`):**
  - `Lc 90`: Fluent long-form body copy (`14–16px` normal).
  - `Lc 75`: Minimum for body text and for any text under `14px`.
  - `Lc 60`: Labels at `14px` and up, secondary readable content, navigation links, subheadings.
  - `Lc 45`: Large headlines (`>= 24px` bold / `>= 36px` normal) and detailed icons.
  - `Lc 30`: Disabled states and text the reader never needs in order to decide. Anything they do need follows the size rules above.
  - `Lc 15`: Minimum threshold for structural non-text boundaries; **`< Lc 15` reads as invisible**.

---

## 5. Eye-Tracking & MAYA Aesthetics

- **Real Scanning Patterns — NN/g Eyetracking (Pernice & Nielsen):**
  - Users rarely read top-to-bottom. Aim for the **Layer-Cake Pattern** (distinct scannable headings + visual anchors separating concise blocks) rather than inducing erratic F-pattern or pinball scanning.
- **MAYA Principle — Hekkert, Snelders & van Wieringen (2003, *British Journal of Psychology*):**
  - *"Most Advanced, Yet Acceptable"*: aesthetic preference peaks when **high typicality** (instant mental-model recognition = low cognitive load) coexists with **maximal novelty** (fresh spatial architecture, materials, signature). Use MAYA to reject both generic templates (100% typical, 0% novel) and unusable novelty (0% typical, 100% novel).
