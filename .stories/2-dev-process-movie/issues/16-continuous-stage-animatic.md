Label: ready-for-agent
Blocked by: 04, 05

# 16: Continuous-stage animatic: one take, bots enter and leave

## What to build

The animatic becomes one continuous take on one stage, still with placeholder boxes, so the user can judge the film as a movie (spec: "One stage", "Scene file", "Order of work" step 1; story extension 4). No frame ever cuts: the workshop stays on screen, bots walk in and out through the wings, props pile up on the set, captions cross over, and the shell scrolls on.

## Acceptance criteria

- [ ] Each scene in the scene file states its end state: the cast on stage and the props on the set, named as placeholder ids the render draws as labelled boxes; this replaces the per-scene storyboard ASCII frame and the `frame` field (the storyboard stays reference only), while each scene's terminal lines and caption stay; GIF durations, "dropped" and GIF wording are gone from it
- [ ] The first scene's end state is on stage from the film's first frame; every later scene starts from the previous scene's end state
- [ ] A contact-sheet tile shows its scene's last frame, the end state, as 04 defined it
- [ ] The render animates the change from one scene's end state to the next at the start of the next scene: sub-agent boxes walk in from the wings and off again, props appear on the set; no frame is a hard cut
- [ ] The conductor box stays on stage all film; sub-agent boxes stay on their dotted line to it while they work
- [ ] Every input and output passes through a bot's hands: a placeholder bot picks it up, carries it, works on it and hands it on (files, tickets, findings, report cards, and what the human types, taken from the terminal); no prop appears on the set by itself
- [ ] Captions fade or type over the previous one in the caption band
- [ ] The terminal is one shell session that scrolls on across scenes and is never cleared
- [ ] The camera is fixed on the one set
- [ ] The full render makes the MP4 only; `--preview`, `--scene` and `--contact-sheet` keep working, and the scrub check still runs before anything is written
- [ ] Reordering two scenes in the scene file is a one-line edit and still renders without a cut
- [ ] Tests through the render command: no two consecutive frames at a scene boundary differ in more than the changing parts (no full-frame cut), frame counts, scene filter, contact sheet, scrub check; `scripts/check` green
