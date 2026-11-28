# UI Copy, Microcopy & Anti-Slop Writing

Load this reference when writing, rewriting, or auditing interface text: headlines, subheads, navigation, buttons, form labels, helper/error copy, empty states, onboarding, tooltips, or landing-page copy.

Words live in the **Content** layer — the deepest source of cognitive load on a screen. Every extra clause, vague button, or AI-generated flourish forces reading where the interface should simply be understood.

---

## 1. Copy Triage Before Editing

Diagnose what you were given before rewriting a single line:

1. **Blank or AI slop:** draft cleanly from real facts in the brief and product.
2. **Real human voice present:** preserve the author's vocabulary, positioning, and cadence (don't "upgrade" `"stuff"` to `"solutions"` or `"ship"` to `"deploy"`); fix only buried leads, vague lines, and AI-tell clusters.
3. **Point edit:** touch only the requested text and immediate adjacent fit.

**Leave-It-Alone test:** revert any copy change you cannot defend as measurably clearer, shorter, or cleaner.

---

## 2. Cognitive-Load & Microcopy Craft

1. **Say it once (Redundancy Effect) & 1:1 domain nouns.** Cut subtitles that restate the heading, labels that repeat units already in the value, and intro paragraphs explaining how to use obvious controls. Pick **one** noun per concept (`workspace` OR `team`, never both) and keep it identical across every screen and link.
2. **Strong *information scent* on every trigger.** Buttons, links, and tabs name the exact verb + object (*"Export 42 invoices (CSV)"*, *"Pause campaign"*), never *"Submit"*, *"Actions"*, *"Learn more"*, or *"Click here"*. Links must read clearly out of context; cap identical primary CTA wording at `<= 2` per screen (e.g., nav + hero).
3. **Icon decoding rule:** where no universal icon metaphor exists, keep explicit text labels (unfamiliar or lookalike icons add ~500ms of decoding latency).
4. **Layer-Cake scannability & copy cut-order.** Front-load key nouns/verbs in headings and table columns; keep inline errors and instructions at `<= 14 words` so they read cleanly beside their field label. When a screen runs wordy, trim in order: *(1) second sentences under headings -> (2) card bodies down to 1 concise sentence -> (3) excess peer cards -> (4) text lists already shown by an adjacent UI visual*.
5. **Precision microcopy for key states:**
   - **Destructive actions:** use **`Delete`** for permanent destruction and **`Remove`** for detaching from a list/group. Prefer **Undo** over confirmation modals; when confirmation is required, name the exact object, count, and consequence (`"Delete 3 files?"`) and label buttons with matching verbs (`"Delete files"` / `"Keep files"`), never `"OK"` / `"Cancel"`.
   - **5-cause empty states:** write different copy for *first use* (what lands here + next step), *user-cleared* (`"All caught up"`), *zero search results* (how to widen), *active filters hiding items* (`"Clear filters"`), and *load/permission failure* (honest cause + retry/access path).
   - **Errors & helper text:** never show raw internal codes as primary copy; never guess a cause the system doesn't know; helper text should answer an implicit question rather than restate the label.
   - **Confirmations & loading:** keep high-frequency confirmations terse (`"Saved"`); on consequential actions, echo the button's verb/object and state what happens next (*"Your table request is in. We reply before noon tomorrow."*). Loading copy names the real operation honestly.
   - **High-stakes tone lock (the "Plain Zone"):** drop humor, puns, and cleverness completely in pricing, checkout, billing, deletion, privacy, and access-loss states — go strictly plain and factual, placing true risk-reversal right beside the CTA.
   - **Middle truncation for suffixed strings:** when truncating versioned names or filenames in tight spaces, chip from the middle (`report..._v2.pdf`) so identity and suffix stay legible.

---

## 3. Positive Copy Moves (What to Write Instead)

- **Category-first hero for unfamiliar products:** lead the `h1` with **Category + Buyer/Place** (or narrow provable differentiator) plus **one hard fact** on the first screen (price, number, place, or date) — never riddles or mood slogans (*"Shift planning for restaurant teams"*, not *"Every shift, sorted"*).
- **Verifiable behaviors over "value pillars" and adjectives:** replace *"Crafted with care"* or *"Our values: quality, trust"* with observable mechanisms or real figures (*"Flags burn spikes the day they happen"*, *"Every invoice exports straight to QuickBooks"*).
- **Never fabricate specifics (Decline-with-Unlock):** never invent percentages, testimonials, customer counts, response times, or fake cast names (*Priya, Amara Okafor, Marcus, Kestrel, Halcyon, Lumen, Nimbus*) just to sound specific. If a requested claim lacks evidence, write the closest truthful line and tell the owner what proof unlocks the stronger claim.
- **Ration the punch:** keep 90% of interface and landing copy plain, specific, and declarative; spend at most 1–2 punchy lines per page (headline + one key moment). Admit real product limits plainly where relevant (*"iOS only today; Android planned"*).

