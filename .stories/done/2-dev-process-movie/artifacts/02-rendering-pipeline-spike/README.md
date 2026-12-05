# 02 — Rendering pipeline spike

Branch: `proto/2-02-rendering-pipeline` (local, commit `cf357b0`, made from
`5f9b7da`). The worktree has been removed. Check out the branch to rerun it.

## Question

Which tooling renders both cuts reproducibly from one source in the repo,
inside the devcontainer (no ffmpeg, ImageMagick or PIL installed): an MP4
detailed cut, and a looping GIF of ≤ 60 s and ≤ 8 MB that is legible at 800 px
wide?

## Approach (built)

A Python frame renderer, `movie/proto-2-02/render.py`, run with uv:

- A PEP 723 header pins `pillow==12.0.0` and `imageio-ffmpeg==0.6.0`, and
  `render.py.lock` (from `uv lock --script`) locks the hashes. The run
  checks that `uv run --locked` passes. imageio-ffmpeg includes a static
  ffmpeg 7.0.2 binary, so nothing goes through apt and no system ffmpeg is
  needed.
- Each frame is drawn with Pillow on a native **400×225** canvas, with no
  antialiasing. The pixel sprites come from the 01 mockup generator, copied
  in as `sprites.py`. The conductor is drawn at 2 px per cell and the
  sub-agents at 1 px per cell. The text uses bitmap fonts.
- Layout A from 01: a dark terminal on the left, the warm off-white workshop
  on the right and a caption strip along the bottom.
- **GIF**: 10 fps, scaled ×2 with nearest neighbour to **800×450**. Every
  colour is exact, so the frames share one 40-colour palette with no
  dithering. Pillow crops each frame to the changed area and merges
  identical frames (110 frames are stored as 89). Lines appear at once and
  the cursor blinks.
- **MP4**: 30 fps, scaled ×4 to **1600×900**, h264 yuv420p, CRF 20,
  `-tune animation`. Text is typed out (14 chars/s for the human, 60 chars/s
  for agent output).
- Scene S10 (review-code climax). The conductor spawns Standards, Spec and
  Security on dotted lines from the baton. All three read one diff page and
  bob while they think. Each flies a report card back to the conductor, the
  merged card and `## code-review.md` appear, and the terminal prints the
  findings table. The video cut takes 22 s and the GIF cut 11 s, as in the
  storyboard. The scene is rough.

## One command

```
uv run movie/proto-2-02/render.py      # from the repo root; writes out/s10.mp4, out/s10.gif, stills
```

## Measurements (this devcontainer, 6 cores)

| | Length | Frames | Size | Rate | Render time |
|---|---|---|---|---|---|
| GIF 800×450, 10 fps | 11 s | 110 (89 stored) | 257 KB | **23 KB/s** | 0.2 s |
| MP4 1600×900, 30 fps | 22 s | 660 | 147 KB | 7 KB/s | 2.9 s |

On the first run, uv downloads about 35 MB of wheels in a few seconds. After
that, a full run takes about 6 s wall time.

**Extrapolation:** S10 is one of the busiest scenes. The full ~55 s GIF at
23 KB/s comes to **~1.3 MB**. Even at 3× the motion per second it stays near
4 MB, well under the 8 MB budget. That leaves room for 12 fps or a ×2
canvas. The full ~2:28 video comes to well under 5 MB.

**Legibility:** I checked the samples at 800 px. The 5×8 terminal font (shown
10×16) and the 6×12 caption font (shown 12×24) read cleanly. The bots keep
their silhouettes, even at 1 px per cell. See `still-06.0s.png` and
`still-10.5s.png`.

Samples (scratchpad, may be cleared):
`/tmp/claude-1001/-workspaces-sfa/8998ba3c-df92-4721-b179-9446b540f100/scratchpad/spike02/`
holds `s10.gif`, `s10.mp4`, `still-01.5s.png`, `still-06.0s.png`,
`still-10.5s.png`, `video-04.0s.png` and `video-19.0s.png`.

## Pinning and fonts

- **Pins:** the Python deps are pinned in the script header plus
  `render.py.lock`, and the ffmpeg version comes with them. One addition to
  `tool-versions.env` would be enough at most: uv is already pinned there
  (`UV_VERSION=0.13.6`, though the devcontainer currently runs uv 0.13.8;
  this run worked on it). Python is not pinned: `requires-python >= 3.11`,
  and uv chose 3.14 here. Pin it with `uv python pin` if the output must
  match byte for byte.
- **Fonts:** Spleen 2.3.0 (`spleen-5x8.bdf`, `spleen-6x12.bdf`) from
  github.com/fcambus/spleen, under a **BSD-2-Clause** licence. The licence
  file is bundled next to the fonts. The fonts total about 130 KB. The BSD-2
  binary clause makes it safest to credit Spleen in the README section and
  the end card. Pillow loads BDF fonts directly: the script converts them to
  `.pil` in a temp dir on each run. Pillow's own default font was not used:
  its bitmap font is tiny and not monospace at useful sizes, and the scalable
  default is not a pixel font. Cozette (MIT) and Terminus (OFL) would also
  work.

## Alternative considered (not built)

**HTML/SVG animation captured with a headless browser** (Playwright or
Puppeteer screenshots, then ffmpeg). Not better here:

- It needs a headless Chromium (about 150 MB plus system libraries) on top of
  ffmpeg, which is a heavier and less reproducible devcontainer pin.
- It captures each frame by screenshot, which is slower and timing-sensitive.
- Browser text rendering adds antialiasing. That inflates the GIF palette
  (dithering, larger files) unless crispEdges and the font are both
  controlled tightly.

The one gain is that CSS and SVG tooling suits smooth vector motion, but the
look chosen in 01 is pixel art, which Pillow draws natively. The 01
generator already holds the sprites as Python cell grids.

## Open choices for the user

1. **Native canvas and output sizes.** The spike draws at 400×225, which
   gives the GIF exactly 800×450 and the MP4 1600×900. The alternative is
   480×270, which gives an MP4 of exactly 1920×1080 but a GIF of 960 px
   (shown scaled to 800 in the README) or a non-integer scale. Is 1600×900
   fine for LinkedIn?
2. **GIF frame rate:** 10 fps (this spike) or 12 fps. The budget allows
   either.
3. **Where the real pipeline lives:** `movie/` with the script and a
   `pyproject.toml` or the PEP 723 header, plus a `scripts/render-movie`
   wrapper. Should the rendered GIF and MP4 be committed (the README embed
   needs the GIF in the repo) or attached to a release?
4. **Credit line for Spleen** (BSD-2): in the README only, or also on the end
   card.

Verdict: accepted 2026-12-04 (option 1); video first, GIF derived afterwards. See issues/done/02-rendering-pipeline-spike.md.
