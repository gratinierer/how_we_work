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
| 2026-12-07T12:30 | code-review | 16, 17, 18, 19, 20 @ 1a2cd40..cdbcaa3 | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5) | 10 new: 4 standards, 6 spec, 0 security (9 advisory) | auto round 1, caller inputs from implement-story, filter `(#3)$`; reviewers on another model of the author's family |
| 2026-12-07T12:30 | check | @ cdbcaa3 | scripts/check | — | green (baseline of this run at d076d29, every implementer re-ran it green) |
| 2026-12-07T12:45 | walkthrough | C7 | claude-opus-5-5 (auto) | 0 new, 1 resolved, 0 still open | auto walkthrough, not a review pass |
| 2026-12-07T12:55 | code-review | 19 @ 9ad228a..a148d62 | claude-sonnet-5-5 (dispatched; fix by claude-opus-5-5, orchestrator) | 1 new: 1 standards, 0 spec, 0 security (1 advisory) | auto round 2, C7 fix confirmed; reviewer differs from orchestrator, same family |
| 2026-12-07T12:55 | check | @ a148d62 | scripts/check | — | loop end check: skipped: fresh green at fdbce71, 1 review since |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| C1 | wontfix | security | 10, kinder-werkstatt/.claude/skills/HERKUNFT.md:50-51 | The attribution of `MINIMAL-CHANGE.md` names a third-party author and a GitHub URL with an owner name that is not this repo's, which SECURITY_RULES rule 3 ("no usernames … GitHub owner names"; only this repo's own URL is allowed) forbids in published docs. | 2026-12-06: found. 2026-12-06 auto: needs the user (5a87056): security finding; the fix (drop the upstream URL and author name vs. keep the attribution the upstream licence may require, as the English MINIMAL-CHANGE.md does) is the user's call. 2026-12-07: wontfix on the user's say-so (option 1); user's reason: "Herkunftsangabe für übernommene Arbeit, wie im englischen Original". |
| C2 | advisory | spec | 12, kinder-werkstatt/.claude/skills/wie-gehts-weiter/SKILL.md:197-215 | After a yes the skill writes (creates tasks, moves files) though AC 12 says "liest nur und schreibt nichts"; carried over from whats-next. failed test: no concrete failure named, the offer-then-run reading satisfies the AC. | 2026-12-06: found. |
| C3 | advisory | spec | 12, kinder-werkstatt/.claude/skills/wie-gehts-weiter/SKILL.md:190-196 | The reply for a finished or blocked Vorhaben has no question though AC 12 asks for exactly one. failed test: no failure named, the spec's Sprachregeln say a message without a decision has no question. | 2026-12-06: found. |
| C4 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:12-13 | Possible stale comment: "auch wenn sein Ordner noch fehlt" no longer applies now that all 17 skills exist. failed test: no cited rule, no failure named. | 2026-12-06: found. |
| C5 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:30-91 | Possible Long Function: the 60-line `PRUEFE_DATEI` awk program mixes four checks. failed test: no cited rule, covered by tests/pruefen. | 2026-12-06: found. |
| C6 | advisory | standards | 04, kinder-werkstatt/scripts/pruefen:10-26 | Possible duplicated knowledge: the hard-coded `SKILLS` and `ENGLISCH` lists are not linked to the skill folders. failed test: no cited rule, the `name:` check and fixtures surface drift. | 2026-12-06: found. |
| C7 | resolved | spec | 19, kinder-werkstatt/.claude/skills/bauen/SKILL.md:502-506 | K10b lists the start steps as a numbered list, but spec "Sprachregeln" allows at most one numbered list per message and only for the choice. | 2026-12-07: found. 2026-12-07 auto: fixed: K10b's start steps are now a bullet list and step 11 says so; pruefen and scripts/check green. |
| C8 | advisory | standards | 16-20, kinder-werkstatt/scripts/pruefen:30-116 | Possible Long Function / Shotgun Surgery: `PRUEFE_DATEI` grew to 87 lines with six hand-reset per-block flags (re-check of C5). failed test: no cited rule, fixtures exercise each flag. | 2026-12-07: found. |
| C9 | advisory | standards | 16-20, kinder-werkstatt/scripts/pruefen:76-102 | Comments name tickets (`(Aufgabe 18)`) and restate one-line intent, near CODING_STANDARDS rule 8. failed test: pointers, not decisions; no failure shown. | 2026-12-07: found. |
| C10 | advisory | standards | 16, 17, 19, kinder-werkstatt/scripts/pruefen:78-98 | Possible Duplicated Knowledge: German message strings written twice (error text and `index()` match). failed test: no cited rule, `erwartet` fixtures catch drift. | 2026-12-07: found. |
| C11 | advisory | standards | 20, kinder-werkstatt/scripts/pruefen:99 | Bare substring match on "Merkzettel" would flag any unrelated future child question using the word. failed test: no current text trips it. | 2026-12-07: found. |
| C12 | advisory | spec | 18, kinder-werkstatt/.claude/skills/werkstatt-einrichten/SKILL.md:205-216 | The date edit in werkstatt-einrichten stays unsaved until /bauen (rule "keine Vorhaben → ungespeichert" is not in the spec). failed test: documented reading, bauen closes the gap. | 2026-12-07: found. |
| C13 | advisory | spec | 18, kinder-werkstatt/.claude/skills/bauen/SKILL.md:107-114 | bauen also saves the child's unsaved edits to CODE_REGELN.md and SICHERHEITS_REGELN.md. failed test: trial note 7 asked for it, commit-regeln allows it. | 2026-12-07: found. |
| C14 | advisory | spec | 16, kinder-werkstatt/.claude/skills/plan-pruefen/rules-axis.md:62-78 | Setting `Zuletzt geprueft:` on the child's word weakens the human-only header gate and adds an unnamed commit; 16's Seams omit rules-axis.md. failed test: the issue asks for it. | 2026-12-07: found. |
| C15 | advisory | spec | 20, kinder-werkstatt/.claude/skills/plan-pruefen/SKILL.md:420-426 | Step 3b writes a superseding note only when the plan says so outright, else raises a `stimmigkeit` finding, and adds a `vollstaendigkeit` finding for missing reasons. failed test: intent preserved, extras small. | 2026-12-07: found. |
| C16 | advisory | spec | 19, kinder-werkstatt/.claude/skills/bauen/SKILL.md:310-311 | K10b is omitted when no task was built; the issue is silent. failed test: sensible and harmless. | 2026-12-07: found. |
| C17 | advisory | standards | 19, kinder-werkstatt/.claude/skills/bauen/SKILL.md:306-311 | The edited K10b rule line is wrapped longer than its neighbours. failed test: cosmetic, no rule on wrapping. | 2026-12-07: found. |
