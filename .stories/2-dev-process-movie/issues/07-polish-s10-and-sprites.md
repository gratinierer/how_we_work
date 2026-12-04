Label: ready-for-agent
Blocked by: 26

# 07: Polish S10, the review-code climax, with the file zoom

## What to build

S10, the climax, is polished after the opening verdict (18): the three reviewer bots spawn in parallel from the conductor, work, and report back, drawn with the sprites from 17, while `code-review.md` fills in a file zoom (spec: "Order of work" step 3, "Look", "File zoom"; 01 answer).

## Acceptance criteria

- [ ] Sub-agents are half size on dotted lines from the conductor's baton, and walk in from the wings and off again (story extension 4)
- [ ] Each reviewer enters only when the conductor calls it, with its name card and one-line role shown as it enters (Standards, Spec, Security), and walks off when its report is handed back (spec "Cast on stage", story extension 7)
- [ ] The conductor and the three reviewers fit side by side across the workshop band of the portrait frame
- [ ] S10 shows, on the one stage without a cut, the three reviewers spawning, working and reporting back, with the in-between beats settled in 06
- [ ] In S10 the reviewers take the code from the conductor and carry their report cards back by hand (story extension 4 addendum)
- [ ] The file zoom (spec "File zoom"): `code-review.md` grows out of its line in the file tree into an overlay over the tree, fills with its journal row and one paraphrased finding row per reviewer card, a status flips from `open` to `resolved` when the fix lands, and it shrinks back at the scene's end; the content comes from the values file
- [ ] The scrub check exempts finding rows inside a file-zoom overlay from the "finding texts" class and keeps every other class on them; tests cover both
- [ ] Model badges "Sonnet reviews Opus's code"
- [ ] The rest of the film still renders as before (polished opening, animatic elsewhere); tests stay green
