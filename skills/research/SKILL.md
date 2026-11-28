---
name: research
description: Investigate a question against primary sources (official docs, APIs, source code, specs, laws, and regulations) and write cited findings to a Markdown file. Use when the user asks to research external docs, an API, a product, a vendor, or a regulation. Not for reading, reviewing, or auditing the user's own code, data, or sessions, nor for fetching a single social post or video.
---

# Research

Investigate external questions from primary sources and leave a cited, self-contained Markdown note.

## Subagent scope

- If you are already a subagent spawned to do this research, do it yourself; do not spawn another subagent.
- From a main session doing other work, delegate the research to a background subagent with a fresh context window so web reading does not crowd the main context. For a quick single-page check with no parallel work, do it directly.

## Rules

1. **Primary sources own the facts.** Use official docs, source code, specs, first-party APIs, or the actual text of a law or regulation. Follow every claim back to the source that owns it instead of stopping at a write-up.
2. **Press, blogs, and forums are leads, not facts.** Use them to discover where to look. Confirm against the primary source before stating anything as fact; if you must cite a secondary source, mark it explicitly as secondary.
3. **Verify every number, date, price, and deadline on the primary source.** These are the claims that go stale or get misquoted. Note the date you read each source, and mark pages that show no publication date.
4. **Separate three things in the write-up:**
   - What you verified (with its primary source URL).
   - What you infer from those facts.
   - What you looked for and could not find or access (404s, paywalls, missing docs). Record gaps explicitly instead of guessing.
5. **Write one Markdown file**, citing each claim, where the repo already keeps research notes; if there is no convention, pick a sensible path and report it. If the user asked for read-only or no files, answer in the chat instead.

## Related skills

- Single social media post or thread encountered as a source or lead: use `social-fetch`.
- Official talk, demo, or video source: use `watch-video`.
- Broad question with several independent angles: an external multi-agent research skill such as `anthropic-skills:deep-research` (if installed outside this pack) covers more ground at higher cost, but leans more on press, so still apply rule 2 to its output.

## Done when

- The Markdown file is written (or the chat answer is given for read-only requests), and you report the file path with the main conclusion up front.
- Every factual claim has a primary source URL and access date, and every number, date, price, or deadline was checked directly on the primary source.
- Verified facts, inferences, and gaps (including unreachable sources) are clearly separated.

<!-- Adapted from Matt Pocock's research skill (MIT), after auditing 25 real uses. -->
