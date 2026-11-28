---
name: research
description: Investigate a question against primary sources (official docs, APIs, source code, specs, laws and regulations) and write the findings, cited, to a Markdown file. Use when the user asks to research external docs, an API, a product, a vendor or a regulation. Not for reading, reviewing or auditing the user's own code, data or sessions.
---

# Research

Adapted from Matt Pocock's `research` skill (MIT), after auditing 25 real uses.

If you are already the agent created to do this research, do it yourself: do not start another one. Otherwise run it in a background agent with a fresh context window, so you keep working while it reads.

1. **Primary sources.** Official docs, source code, specs, first-party APIs, the text of a law or regulation. Follow every claim back to the source that owns it, not a write-up of it.
2. **Press, blogs and forums are leads, not facts.** Use them to find where to look, mark them as such if you cite them, and confirm against the primary source before stating anything as fact.
3. **Every number, date, price or deadline gets checked against its primary source.** These are the claims that go stale or get misquoted.
4. **Keep three things apart in the write-up:** what you verified (with its source), what you infer from it, and what you looked for and could not find.
5. **Write one Markdown file**, citing each claim, where the repo already keeps such notes; if there is no convention, put it somewhere sensible and say where. If the request says read-only or no files, answer in the chat instead.

For a broad question with several independent angles, a multi-agent research skill such as `anthropic-skills:deep-research`, where available, covers more ground. It costs several times more and leans more on press, so apply rule 2 to its output too.
