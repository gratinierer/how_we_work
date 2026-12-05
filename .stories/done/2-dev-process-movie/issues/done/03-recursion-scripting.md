# 03 — The recursion problem: how the late scenes get their content

Label: ready-for-human
Type: prototype
Blocked by: 01

## Question

The movie's plot is this story's own run, but its late scenes —
`implement-story`, the three parallel `review-code` reviewers, close — show
work that happens while the movie is being made. Decide:

- **Script from the plan:** write the late scenes from `spec.md` and the
  tickets, accepting they are dramatised.
- **Render last, replay real logs:** finish the source first, then fill the
  late scenes from the real `implementation.md` and `code-review.md` and
  render as the final step.
- or a mix (e.g. scripted beats, real numbers and file names patched in).

Also: how real text is scrubbed (no usernames, emails, account IDs or
absolute home paths, per the frame) and whether the movie ends with a wink
at its own recursion.

Artifact: freeform — a scene-by-scene script sketch of the late scenes in
the chosen approach, under `artifacts/`, decided with the user on the
storyboard from 01.

## Answer

Verdict by the user on 2026-12-04: **option 1, approach (C)** — scripted
scenes with real values from one hand-written data file.

- **Content:** scenes, bot actions and wording are scripted from the real
  skills; real values (ticket titles, per-axis finding counts, review
  rounds, ~20 values) come from one small committed data file the render
  reads. The render never reads live logs, so a re-render gives the same
  movie.
- **Build order:** S7/S8 values are real from the first render (already
  history); S9–S11 start as plan values marked `source: plan`. After the
  story closes, one **refresh commit** copies the real values in
  (`source: logs`, `as_of` date) and re-renders. The GIF is cut from the
  settled video after that (see 02's sequencing).
- **Refresh gate:** one more `/review-code` on the refresh commit; the end
  card owns up that this review is the one the movie does not show.
- **Scrubbing:** by hand in the data file, backed by a render-time check
  that fails the render on forbidden patterns (usernames, emails, GitHub
  owner, account IDs/ARNs, absolute paths, commit hashes, finding texts,
  timestamps). Allowed: skill and file names, shortened ticket titles,
  `#2`, model family names, the bare `sfa $` prompt.
- **Model badges:** "Sonnet reviews Opus's code" in S8/S10.
- **Bad news:** shown as it happened (a stopped ticket, a finding waiting
  for the human).
- **Winks:** video ends with the mirror (README appears, camera zooms into
  its GIF, whose first frame is S0); the GIF ends with a file card for the
  GIF itself, "Made the way it shows."
- **`as_of`:** "numbers as of <date>" on the video's end card.

Frame impact: In gains the post-close refresh commit and its extra
`/review-code`, and the render-time scrub check.

Artifact: [artifacts/03-recursion-scripting/script.md](../../artifacts/03-recursion-scripting/script.md).
