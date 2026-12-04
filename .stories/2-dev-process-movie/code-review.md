# 2-dev-process-movie: code review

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
| 2026-12-04T21:10Z | code-review | 04, 05 @ 556ae18..e846075 | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, merges by claude-haiku-5-5) | 11 new: 6 standards, 5 spec, 0 security (10 advisory) | auto round 1, caller mode (implement-story), commit filter (#2); reviewers same family as the author (weaker independence) |
| 2026-12-04T21:10Z | check | @ e846075 | scripts/check | — | skeleton, nothing checked (baseline at run start, supplied by implement-story) |
| 2026-12-04T21:20Z | walkthrough | 04, 05 @ 18dae9c | claude-opus-5-5 (auto) | 0 new, 1 resolved, 0 still open | auto walkthrough, not a review pass |
| 2026-12-04T21:35Z | code-review | 04, 05 @ e846075..e992690 | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, fix by the orchestrator claude-opus-5-5) | 2 new: 2 standards, 0 spec, 0 security (2 advisory) | auto round 2, fix commits only, caller mode (implement-story), commit filter (#2); reviewers same family as author and orchestrator (weaker independence) |
| 2026-12-04T21:40Z | check | @ e992690 | scripts/check | — | loop end check: green |
| 2026-12-04T23:40Z | code-review | 16 @ e992690..b130e72 | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, merge by claude-haiku-5-5) | 6 new: 2 standards, 4 spec, 0 security (6 advisory) | auto round 1, caller mode (implement-story), commit filter (#2); reviewers same family as the author (weaker independence); C12, C13 now point at removed GIF code |
| 2026-12-04T23:40Z | check | @ b130e72 | scripts/check | — | green (baseline at run start, supplied by implement-story) |
| 2026-12-04T23:41Z | check | @ b130e72 | scripts/check | — | loop end check: skipped: fresh green at e992690, 1 reviews since, code changed since (4 files) |
| 2026-12-05T00:50Z | code-review | 17 @ b130e72..b8b8cdf | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, merge by claude-haiku-5-5) | 4 new: 3 standards, 1 spec, 0 security (4 advisory) | auto round 1, caller mode (implement-story), commit filter (#2); reviewers same family as the author (weaker independence); C2 moot (sprites.py now used) |
| 2026-12-05T00:50Z | check | @ b8b8cdf | scripts/check | — | green (baseline at run start, supplied by implement-story) |
| 2026-12-05T00:51Z | check | @ b8b8cdf | scripts/check | — | loop end check: skipped: fresh green at e992690, 2 reviews since, code changed since (6 files) |
| 2026-12-05T10:20Z | code-review | 19 @ b8b8cdf..4b385de | claude-sonnet-5-5 (dispatched; code by claude-opus-5-5, merge by claude-haiku-5-5) | 6 new: 3 standards, 3 spec, 0 security (6 advisory) | auto round 1, caller mode (implement-story), commit filter (#2); reviewers same family as author and orchestrator (weaker independence); stop clean |
| 2026-12-05T10:20Z | check | @ 4b385de | scripts/check | — | green (baseline at run start, supplied by implement-story) |
| 2026-12-05T10:21Z | check | @ 4b385de | scripts/check | — | loop end check: green |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| C1 | resolved | standards | 04, movie/render.py:313 | `write_gif` raises IndexError on `pframes[0]` when every selected scene is `gif = "dropped"` in full mode (e.g. `--scene` of a dropped scene), after `movie.mp4` is already written, instead of a clear exit. | 2026-12-04: found.  2026-12-04: auto: fixed: a full render writes the GIF only when a selected scene is in the GIF cut, else says on stderr that `movie.gif` was not written; new test renders only the GIF-dropped fixture scene B; `scripts/check` green. |
| C2 | advisory | standards | 04, movie/sprites.py | Possible Speculative Generality: `sprites.py` is copied in but imported by nothing until ticket 07. failed test: deliberate, documented import with no failure mode. | 2026-12-04: found.  2026-12-05: moot: ticket 17 imports and uses sprites.py. |
| C3 | advisory | standards | 05, movie/render.py | Possible Speculative Generality: the production CLI carries the test-only `--scrub-identity` flag. failed test: it is what keeps CODING_STANDARDS rule 5 satisfied, and no rule forbids it. | 2026-12-04: found. |
| C4 | advisory | standards | 05, movie/tests/test_render.py | The real git path of `identity()` is never exercised, and its `git()` helper returns "" on failure silently. failed test: no cited rule, no concrete wrong behaviour beyond an untested branch. | 2026-12-04: found. |
| C5 | advisory | standards | 05, movie/render.py | Possible Primitive Obsession / Long Function: `scrub()` takes a plain identity dict and string-keyed classes with a per-class override. failed test: taste call, no rule or failure named. | 2026-12-04: found. |
| C6 | advisory | standards | 04, movie/render.py | Possible Duplicated Code: `load_scenes`, `fill`, `text_block` and `caption_lines` repeat the "must fit N lines" check. failed test: small duplication, no rule cited. | 2026-12-04: found. |
| C7 | advisory | spec | 05, movie/values.toml | The real values file has no `[end_card]` group, so the repo-URL and contact exemptions can't fire on the real film yet. failed test: no failure on the current film; the end-card ticket (11) owns the content. | 2026-12-04: found. |
| C8 | advisory | spec | 05, movie/render.py:158 | The contact exemption also requires a SHA-256 match against a code constant, beyond the spec's "held in the values file", so changing the address fails the render. failed test: no rule broken, the failure is loud, not a leak. | 2026-12-04: found. |
| C9 | advisory | spec | 05, movie/render.py:172 | The "finding texts" class matches only IDs and trailer/label markers, not free-text finding wording. failed test: no leaking input named; any approach is heuristic. | 2026-12-04: found. |
| C10 | advisory | spec | 04, movie/tests/test_render.py | No test asserts the spec's "the GIF stays within 60 s and 8 MB". failed test: not in 04's acceptance criteria and it holds today (58 s, 512 KB); ticket 13 owns the GIF cut. | 2026-12-04: found. |
| C11 | advisory | spec | 05, movie/render.py:164 | The hostname class uses a fixed TLD list, so a rarer TLD or a bare machine name passes. failed test: documented in the code, no input in the real files fails. | 2026-12-04: found. |
| C12 | advisory | standards | 04, movie/render.py:398 | Possible Duplicated Code: the C1 guard repeats the `gif != "dropped"` test found elsewhere, patching the one call site instead of letting `write_gif` handle an empty selection. failed test: no rule cited and nothing breaks, since `write_gif` has a single caller. | 2026-12-04: found.  2026-12-04: the GIF code it points at was removed by ticket 16 (MP4-only full render). |
| C13 | advisory | standards | 04, movie/tests/test_render.py:112 | The new C1 test does not assert the stderr notice that `movie.gif` was not written. failed test: the standards require outputs to be tested, not every diagnostic. | 2026-12-04: found.  2026-12-04: the GIF code it points at was removed by ticket 16 (MP4-only full render). |
| C14 | advisory | standards | 16, movie/tests/test_render.py:99 | `mp4_frames` leaves the `imageio_ffmpeg.read_frames` pipes unclosed, so a direct test run prints `ResourceWarning`s. failed test: `scripts/check` captures them and stays silent, so CODING_STANDARDS rule 3 is met. | 2026-12-04: found. |
| C15 | advisory | standards | 16, movie/render.py:211 | Possible silent fallback: `git()` turns a nonzero exit into "". failed test: the pre-existing C4 area, no rule cited; the scrub reports blank values as unreadable. | 2026-12-04: found. |
| C16 | advisory | spec | 16, movie/scenes.toml | S0's title prop and five sub-agents stand on stage from frame one with no bot carrying or walking them in. failed test: it is the ticket's specified first-scene behaviour. | 2026-12-04: found. |
| C17 | advisory | spec | 16, movie/render.py | The crowded-scene squeeze in `plan()` rescales the conductor's fetch time for a typed line but not `line_start`, so a chip could reach the conductor before its line is typed. failed test: speculative, not seen in the real film, timing only. | 2026-12-04: found. |
| C18 | advisory | spec | 16, movie/tests/test_render.py | No test asserts that props are always carried and sub-agents always walk in; the no-cut test only bounds pixel change at boundaries. failed test: not among the ticket's listed test criteria. | 2026-12-04: found. |
| C19 | advisory | spec | 16, movie/render.py | The `~ beat ~` placeholders are still drawn in the workshop. failed test: carried over from the in-between action spec, not new scope. | 2026-12-04: found. |
| C20 | advisory | standards | 17, movie/render.py | Possible Repeated Switches: `half_width`, `chip_at`, `anchor` and `draw_bot` each branch on `drawing == "animatic"`. failed test: four small local branches, no standard named; a table would add machinery. | 2026-12-05: found. |
| C21 | advisory | standards | 17, movie/render.py | Possible Mysterious Name: the planner's wing position uses a bare `12` (`W - 12`) where it had `W - box_w("main")`. failed test: one literal in a commented hunk, it misleads no reader. | 2026-12-05: found. |
| C22 | advisory | standards | 17, movie/render.py | Possible Long Function: the planner and `draw_workshop` each grew ~40 lines mixing polished and animatic logic. failed test: no cited standard; pressure on C3–C6, not a new defect. | 2026-12-05: found. |
| C23 | advisory | spec | 17, movie/scenes.toml | S1 still types `$ claude` after S0a's session, against spec "S1 doesn't type `$ claude` again". failed test: ticket 09 owns S1 and this criterion; not in 17's scope. | 2026-12-05: found. |
| C24 | advisory | standards | 19, movie/render.py:62 | The pace comment cites "ticket 17's opening", a story reference in code (CODING_STANDARDS.md rule 8) that will go stale. failed test: no decision is restated and no failure is named, only a dangling ticket reference. | 2026-12-05: found. |
| C25 | advisory | standards | 19, movie/render.py:398 | Possible Primitive Obsession: terminal line kinds are inferred by a hard-coded keyword regex rather than declared in `scenes.toml`, so changed wording silently changes a line's colour. failed test: no cited rule and no concrete failing input named. | 2026-12-05: found. |
| C26 | advisory | standards | 19, movie/tests/test_render.py:1 | Possible Duplicated Code: the tests repeat render.py's canvas geometry (540, 675, 350, 415, the 24 px row), so a layout change edits both files. failed test: deliberate black-box testing under rule 4; no failure named. | 2026-12-05: found. |
| C27 | advisory | spec | 19, movie/scenes.toml | The non-file props ("issue #2", "frame", S10's report cards, S12's "/deliver") are dropped from S1 on, though spec "One stage" has bots carry tickets, findings and report cards, and S10's "report cards fly back" loses its object. failed test: a file tree holds only files, and 20 or a later polish ticket can restore them; the user should confirm the intent. | 2026-12-05: found. |
| C28 | advisory | spec | 19, movie/scenes.toml:14 | The `terminal` comment still says "<= 13 lines of 43 columns" while the code enforces 10 lines of 45 (`TERM_ROWS`, `COLS`). failed test: stale comment only; the code checks are right. | 2026-12-05: found. |
| C29 | advisory | spec | 19, movie/render.py | A sub-agent walks in at the start of the scene that adds it, not on a visible call from the conductor (spec "Cast on stage": "walks in when the conductor calls it"). failed test: met at scene granularity; no test or spec line demands a visible call. | 2026-12-05: found. |
