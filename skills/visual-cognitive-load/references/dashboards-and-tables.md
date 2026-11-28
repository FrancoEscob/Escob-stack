# Dashboards, Charts & Data Tables

Load this reference when designing, redesigning, or auditing analytics dashboards, KPI views, charts, or data tables. Grounded in **Cole Nussbaumer Knaflic (*Storytelling with Data*)**, **Cleveland & McGill (perceptual encoding)**, and **Edward Tufte (data-ink ratio)**.

---

## 1. Context First: Exploratory vs. Explanatory (Knaflic)

Before choosing any chart or layout, answer three questions: **who** is looking, **what decision** they need to make, and **what action** follows.

- **Exploratory analysis** is how you search a dataset for patterns. **Explanatory communication** is what you put on screen so a reader grasps the signal immediately.
- **Dashboards exist for monitoring and exception-spotting:** show current status, surface what is off-track, and let the reader drill down on demand. Avoid equal-weight walls of charts where every metric shouts at the same volume.
- **Golden Zone & Z-reading:** without stronger cues, eyes enter top-left and scan in a Z path. Place the primary status, exception, or decision summary top-left; move supporting breakdowns below or behind drill-downs.
- **Match cadence and granularity to the decision horizon:** strategic = monthly/quarterly, tactical = weekly/monthly, operational = daily/real-time. Pair internal/volume proxies (`99.9% uptime`) with user-perceived outcomes (`P95 latency`, completion rate) so a dashboard never paints green while users suffer.

---

## 2. Choose the Right Display (and Know When Not to Chart)

Pick the simplest display that makes the required comparison effortless:

- **Simple text / single hero number:** when one or two figures answer the question (e.g., revenue vs. target, open alerts), show the figure big and plain anchored with its target, baseline, or delta. Never wrap a lone metric in a decorative gauge.
- **Bullet charts over gauges:** when a compact KPI needs actual value + target marker + qualitative ranges (bad / ok / good), use a **bullet chart** instead of a speedometer or arc gauge.
- **Tables (Knaflic):** tables engage the *verbal system* — readers scan row by row to look up exact individual values or compare mixed units (currency, percentages, dates, counts).
  - **Let the data dominate, not the grid:** strip heavy cell borders, thick outer boxes, and harsh alternating zebra stripes. Separate rows with generous whitespace or whisper-subtle horizontal dividers only where legibility needs them.
  - **Alignment & sorting discipline:** left-align text labels; right-align numbers (or align on the decimal point) with `font-variant-numeric: tabular-nums` so magnitudes compare visually down the column. Avoid center-aligning body columns (creates ragged scan edges). Default ranked tables sorted by the primary metric unless an axis has natural order.
  - **Heatmaps inside tables:** when a reader needs exact figures *and* rapid pattern spotting across many cells, layer **single-hue sequential** saturation (`0 -> max`) or **two-hue diverging** saturation (neutral midpoint at `0` or target) onto numeric cells so highs, lows, and outliers jump out pre-attentively.
  - **Expert density exception (Seow):** dense, ordered, searchable tables for repeat users are exempt from the `4 ± 1` unfamiliar-chunk rule. Cut extraneous chrome instead of hiding scannable rows behind tiny pages (virtualize DOM rendering past ~100–200 visible rows for performance).
- **Charts to favor:**
  - *Bars (vertical or horizontal):* categorical comparisons. **Sort categories by value** unless the axis has inherent order (time, funnel stages, age bands). Always start bars at a **zero baseline** because eyes compare bar length proportionally. Prefer horizontal bars when labels are long rather than rotating labels `90°`. Cap stacked bars at `<= 3–4` segments (only the baseline series shares an aligned zero; switch to small multiples for middle-segment comparisons).
  - *Lines:* continuous change over time. Use a wider-than-tall aspect ratio (`2:1` to `3:1`) so slopes are neither compressed nor exaggerated. Unlike bars, line charts *may* use a non-zero Y-axis when small variations matter (e.g., `2.1%–2.8%` conversion), provided the truncated range is clearly labeled.
  - *Slopegraphs:* crisp before-and-after or two-period shifts across a small set of categories.
  - *Dot plots / scatterplots:* variance against target, distributions, or relationships between two variables. Scale bubble/area marks by **area, never radius**.
  - *Small multiples:* comparing many series cleanly on shared scales instead of spaghetti charts.
