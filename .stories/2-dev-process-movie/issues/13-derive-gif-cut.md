Label: ready-for-agent
Blocked by: 12

# 13: Render the README GIF, the whole film, from the settled video

## What to build

The full render writes the README GIF again beside the MP4: the whole settled film, every scene at its video duration, nothing dropped, ending like the video (spec: "Order of work" step 4, "Render command", "Endings"; story extension 12, which replaced the earlier stripped-down cut).

## Acceptance criteria

- [ ] The full render makes the GIF again beside the MP4 (story extension 4), with every scene of the scene file at its video duration; the scene file gains no GIF fields
- [ ] The GIF ends like the video (the bow, the mirror wink, the curtain with the end card); no GIF-only file card
- [ ] 540×675 (the native canvas), 10 fps, one exact palette, no dithering, lines appear at once, legible at 540 px in the README and at full width on a phone
- [ ] Tests: the full render's GIF has the native size, 10 fps and the sum of the video durations; its size is reported in the commit body (no cap)
