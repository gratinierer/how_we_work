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

## Answer

Verdict by the user on 2026-12-04: **option 1, accept the pipeline.**

- **Tooling:** one Python render script run through `uv` with Pillow and
  imageio-ffmpeg (bundled ffmpeg), versions pinned in the script header and
  a `uv lock --script` lock file. No system packages, no browser.
- **Canvas:** 400 × 225 pixel-art frames, integer-upscaled — GIF 800 × 450,
  MP4 1600 × 900 (h264, yuv420p, 30 fps, typing animation).
- **GIF:** 10 fps, one exact palette, no dithering, lines appear at once.
- **Source:** lives in `movie/`, rendered by one `uv run` command.
- **Committed outputs:** the rendered GIF (for the README embed); the MP4 is
  not committed (attached wherever it is posted).
- **Font:** Spleen pixel font (BSD-2-Clause), credited in the README and on
  the end card.
- **Measured on S10:** GIF 23 KB/s (≈ 1.3 MB for 55 s; ≈ 4 MB even at 3×
  motion), MP4 7 KB/s, full render ≈ 6 s.

Sequencing, the user's idea with the verdict: **make the movie first, then
derive the GIF with reduced content in a second phase, once the movie is
fully settled.**

Frame impact: the README GIF becomes a second phase derived from the
settled video, not a co-equal cut built alongside it; the spec orders the
work video-first and fixes the GIF's scene cut only after the video is
settled.

Artifact: [artifacts/02-rendering-pipeline-spike/README.md](../../artifacts/02-rendering-pipeline-spike/README.md);
code on the local branch `proto/2-02-rendering-pipeline` (`cf357b0`).