- **Charts to avoid:** 3D bars or pies (perspective distorts magnitude), pie/donut charts with more than 3–4 slices or close values (angles and areas compare poorly), and dual Y-axes (obscure scale relationships and invite false correlation).

---

## 3. Perceptual Encoding Hierarchy (Cleveland & McGill)

Assign the primary comparison to the highest-accuracy visual channel available:

1. **Position on a common aligned scale** *(most accurate)* — bar charts, dot plots, scatterplots, aligned small multiples.
2. **Length / direction** — stacked bars (baseline series only), line trends.
3. **Angle / slope** — trend slopes (weak for pie slices).
4. **Area / volume** — treemaps, bubble charts (approximate magnitudes only).
5. **Color lightness / saturation** — sequential or diverging heatmaps (never rainbow ramps).
6. **Color hue** — nominal categories only (`<= 5–6` distinct hues, always paired with direct labels, line style, pattern, or shape).

---

## 4. Declutter with Gestalt (Knaflic + Tufte)

Clutter is anything taking up pixels without adding informative value. Strip it systematically:

- Remove chart bounding boxes, heavy gridlines, redundant tick marks, and unnecessary point markers on smooth lines. Label selectively (start/end, peaks, threshold breaches) rather than stamping numbers on every vertex.
- **Replace detached legends with direct labels:** place series names and key values beside their line or bar so the eye stops ping-ponging across the chart (*Split-Attention Effect*).
- Use whitespace and **proximity** to group related metrics before adding container borders.
- Keep tooltips as secondary detail, never as the only way to read the primary value (the view should still make sense as a static screenshot).
- **Disable chart entry animations on cross-filter updates** so slicing data feels immediate rather than sluggish. Cap visual cardinality (group long tails into `"Other"` or move > ~40–50 categories into a searchable table; downsample dense line series).

---

## 5. Direct Attention Pre-Attentively ("Gray + 1 Accent")

Humans process isolated pre-attentive cues (color, weight, size, position) in under 250 ms before conscious reading:

- **Default everything contextual to calm neutral gray.** Push comparison series, historical baselines, axes, and secondary rows back into low-contrast neutrality (while keeping readable labels legible).
- **Spend ONE deliberate accent color** exclusively on the focal series, target breach, or takeaway that demands action. Do not stack competing pre-attentive cues (color + size + heavy enclosure) across unrelated targets on the same chart.
- **Match label color to mark color** on the highlighted series so grouping happens instantly (*Similarity*).
- **Color-vision safety & alert restraint:** avoid relying on red/green alone (~8% of men have red-green CVD); prefer blue/orange defaults and vary line styles (`solid`, `dashed`, `dotted`) alongside hue. Reserve red strictly for genuine threshold breaches — ideally evaluated against a rolling baseline or seasonality-adjusted target rather than stale static limits that breed alert fatigue.

---

## 6. Four-Criteria Visualization Audit

Run every dashboard view and chart against all four lenses (subordinate to the owner's brief and existing product tokens):

1. **Clarity:** the title states the takeaway or exact decision question (*"Churn rose 34% after onboarding step 3"*, not *"Q3 Churn Chart"*), paired with a quiet scope subtitle showing active filters, date range, and `"Data as of [timestamp]"` so exported captures keep their context. Provide inline formula cues (`"How is this calculated?"`) wherever metric definitions can be disputed.
2. **Efficiency:** maximum data-ink ratio; neutral context with one focal cue; no decorative gradients, textures, or equal-weight tile grids hiding priority.
3. **Integrity:** zero baselines on bars; uniform time/scale intervals; full, non-cherry-picked date windows; absolute and relative figures paired together (`+500%` without `$10k -> $50k` creates false anchoring); missing, estimated, or small-sample data (`n=`, error bands) disclosed visibly rather than plotted as zero.
4. **Emotional calibration & accessibility:** calm baseline tone, restrained alert colors, non-color state redundancy, and readable static layout across desktop and mobile without hover dependency.
