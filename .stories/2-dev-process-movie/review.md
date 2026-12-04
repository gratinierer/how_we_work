# 2-dev-process-movie: review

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
| 2026-12-04T15:30Z | review | 06f99a9f9a | claude-sonnet-5-5 (dispatched; story authored by claude-opus-5-5) | 7 new (3 advisory) | full: first review; auto round 1; reviewer same family as author and orchestrator (weaker independence); security skipped: empty; no Accepted ADR, rules axis ran nothing |
| 2026-12-04T15:45Z | walkthrough | 5898ee979d | claude-opus-5-5 (auto) | 0 new, 2 resolved, 2 still open | auto walkthrough, not a review pass |
| 2026-12-04T16:00Z | review | e312d310cd | claude-sonnet-5-5 (dispatched; story authored by claude-opus-5-5) | 0 new, 0 resolved, 2 still open | delta: spec.md and 04 changed by the R2/R3 fixes; closure audit: R2, R3 hold; auto round 2; reviewer same family as author and orchestrator (weaker independence); security skipped: empty; no Accepted ADR |
| 2026-12-04T16:10Z | walkthrough | 2d9255fb29 | claude-opus-5-5 (auto) | 0 new, 0 resolved, 2 still open | auto walkthrough, not a review pass |
| 2026-12-04T16:30Z | walkthrough | e86ca3e655 | claude-opus-5-5 with the user | 0 new, 2 resolved, 0 still open | walkthrough, not a review pass |
| 2026-12-04T16:45Z | review | 2a957b9ba5 | claude-sonnet-5-5 (dispatched; story authored by claude-opus-5-5) | 2 new (1 advisory), 0 resolved, 1 still open | delta: R1/R4 fixes in spec.md, 04, 05, 15; closure audit: R1, R4 hold; auto round 1; reviewer same family as author and orchestrator (weaker independence); security skipped: empty; no Accepted ADR |
| 2026-12-04T16:50Z | walkthrough | e904e492dc | claude-opus-5-5 (auto) | 0 new, 0 resolved, 1 still open | auto walkthrough, not a review pass |
| 2026-12-04T17:20Z | walkthrough | 8592ea1798 | claude-opus-5-5 with the user | 0 new, 1 resolved, 0 still open | walkthrough, not a review pass |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| R1 | resolved | consistency | 15, spec.md | Ticket 15 copies "real" S9–S11 values while the story is still open, but `implementation.md`/`code-review.md` and S11's close only reach their final state after `implement-story` finishes every ticket (15 included), and spec "Order of work" step 5 plus 03's Answer place the refresh after close. | 2026-12-04 needs the user (afed72f): the user chose 15 as the last ticket knowing the refresh was meant after close; whether 15 uses the logs as they stand when it runs (S10/S11 not final) or the refresh moves to a follow-up story is a scope decision.  2026-12-04 needs the user (25761dd): unchanged — spec step 5 still says "After close" while ticket 15 runs inside the story; keep 15 on the logs as they stand, or move the refresh to a follow-up story.  2026-12-04 fix now (user): spec step 5 and user story 26 now say "last ticket"; ticket 15 states it uses the logs as they stand when it runs (S10 = the review-code over 04–14, S11 = the close about to happen) and is now also blocked by 05. |
| R2 | resolved | completeness | 04, spec.md | Ticket 04 requires every scene, S0a included, to show "its storyboard frame", but `storyboard.md` has no S0a frame and no spec section or ticket supplies S0a's frame or caption wording. | 2026-12-04 auto: fix now — spec "Scenes" and ticket 04 now say the animatic drafts S0a's frame and caption from the spec description, settled at the 06 verdict. |
| R3 | resolved | completeness | 04, spec.md | Spec and ticket 04 say the animatic "replaces the 02 spike's code", but `movie/` doesn't exist on the story branch; the spike lives only on the unmerged local `proto/2-02-rendering-pipeline`, and no ticket says to start from it. | 2026-12-04 auto: fix now — spec "Render command" and ticket 04 now say to start from the spike code on the local `proto/2-02-rendering-pipeline` branch and bring it under `movie/`. |
| R4 | resolved | staleness | spec.md, 04, 05, 08 | The scripted prompt is still sfa's `sfa $` (storyboard, `layouts.md`/`layouts.svg`, 03's allowed list), while the extension and 08 show the repo as `how_we_work`; the spec says only "a bare shell prompt", so the prompt text and 05's allowed-text test are undecided. | 2026-12-04 needs the user (6841b3a): which prompt the terminal shows (`sfa $`, `how_we_work $` or another) is a design decision the story does not record; 05's allowed list follows it.  2026-12-04 needs the user (25761dd): unchanged — spec and 05 still say only "a bare shell prompt"; the prompt text is undecided.  2026-12-04 fix now (user): the prompt is the bare `$ `; spec "Scenes" and "Scrub check", ticket 04 (replaces the storyboard's `sfa $`) and ticket 05's allowed list now name it. |
| R5 | advisory | convention | done/01, done/02, done/03 | The closed uncertainty tickets keep their `Label:` lines, though "Closing an issue or story" deletes it for completed issues. failed test: the line names no checkable decision and changes no gate. | |
| R6 | advisory | factual | done/01 | Ticket 01's artifact link `../artifacts/01-look-and-feel-mockup/` resolves to `issues/artifacts/`; 02 and 03 use `../../artifacts/`. failed test: the path is also named in plain text and cited correctly in the spec. | |
| R7 | advisory | staleness | map.md | The map's 01 decision line still says "~55 s GIF / ~2:28 video"; the spec has ~58 s / ~2:38 after S0a. failed test: the spec carries the corrected totals; the map is only a context pointer. | |
| R8 | resolved | completeness | 15, spec.md | Ticket 15 says S10 shows "the `/review-code` that covered tickets 04–14" and S11 "every other ticket in `issues/done/`", but `implement-story` runs its `review-code` only once the frontier is empty and moves tickets to `done/` only after that review, so when 15 runs the review of 13–14 and their closing don't exist yet, and "one more `/review-code`" would be the same run's single review. |  2026-12-04 needs the user (62c6508): where S10/S11 values come from is a design choice the story does not record (an earlier review pass, S10/S11 staying plan values, or 15 in a later run).  2026-12-04 fix now (user): ticket 15 now takes S10 from the newest finished review-code (the run over 07–11) and S11 from `issues/done/` as it stands; its criterion says the last run's review covers it; spec "Endings" and ticket 11 widen the end-card note to the last run's review. |
| R9 | advisory | staleness | spec.md | Further Notes' 03 bullet still says "the post-close refresh commit" while step 5 and user story 26 now say last ticket. failed test: it is a historical note carried from ticket 03, and step 5 records the move. | |
