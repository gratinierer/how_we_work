# 2-dev-process-movie: map

## Destination

A settled `spec.md` for the movie: look, rendering pipeline and how the
recursive late scenes are produced, ready for `to-tickets`.

## Notes

- Frame and clarifications: `story.md`.
- Two cuts from one source: detailed MP4 video, README GIF (≤ 60 s, ≤ 8 MB,
  800 px).
- Prototype tickets resolve only on the user's verdict.

## Decisions so far

<!-- one line per closed ticket: [title](issues/done/NN-*.md): gist -->

- [Look and feel: human's-eye view and bot characters](issues/done/01-look-and-feel-mockup.md): HD pixel-art bots with a distinct silhouette per role (conductor main agent, police Security), split-screen layout A, warm palette, ~55 s GIF / ~2:28 video.
- [Rendering pipeline: one source, a video and a GIF](issues/done/02-rendering-pipeline-spike.md): Python + Pillow + imageio-ffmpeg via `uv`, 400×225 canvas (MP4 1600×900, GIF 800×450), source in `movie/`; video first, GIF derived once the video is settled.
- [The recursion problem: how the late scenes get their content](issues/done/03-recursion-scripting.md): (C) scripted scenes + one hand-scrubbed data file of real values; plan values until close, then a reviewed refresh commit; mirror wink in the video.

## Fog

- Caption wording and pacing per scene, once the storyboard exists.
- Where the rendering source lives in the repo (`scripts/`, `docs/`, a new
  top-level folder), once the pipeline is chosen.
