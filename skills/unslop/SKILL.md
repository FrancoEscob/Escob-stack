---
name: unslop
description: "Remove AI writing patterns from prose meant to be read by others (PR descriptions, commit messages, translations, docs, posts, emails, client or team messages) or when asked to clean or de-AI text. Skip for routine chat replies, internal scratch notes, and code; for UI microcopy during screen design, use visual-cognitive-load. Load it as soon as the request arrives, even before the text is pasted."
---

# Unslop

Edit prose to remove AI patterns while keeping the author's meaning, facts, language (Spanish or English), and intended tone.

## Workflow and done criteria

1. Scan the text for the patterns below, looking for clusters rather than policing isolated words out of context.
2. Rewrite only what needs fixing. Preserve real human voice and do not invent numbers, quotes, or specifics to sound concrete.
3. Read the result aloud as a final audit ("What still sounds AI-generated? What sounds over-corrected or choppy?") and fix what stands out.

Done when the text reads like a person wrote it in its original language and register, keeps every fact intact, has no clusters of the patterns below, and every sentence conveys a concrete fact, action, or point.

## Preserve voice and avoid over-correction

- Do not turn natural prose into staccato fragments just to shorten sentences.
- Do not replace "not X, but Y" with "rather than" or "instead of" everywhere; state the positive point directly.
- Do not swap hype words for self-congratulatory "quiet" adjectives (*honest, calm, thoughtful, intentional, steady*); replace adjectives with concrete facts.
- Do not swap forced rules of three into forced pairs; use the natural count.

## Patterns to detect and fix

All patterns apply in the text's language (English or Spanish equivalents).

### Content

- **Superficial -ing / gerund tails.** "highlighting...", "ensuring...", "reflecting...", "showcasing...", "fostering..." (Spanish: "garantizando...", "fomentando...", "destacando..."). Delete or replace with concrete facts or sources.
- **Vague attributions.** "Experts believe", "Industry reports suggest", "Some critics argue". Name the source or delete.

### Language

- **AI vocabulary.** English: *additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant*. Spanish equivalents: *crucial, clave (overused), panorama, potenciar, optimizar (vague), aprovechar, robusto, integral, ecosistema (vague), impulsar, destacar*. Replace with plain words.
- **Fancy ways to say "is".** "serves as", "stands as", "boasts", "features". Say "is" or "has".
- **"Not just X, but Y."** (Spanish: "No solo X, sino también Y".) State the point directly instead.
- **Rule of three.** Forcing ideas into groups of three. Use the natural number.
- **Synonym cycling.** Calling the same thing *protagonist, main character, central figure, hero* in one paragraph. Pick one term and repeat it.
- **False ranges.** "from X to Y" where X and Y are not on a meaningful scale. List the items directly.

### Style

- **Em dash overuse.** Avoid em dashes in prose; use periods, commas, or parentheses for a brief aside. Do not chain dashes or fake them with spaced hyphens.
- **Colon overuse.** Colons work before a list or example, not as mid-sentence crutches. Rewrite "If you use cron: instead of registering handlers, you write rules" as "Describe when the scheduler should run in plain English."
- **Boldface overuse.** Do not bold every proper noun, term, or acronym.
- **Inline-header lists.** The tell is a bold label plus colon that restates the line ("**Performance:** Performance improved..."). Convert to prose. A bold lead-in ending in a period followed by genuinely new detail ("**Schema in TypeScript.** Tables live in one file.") is fine.
- **Title case headings.** Use sentence case.
- **Decorative emojis.** Remove from headings and bullets.
- **Curly quotes.** Replace with straight quotes in Markdown, commits, and web copy.

### Communication artifacts

- **Chatbot phrases.** "I hope this helps!", "Let me know if...", "Of course!", "Certainly!", "Found the smoking gun!". Remove.
- **Sycophantic tone.** "Great question! You're absolutely right!". Respond directly.

### Filler

- **Filler phrases.** "In order to" becomes "To". "Due to the fact that" becomes "Because". Delete "It is important to note that" or "Es importante destacar que".
- **Excessive hedging.** "could potentially possibly be argued that it might" becomes "may".
- **Generic conclusions.** "The future looks bright." State specific plans or facts.

### Jargon

- **Abstract metaphor nouns.** *substrate, wedge, vector, locus, vantage, nexus, primitive (as noun), harness (as metaphor), surface (as in "API surface"), bedrock, scaffolding (as metaphor), modality, paradigm, gold-plating, ratchet (as metaphor), evacuate (for moving code), endgame, north star, flywheel*. Pick the concrete word: "substrate" becomes "base", "wedge in" becomes "add", "vector" becomes "method", "gold-plating" becomes "more than the job needs", "ratchet" becomes the mechanism's real name, "evacuate" becomes "move out", "endgame" becomes "the last phase".

### Plain speech

- **Say what it does, not how it feels.** "the database stays close at hand" or "types that follow your schema" name a feeling. Name the mechanism or number: "a column rename fails the build". If a sentence could appear unchanged in another project's docs, cut or ground it.
- **Split dense sentences.** If a reader has to backtrack to parse a sentence, break it up or drop clauses while keeping natural rhythm.
- **Active voice.** Prefer naming the actor ("the loader parses the file" over "the file is parsed by the loader"). Passive is fine when the actor is unknown or does not matter.
- **Cut adverbs, or use a stronger verb.** "runs quickly" becomes "is fast" or the measured timing. "significantly improves" becomes the measured delta.
- **Prefer the plain word.** "utilize" becomes "use", "leverage" becomes "use", "facilitate" becomes "help", "numerous" becomes "many", "in the event that" becomes "if".
- **Mannered prose.** Avoid aphorisms ("wire it or delete it"), rhetorical fragments for effect, personified code ("the plan holds it"), figurative verbs ("rides along", "stands on"), and stock frames ("a dial worth turning" becomes "a parameter worth varying").
- **Over-compression.** Avoid dropped articles, verbless fragments, and symbol-speak that force the reader to decode ("Parser rejects bad date -> exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing.").
