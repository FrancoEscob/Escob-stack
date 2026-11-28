## Herdr bridge wake (parent Grok Bot)

When `HERDR_JOB_ID` is set in the environment **or** named in the user/parent prompt, you were started by a parent Grok Bot via herdr-bridge. That bot is blocked on `herdr-wait-job` until you signal done.

**Mandatory — last action before you stop (success or failure):**

```bash
herdr-job-done "$HERDR_JOB_ID" 0 <<'EOF'
## Summary
(what shipped, commits, blockers, paths)
EOF
```

On failure use a non-zero exit code as the second argument.

- Do **not** end the turn, go idle, or leave "subagents still running" without calling `herdr-job-done`.
- Conversation compaction does **not** cancel this duty — if `HERDR_JOB_ID` is still set (or in the task summary), call `herdr-job-done` when the delegated work is finished.
- Prefer the skill `grok-build-job-done` when available; the command above is the source of truth.
- Headless `herdr-run-grok-job` calls this for you; interactive Herdr panes must call it explicitly.
