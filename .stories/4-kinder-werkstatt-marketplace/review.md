# 4: review

Review record for this story. The journal lists every pass over it — reviews
and walkthroughs, distinguished by `Kind`; the
findings table lists what each pass found and what became of it. Rows are
never deleted — a fixed finding flips to `resolved`, it does not disappear.

Statuses: `open` / `resolved` / `wontfix` / `superseded` / `advisory`.
Axes: `factual` / `consistency` / `completeness` / `convention` / `staleness` / `rules`.
Conventions: `docs/agents/issue-tracker.md`, section "Review file".

## Review journal

| Date | Kind | Reviewed | By | Findings | Notes |
|---|---|---|---|---|---|
| 2026-12-23T11:23 | review | c8d48c24c1 | sonnet (dispatched; story authored by claude-opus-5-6) | 4 new | full: first review; same vendor family as the author, so weaker independence |
| 2026-12-23T11:24 | walkthrough | b6b0cb9ae8 | claude-opus-5-6 | 0 new, 4 resolved, 0 still open | auto walkthrough, not a review pass |
| 2026-12-23T11:25 | review | a6aae7e829 | sonnet (dispatched; story authored by claude-opus-5-6) | 1 new, 0 still open from before | delta: R1-R4 closures audited, all hold |
| 2026-12-23T11:25 | walkthrough | 9f327fed62 | claude-opus-5-6 | 0 new, 1 resolved, 0 still open | auto walkthrough, not a review pass |
| 2026-12-23T11:26 | review | 548a0bdbb5 | sonnet (dispatched; story authored by claude-opus-5-6) | 1 new, 0 still open from before | delta: R5 closure audited, holds; R6 predates the hunk, a gap R1's closure left |
| 2026-12-23T11:26 | walkthrough | 88dc9261cf | claude-opus-5-6 | 0 new, 0 resolved, 1 still open | auto walkthrough, not a review pass; stopped: no progress |
| 2026-12-23T11:33 | walkthrough | f3d5f22fc3 | user with claude-opus-5-6 | 0 new, 1 waived, 0 still open | walkthrough, not a review pass |
| 2026-12-23T11:41 | review | 00095acecc | sonnet (dispatched; story authored by claude-opus-5-6) | 0 new, 0 still open | delta: R6 waiver and R1 comment audited, both hold |
| 2026-12-23T12:29 | review | 7a946c4f0a | sonnet (dispatched; story authored by claude-opus-5-6) | 1 new, 0 still open from before | delta: spec changes after C5, C6 and the acceptance, closed issues |
| 2026-12-23T12:29 | walkthrough | 3400f0d6f7 | claude-opus-5-6 | 0 new, 1 resolved, 0 still open | auto walkthrough, not a review pass |
| 2026-12-23T12:29 | review | cb8ed514cf | sonnet (dispatched; story authored by claude-opus-5-6) | 0 new, 0 still open | delta: R7 closure audited, holds |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| R1 | resolved | rules | spec.md, 03, 04 | Rule 3: `HERKUNFT.md` carries a GitHub URL with a third party's owner name (the ponytail credit) and gets published, but the spec's narrow exception covers only the target repo's address and the licensor's name, so 04's search criterion can't be met. | 2026-12-23: auto: fixed: the plan now drops the URL from HERKUNFT.md (03) and keeps the credit by name, author and licence, so rule 3 holds without a wider exception ; 2026-12-23: the user's decision on R6 replaces this fix: the URL stays, and rule 3's exception covers source credits |
| R2 | resolved | completeness | 01, spec.md | 01's criterion allows `claude plugin validate` warnings only for README, licence and icon, but the spec's layout also draws warnings for the missing `version` (forbidden by the spec), `author` and marketplace `description`. | 2026-12-23: auto: fixed: 01 asks for exit code 0 and allows warnings |
| R3 | resolved | consistency | spec.md, 03, 05 | Codex calls skills as `$name`, but the unchanged child texts say `/vorhaben-starten`, and no ticket makes the README say that `/name` means `$name` in Codex. | 2026-12-23: auto: fixed: the README explains `$` for Codex (spec, 03) and 05 checks each program's own form |
| R4 | resolved | completeness | spec.md, 03, 04, 05 | User story 11 (new version through the normal update command) has no criterion: no update command in the README, no check that a second push arrives. | 2026-12-23: auto: fixed: update command per program in the README (spec, 03) and an update check with two commits (04) |
| R5 | resolved | factual | 04 | 04's update check uses a local Git repo, but Codex treats a local path as a local marketplace and only refreshes Git ones (`codex plugin marketplace add --help`, `upgrade --help`), so the check can't run there as written. | 2026-12-23: auto: fixed: 04 publishes in two pushes to the real GitHub repo and updates between them |
| R6 | wontfix | rules | 04, spec.md | Rule 3: the target repo's two existing unpushed commits still contain `HERKUNFT.md` with the ponytail URL and its third-party owner name; R1 removes it only from the new version, so pushing `main` publishes it in the history (spec, "Sicherheit"). | 2026-12-23: needs the user (c171df4): auto: left open; either rewrite the two unpushed commits, which story.md Q3 says stay as they are, or waive the rule for this credit ; 2026-12-23: waived by the user: credits to third-party open-source projects may name their address, and the two commits stay (spec.md "Exceptions") |
| R7 | resolved | convention | 05 | Closing issue 05 removed its `Blocked by: 04` line along with `Label:`; only `Label:` is deleted on closing. | 2026-12-23: auto: fixed: line restored |
