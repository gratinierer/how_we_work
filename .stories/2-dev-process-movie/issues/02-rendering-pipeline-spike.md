# 02 — Rendering pipeline: one source, a video and a GIF

Label: ready-for-agent
Type: prototype
Blocked by: 01

## Question

Which tooling renders both cuts reproducibly from one source in the repo,
inside the devcontainer (no ffmpeg, vhs, ImageMagick or PIL installed today;
python3 and node are)?

- Candidates to try against the look chosen in 01, e.g. HTML/SVG animation
  captured headless, a Python frame renderer, or a terminal recorder plus
  composited bot sprites.
- Must produce: an MP4 (detailed cut) and a looping GIF of ≤ 60 s and
  ≤ 8 MB, legible at 800 px wide (README cut).
- How the tooling gets into the devcontainer (pinned versions; see
  `tool-versions.env`) and what one command renders both cuts.

Artifact: a spike — a throwaway render of one storyboard scene in both
formats, with measured size and render time, under `artifacts/`. Resolves on
the user's verdict on the result.

Blocked by 01 because the pipeline depends on the chosen visual style.
