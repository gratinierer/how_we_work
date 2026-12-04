Label: ready-for-agent

# 04: Animatic: the whole film from the scene file

## What to build

One `uv run` command renders the whole film as a rough animatic, so the user can watch every scene on the real timeline before anything is polished (spec: "Order of work" step 1, "Scene file", "Render command").

The scene file lists S0, S0a, S1–S12 in order, each with its video duration, GIF duration, caption, frame and the values it shows. A first values file holds the known values (S7/S8 real, S9–S11 as `source: plan`, S0a from issue #1). Each scene draws its storyboard ASCII frame, re-laid into the portrait 4:5 stack (the storyboard's right half, the workshop, on top; the caption band; its left half, the terminal, below), in the Spleen terminal font, with the bare `$ ` prompt in place of the storyboard's `sfa $`, with its caption and placeholder bots: labelled boxes that appear or slide. The storyboard has no S0a frame, so this ticket drafts S0a's frame and caption from the spec's "Scenes" description, in the storyboard's style; the verdict in 06 settles them. The animatic starts from the 02 spike's code (render script, sprites, Spleen fonts with their licence, lock file), which lives only on the local branch `proto/2-02-rendering-pipeline`: bring it onto the story branch under `movie/` and build from there; the spike's own folder does not survive.

## Acceptance criteria

- [ ] The command renders the full mode (MP4 1080×1350 at 30 fps, GIF 648×810 at 10 fps), the preview mode (GIF 216×270 at 10 fps), the scene filter (only the named scenes) and the contact sheet (one still per scene, in scene-file order)
- [ ] Every frame uses the stacked split of the spec's "Look" (workshop 140 px, caption band 26 px, terminal 104 px on the 216×270 canvas), with captions in the band
- [ ] Reordering, cutting or changing a scene's duration or caption is an edit to the scene file only
- [ ] Every scene appears with its storyboard frame and caption, S0a with its drafted frame and caption; the in-between beats show as captioned placeholders
- [ ] The render draws only from the scene file and values file, never from `.stories/` or git (only the scrub check of ticket 05 reads the git username and owner)
- [ ] Tests drive only the render command: dimensions per mode, frame count = sum of durations × fps, scene filter, contact-sheet tiles, identical frames on a re-render; small fixture scene files keep them fast, plus one preview render of the real scene file
- [ ] `scripts/check` runs the tests and stays quiet on success
- [ ] Dependencies pinned in the script header and a committed script lock file with hashes, installed only from it (`uv run --locked`); Python pinned to `==3.14.*` with no interpreter download (`--no-python-downloads`), failing clearly without it; no system packages, no browser (rules 6 and 8)
