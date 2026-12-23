# 4: code review

Code reviews of this story's issues. The journal lists every pass: `code-review` runs of `/review-code`,
`check` rows for each `scripts/check` run or skip, and `walkthrough` passes of
`/address-code-review-findings`. The findings table lists what each run found and what became of it. Rows are never
deleted or renumbered: a fixed finding flips to `resolved`.

Statuses: `open` / `resolved` / `wontfix` / `superseded` / `advisory`.
Axes: `standards` / `spec` / `security`.
Conventions: `docs/agents/issue-tracker.md`, section "Code review file".

## Review journal

| Date | Kind | Reviewed | By | Findings | Notes |
|---|---|---|---|---|---|
| 2026-12-23T11:49 | check | @ 58bf3e6 | scripts/check | — | green |
| 2026-12-23T11:49 | code-review | 01, 02, 03 @ 556d248..146eb97 | sonnet (dispatched; code by claude-opus-5-6) | 5 new: 3 standards, 1 spec, 1 security (4 advisory) | same vendor family as the author |
| 2026-12-23T11:49 | walkthrough | 01, 02, 03 @ 132c5e7 | claude-opus-5-6 | 0 new, 0 resolved, 1 still open | auto walkthrough, not a review pass; stopped: no progress |
| 2026-12-23T11:49 | check | @ 132c5e7 | scripts/check | — | loop end check: green (same steps, movie test classes run in parallel) |
| 2026-12-23T12:04 | code-review | 01, 02, 03 @ 146eb97..42cd640 | sonnet (dispatched; fix by claude-opus-5-6) | 0 new | one reviewer over all three axes for a three-line fix; C5 closure holds, C1-C4 still advisory |
| 2026-12-23T12:21 | code-review | 05 @ 42cd640..d63e7c8 | sonnet (dispatched; code by claude-opus-5-6) | 1 new: 0 standards, 1 spec, 0 security | one reviewer over all three axes for a README fix |
| 2026-12-23T12:29 | check | @ 7a946c4 | scripts/check | — | deliver phase-entry check: green, nothing to review (same steps, movie test classes run in parallel) |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| C1 | advisory | standards | 01, kinder-werkstatt/scripts/pruefen | Possible Duplicated Code: the prefix-and-fail block for the plugin check repeats the shape of `melde`; failed test: smell only, no failure named. | 2026-12-23: found. |
| C2 | advisory | standards | 01, 03, kinder-werkstatt/.claude-plugin/ | Possible Duplicated Code: the description stands in both plugin files and the count 17 also in README and `pruefen`; failed test: correct today, no rule asks for a single source. | 2026-12-23: found. |
| C3 | advisory | standards | 01, kinder-werkstatt/scripts/pruefen | Possible Speculative Generality: the fallback `./skills/` for a missing `skills` field is used by no file and no example; failed test: no failure named. | 2026-12-23: found. |
| C4 | advisory | spec | 01, kinder-werkstatt/scripts/pruefen | `pruefen` stays silent on a wrong `source`, an empty `skills` list or a skills folder without skills; failed test: the spec's check list omits these cases and the current files are correct. | 2026-12-23: found. |
| C5 | resolved | security | 03, kinder-werkstatt/README.md, SECURITY_RULES.md | Rule 5 allows the remote owner in a committed file only in "this repo's own URL where rule 3 allows it", but the README carries the target repo's address, which rule 3 now allows: the two rules contradict each other. | 2026-12-23: found. 2026-12-23: needs the user (132c5e7): auto: left open; a change to a security rule is the user's decision. 2026-12-23: fixed on the user's decision: rule 5 now excepts the URLs that rule 3 allows. |
| C6 | resolved | spec | 05, spec.md | The spec still required the Codex acceptance that the user took out of issue 05. | 2026-12-23: found. 2026-12-23: fixed: both spec sections record the user's decision. |
