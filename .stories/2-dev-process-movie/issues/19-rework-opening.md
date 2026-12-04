Label: ready-for-agent
Blocked by: 18

# 19: Rework the opening: finer canvas, file tree, colours, cast entrances, half speed

## What to build

The opening verdict (18, story extension 7) applied to the whole renderer and shown on the opening, S0 and S0a: the film draws at 540×675 with finer, more detailed pixel bots and larger fonts; the files on the set become a growing file tree; the terminal is coloured by kind of line; sub-agents are on stage only while they have work and are introduced each time they enter; everything moves at half speed; the curtain reads "How to get your work done with agents" (spec: "One stage", "Cast on stage", "File tree", "Terminal colours", "Pace", "Render command", "Look"). From S1 on, the film stays the animatic, now on the new canvas, with the tree and the colours.

## Acceptance criteria

- [ ] Every mode draws at the native 540×675 canvas: MP4 1080×1350 (×2), preview 540×675; bots redrawn with more detail for the finer canvas (all roles of 01, hands included); larger Spleen bitmap fonts keep caption and terminal legible on a phone
- [ ] The workshop, caption band and terminal keep the proportions of the first split (140/26/104 of 270)
- [ ] The files on the set are a file tree drawn like `tree`'s output; a bot carries each file to its place in it; only the branch being worked on is open and the rest fold to `…`; the tree never overflows the stage
- [ ] Terminal colours by kind of line: `$ ` prompt dim grey, the human's typing bright white, the agent's questions cyan, the human's answers bold green, "wrote …" and file names yellow, results and verdicts magenta, errors and open findings red; a carried chip keeps its line's colour
- [ ] A sub-agent is on stage only while it has work: it walks in when the conductor calls it, with its name card and one-line role shown as it enters, and walks off when done; in S0a each crew bot is woken and introduced this way, then leaves until it is called; the conductor stays on stage
- [ ] Half speed: every walk, carry and line of typing takes twice as long as in 17's opening, and every scene's duration in the scene file is stretched to fit (the film about 7–8 min)
- [ ] The curtain carries "How to get your work done with agents"
- [ ] Tests through the render command: dimensions per mode, no cut (including across S0→S0a→S1), the tree folds so it fits, the scrub check on name cards and tree lines; `scripts/check` green and still fast
