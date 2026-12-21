---
name: review-loop
description: Runs an iterative code review loop with a fresh instance of the newest Claude Opus via T3 delegate_task until no blocking findings remain. Use when Franco says "review loop" or "sol loop", or when full-send or full-stop reach the review step. For multi-model reviews of large or high-risk changes, use council instead.
---

# review-loop

Review a code change with the reviewer model in bounded rounds until the reviewer approves the current behavior diff with no open `blocker` or `should` findings (or you hit a dispute or budget cap for Franco to decide). Keep fixes minimal, avoid scope creep, and push back with evidence on non-bugs.

## Budget

- Default: 2 rounds total. Round 1 is full; later rounds check only open findings and code changed since the prior round.
- Extend to 3 only for security, permissions, auth, money, data loss, or state/concurrency while a `blocker` or `should` stays open with evidence, or when the user asks.
- Stop early if a round returns only `nit`s. Declined nits and comment, doc, or format-only fixes need no new round.
- One reviewer only; the reviewer must not start subagents or extra reviewers (keeps rounds fast and single-threaded).
- Keep a ledger per finding: `id`, `severity`, `outcome`, and usage if returned (report "not exposed" rather than guessing).

## 1. Scope

Run `git status --short`. Leave unrelated changes untouched (do not stash, discard, or include them). Limit review to the change paths if they separate cleanly; if they are tangled, stop and ask.

Find the base after `git fetch origin`:

- **PR:** pick Origin or GitHub per the global **PRs** section, then run `origin pr view <n> --json baseRefName,headRefOid` or `gh pr view <n> --json baseRefName,headRefOid`. Check out the branch only if the working tree is clean. Confirm `HEAD` is the PR head, or ahead only by this change. Base: `git merge-base HEAD origin/<baseRefName>`.
- **Local:** `git merge-base HEAD origin/<default-branch>`. With no remote, use a user-named base, or `HEAD` for uncommitted changes only.

The change under review is `<base>` to the working tree in the scoped paths, including untracked files. Reuse the same diff command in every round. State intent and out-of-scope in 1-2 sentences. Run covering checks before Round 1 so the reviewer reads working code; note missing or pre-failing checks in the brief.

## 2. Start the reviewer

The reviewer is a fresh instance of the newest available Claude Opus (global **Modelos** section) at medium effort, with no history of the change, unless Franco names another model.

- **In T3:** call `orchestrator_capabilities` and pick that model (do not hardcode an ID). Record provider, model, and effort only if exposed. Launch each round with a fresh `delegate_task` (`role: "review"`, `mode: "async"`, new `clientRequestId` per round) and save `taskId`. Treat `childThreadId` as storage only — do not use `t3_thread_send`, `create_threads`, or `t3_thread_launch` for review rounds.
- If T3 tools are not listed yet, try one direct capability call before concluding they are absent.
- **Outside T3:** use a native subagent that runs the reviewer model and keep its ID. If no route runs it, stop and report the blocker. The goal is a reviewer that did not write the change: a fresh instance with no history of it.

While a round runs, leave scoped files untouched (edits invalidate the diff the reviewer is reading), wait for the completion notice instead of polling, and do not start a second reviewer. A timeout, error, or empty reply is not approval: cancel with `task_cancel`, verify it stopped, and restart with the ledger.

Round 1 brief (T3 children get no parent history):

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope> Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read surrounding code. Find bugs, broken callers, mismatch with intent.
List what the old code did that the diff drops, and whether intent drops it on purpose.
For each bug, name the caller or path that hits it; no caller, no bug.
Skip style unless it hides a bug. Hold to the smallest change. Flag code,
tests, or guards the intent does not need. Other paths, rare cases, small
perf, extra compat: nits.
blocker = intended case wrong. should = real bug callers will hit, in intent. nit = rest.
Reply:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] <file>:<line> <claim>. Fix: <suggestion> (stable ids)
```

## 3. Answer findings

Verify each finding and its severity against the code yourself: the reviewer gives opinions, you decide. Another path, rare case, or small cost is a `nit`, whatever label it came with.

- **Agree:** make the smallest fix. Prefer deleting or narrowing over adding a new lock, cache, helper, or option. Fix the case that actually applies, and add one focused test that fails without the fix if the intent needs it.
- **Disagree:** explain why with evidence (`file:line`, test, or output). Do not agree just to end the loop.
- **Out of scope or nit:** decline in one line and list as follow-up.

Update the ledger, re-run covering checks, and inspect `git diff --shortstat <base>`. If review fixes grew the diff unnecessarily, trim first.

## 4. Next round

Start another round only if budget remains and a `blocker` or `should` is open, behavior code changed, or the last approval does not cover the current behavior diff. Use a fresh `delegate_task` in T3, or follow up the saved native ID outside T3. Send the Round 1 brief, the ledger (`fixed:` / `disagree:` / `declined:` + evidence), the same base diff command, and the change since last round. Tell the reviewer to check open IDs and changed code only, marking each old ID `resolved` or `still open: <reason>`.

## 5. Stop and ship

- **Agreed:** `VERDICT: APPROVE` on the current behavior diff, no `blocker` or `should` open, and no open concern of your own.
- **Stuck:** an item stays disputed after two replies, or budget ends (budget end is not approval). Show both sides in 2-3 lines each so the user decides.

Push only after agreement and only if the user asked to push, ship, or update the PR, or if `full-send` or `full-stop` is running (never push mid-loop while findings remain open). If you push to a PR, add above the authorship line of its description (see `file-pr`):

`Reviewed with review-loop: <N> rounds with <model>. Verdict: <approved|disputed|budget ended>.`

Append `on <effort>` only if verified. Write `approved` only when the reviewer's latest verdict was `APPROVE` on the current diff.

**Report:** rounds, model, what the review changed, diff size before/after, fixed and declined findings with reasons, usage if exposed (else state not exposed), and whether you pushed.
