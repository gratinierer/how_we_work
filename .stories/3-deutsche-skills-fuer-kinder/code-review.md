# 3-deutsche-skills-fuer-kinder: code review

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
| 2026-12-06T19:30 | code-review | 04, 05, 06, 07, 08, 09, 10, 11, 12, 14 @ e0336d8..1a2cd40 | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, merges partly claude-haiku-5-5) | 6 new: 0 standards, 0 spec, 1 security (5 advisory) | auto round 1, caller mode from implement-story, filter `(#3)$`; reviewers on another model of the author's family (no other vendor available) |
| 2026-12-06T19:30 | check | @ 1a2cd40 | scripts/check | — | green (caller baseline from implement-story; every implementer re-ran it green) |
| 2026-12-06T19:35 | walkthrough | C1 | claude-opus-5-5 (auto) | 0 new, 0 resolved, 1 still open | auto walkthrough, not a review pass; no progress, loop stopped |
| 2026-12-06T19:35 | check | @ 5a87056 | scripts/check | — | loop end check: skipped: fresh green at 1a2cd40, 1 review since, code changed since (0 files) |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| C1 | wontfix | security | 10, kinder-werkstatt/.claude/skills/HERKUNFT.md:50-51 | The attribution of `MINIMAL-CHANGE.md` names a third-party author and a GitHub URL with an owner name that is not this repo's, which SECURITY_RULES rule 3 ("no usernames … GitHub owner names"; only this repo's own URL is allowed) forbids in published docs. | 2026-12-06: found. 2026-12-06 auto: needs the user (5a87056): security finding; the fix (drop the upstream URL and author name vs. keep the attribution the upstream licence may require, as the English MINIMAL-CHANGE.md does) is the user's call. 2026-12-07: wontfix on the user's say-so (option 1); user's reason: "Herkunftsangabe für übernommene Arbeit, wie im englischen Original". |
| C2 | advisory | spec | 12, kinder-werkstatt/.claude/skills/wie-gehts-weiter/SKILL.md:197-215 | After a yes the skill writes (creates tasks, moves files) though AC 12 says "liest nur und schreibt nichts"; carried over from whats-next. failed test: no concrete failure named, the offer-then-run reading satisfies the AC. | 2026-12-06: found. |
| C3 | advisory | spec | 12, kinder-werkstatt/.claude/skills/wie-gehts-weiter/SKILL.md:190-196 | The reply for a finished or blocked Vorhaben has no question though AC 12 asks for exactly one. failed test: no failure named, the spec's Sprachregeln say a message without a decision has no question. | 2026-12-06: found. |
| C4 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:12-13 | Possible stale comment: "auch wenn sein Ordner noch fehlt" no longer applies now that all 17 skills exist. failed test: no cited rule, no failure named. | 2026-12-06: found. |
| C5 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:30-91 | Possible Long Function: the 60-line `PRUEFE_DATEI` awk program mixes four checks. failed test: no cited rule, covered by tests/pruefen. | 2026-12-06: found. |
| C6 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:10-26 | Possible duplicated knowledge: the hard-coded `SKILLS` and `ENGLISCH` lists are not linked to the skill folders. failed test: no cited rule, the `name:` check and fixtures surface drift. | 2026-12-06: found. |
