Label: ready-for-agent
Blocked by: 06

# 07: Polish S10, the review-code climax, with the HD bot sprites

## What to build

S10 becomes the first polished scene: the three reviewer bots spawn in parallel from the conductor, work, and report back, drawn as the HD pixel-art sprites (spec: "Order of work" step 3, "Look"; 01 answer).

## Acceptance criteria

- [ ] Sprites for every role from 01's HD sheet: conductor, Standards, Spec, Security (police), Implementer, Merger with the shorter, chunkier heads
- [ ] Sub-agents are half size on dotted lines from the conductor's baton, and walk in from the wings and off again (story extension 4)
- [ ] The conductor and the three reviewers fit side by side across the 216 px workshop band of the portrait frame
- [ ] S10 shows, on the one stage without a cut, the three reviewers spawning, working and reporting back, with the in-between beats settled in 06
- [ ] The sprites have hands that hold and pass things; in S10 the reviewers take the code from the conductor and carry their report cards back by hand (story extension 4 addendum)
- [ ] The file zoom (spec "File zoom"): `code-review.md` grows out of its shelf box into an overlay over the shelf, fills with its journal row and one paraphrased finding row per reviewer card, a status flips from `open` to `resolved` when the fix lands, and it shrinks back at the scene's end; the content comes from the values file
- [ ] The scrub check exempts finding rows inside a file-zoom overlay from the "finding texts" class and keeps every other class on them; tests cover both
- [ ] Every scene's duration in the scene file is about 1.5× the animatic's (spec "Pace")
- [ ] Model badges "Sonnet reviews Opus's code"
- [ ] The rest of the film still renders with placeholders; tests stay green
