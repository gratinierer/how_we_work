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

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| C1 | resolved | standards | 04, movie/render.py:313 | `write_gif` raises IndexError on `pframes[0]` when every selected scene is `gif = "dropped"` in full mode (e.g. `--scene` of a dropped scene), after `movie.mp4` is already written, instead of a clear exit. | 2026-12-04: found.  2026-12-04: auto: fixed: a full render writes the GIF only when a selected scene is in the GIF cut, else says on stderr that `movie.gif` was not written; new test renders only the GIF-dropped fixture scene B; `scripts/check` green. |
| C2 | advisory | standards | 04, movie/sprites.py | Possible Speculative Generality: `sprites.py` is copied in but imported by nothing until ticket 07. failed test: deliberate, documented import with no failure mode. | 2026-12-04: found. |
| C3 | advisory | standards | 05, movie/render.py | Possible Speculative Generality: the production CLI carries the test-only `--scrub-identity` flag. failed test: it is what keeps CODING_STANDARDS rule 5 satisfied, and no rule forbids it. | 2026-12-04: found. |
| C4 | advisory | standards | 05, movie/tests/test_render.py | The real git path of `identity()` is never exercised, and its `git()` helper returns "" on failure silently. failed test: no cited rule, no concrete wrong behaviour beyond an untested branch. | 2026-12-04: found. |
| C5 | advisory | standards | 05, movie/render.py | Possible Primitive Obsession / Long Function: `scrub()` takes a plain identity dict and string-keyed classes with a per-class override. failed test: taste call, no rule or failure named. | 2026-12-04: found. |
| C6 | advisory | standards | 04, movie/render.py | Possible Duplicated Code: `load_scenes`, `fill`, `text_block` and `caption_lines` repeat the "must fit N lines" check. failed test: small duplication, no rule cited. | 2026-12-04: found. |
| C7 | advisory | spec | 05, movie/values.toml | The real values file has no `[end_card]` group, so the repo-URL and contact exemptions can't fire on the real film yet. failed test: no failure on the current film; the end-card ticket (11) owns the content. | 2026-12-04: found. |
| C8 | advisory | spec | 05, movie/render.py:158 | The contact exemption also requires a SHA-256 match against a code constant, beyond the spec's "held in the values file", so changing the address fails the render. failed test: no rule broken, the failure is loud, not a leak. | 2026-12-04: found. |
| C9 | advisory | spec | 05, movie/render.py:172 | The "finding texts" class matches only IDs and trailer/label markers, not free-text finding wording. failed test: no leaking input named; any approach is heuristic. | 2026-12-04: found. |
| C10 | advisory | spec | 04, movie/tests/test_render.py | No test asserts the spec's "the GIF stays within 60 s and 8 MB". failed test: not in 04's acceptance criteria and it holds today (58 s, 512 KB); ticket 13 owns the GIF cut. | 2026-12-04: found. |
| C11 | advisory | spec | 05, movie/render.py:164 | The hostname class uses a fixed TLD list, so a rarer TLD or a bare machine name passes. failed test: documented in the code, no input in the real files fails. | 2026-12-04: found. |
| C12 | advisory | standards | 04, movie/render.py:398 | Possible Duplicated Code: the C1 guard repeats the `gif != "dropped"` test found elsewhere, patching the one call site instead of letting `write_gif` handle an empty selection. failed test: no rule cited and nothing breaks, since `write_gif` has a single caller. | 2026-12-04: found. |
| C13 | advisory | standards | 04, movie/tests/test_render.py:112 | The new C1 test does not assert the stderr notice that `movie.gif` was not written. failed test: the standards require outputs to be tested, not every diagnostic. | 2026-12-04: found. |