---

## 4. Cut AI Slop (`unslop` — Gen-1 & Gen-2 Tells)

Look for **clusters of tells**, not isolated single words, so you remove model residue without flattening real human voice.

### Gen-1 Tells (Classic `unslop`)
- **AI vocabulary & inflated verbs:** *additionally, crucial, delve, elevate, empower, enduring, enhance, effortless, fostering, game-changer, garner, harness, holistic, interplay, intricate, landscape (abstract), leverage, meticulous, myriad, next-level, paradigm, pivotal, plethora, powerful, reimagine, robust, seamless, showcase, supercharge, synergy, tapestry, testament, transformative, underscore, unleash, unlock, utilize, vibrant*. Replace with plain words (`use`, `help`, `is`, `has`, or the real mechanism).
- **Abstract metaphor nouns:** *substrate, wedge, vector, locus, nexus, bedrock, scaffolding, modality, flywheel, north star, endgame* -> name the concrete object or step.
- **Stock shapes & filler:** *"Not just X, but Y"*, forced rules of three, false ranges (*"from startups to enterprises"*), audience sweeps (*"Whether you're A or B..."*), synonym cycling, superficial `-ing` tails (*", ensuring..."*), vague attributions (*"experts agree"*), filler (*"In order to"* -> *"To"*; *"It is important to note"* -> delete), excessive hedging, chatbot residue, and generic closers.
- **Screen formatting hygiene:** avoid em-dash chains, mid-sentence crutch colons, boldface overuse, redundant inline-header lists (`**Speed:** Speed improved...`), Title Case headings (prefer sentence case), decorative emojis in headings/bullets, curly quotes, and over-compressed verbless symbol-speak.

### Gen-2 Tells (Subtle Modern Model Habits)
- **Self-congratulatory virtue words:** calling the product *honest, calm, quiet, thoughtful, intentional, steady, genuinely, simply*. Show it with a fact; never self-certify.
- **Mind-verbs on inanimate UI:** *"The dashboard knows / understands / decides"* -> use literal tool verbs (*"filters"*, *"flags"*, *"sorts"*). Same for physical verbs: *"hand the browser a URL"* -> *"the browser fetches the URL"*; *"the token holds"* -> *"the token is stored"*.
- **Paragraph-joint tics** (from [Vercel's writing guidelines](https://github.com/vercel-labs/writing-guidelines)): recap openers (*"Now that we've set this up…"*, *"With this in place…"*) -> pivot straight to the next point; stop-start fragments that split one idea (*"It used to be manual. Now it's automatic. That saves time."*) -> one sentence; spec-sheet voice (*"provides"*, *"is configurable"*, *"is explicitly labeled"*) -> say what the person does or gets; template framing borrowed from nowhere (*"The question most teams face is whether…"*) -> take the angle from this product.
- **Pressure and vague quantity words:** *easy, simple, quick, just, very, really* put pressure on the reader or pad the line -> describe the concrete effort (*"one click"*, *"default settings"*). *Significantly, many, often, near-zero, sub-second* -> give the figure, or cut the claim.
- **Repeated structural tics:** strips of 3–4 invented KPI figures under the hero; repeated `"X. Y."` two-fragment headings or number-pair headings (*"Four projects, four problems"*); negation lists (*"No forms, no setup, no waiting"* — keep at most one verifiable refusal near a CTA); deferred subjects / teaser reveals (*"The result? 3x faster"*, *"The Silent Killer: Slow Builds"*); essay headers (*"Overview"*, *"Key Takeaways"*); bullets used to write a causal argument (keep `because/so` reasoning in short prose); process talk (*"Below, you'll find..."*); apologetic `"Sample data"` labels; or a hand-tuned hero sitting above stock generic errors.
- **Two-tone heading hygiene:** if a heading dims its second half (`.muted`), end the first half cleanly as a complete clause rather than splitting one run-on sentence by color.

### Guard Against Over-Correction
When fixing tells, watch for the replacement habit:
- Cutting em dashes -> comma splices or robotic choppiness -> vary sentence length naturally.
- Cutting `"not X, but Y"` -> smuggling `"rather than / instead of / without the"` everywhere -> state the positive fact directly.
- Cutting hype words -> sliding into calm virtue words (*"quietly thoughtful"*) -> replace adjectives with a concrete fact.
- Cutting rules of three -> forcing everything into pairs -> use the natural count.

---

## 5. Final Copy Audit Pass

Read all visible text on the screen in isolation (stripped of layout):
1. **Rival-swap check:** paste a competitor's name into the headline and section headers — if a line still reads true, rewrite it from real product facts.
2. **Deletion check:** cut every word that neither clarifies state nor helps the user act.
3. **Human-read-aloud check:** fix any remaining AI-tell cluster or over-corrected robotic cadence before shipping.
4. **Second-read check:** read each line once at speaking pace. If you had to re-read it to parse it, name who acts, what they do, and what happens.
