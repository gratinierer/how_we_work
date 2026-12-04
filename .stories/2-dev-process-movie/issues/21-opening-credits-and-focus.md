Label: ready-for-agent
Blocked by: 20

# 21: Rework the opening: banner on top, isometric stage, cast credits, one active half

## What to build

The second opening verdict (20, story extension 8) applied to the whole renderer and shown on the opening, S0 and S0a: the caption banner moves to the top of the frame; the stage gets the light isometric floor of mock-up H; the whole cast introduces itself on the closed curtain like a classic film's "starring" credits, and the curtain lifts on an empty stage; at any moment only the stage or the terminal is active, the other greyed out, with a 0.5 s pause on every switch (spec: "Look", "One stage", "Cast on stage", "One active half", "Pace"). From S1 on, the film stays the animatic, now with the new layout, floor and active-half rule.

## Acceptance criteria

- [ ] Every mode stacks the caption band on top, then the workshop, then the terminal, in the proportions 26/140/104 of 270 (65/350/260 at 540×675)
- [ ] The stage is a light floor with a 30° isometric grid (mock-up H); bots, tree, name cards and the dotted lines stay legible on it
- [ ] In S0 the curtain stays closed while the whole cast, the conductor first, steps in front of it one by one, full size, each with a card: who it is and what its work is (the roles of spec "Cast on stage"); then the curtain lifts on an empty stage and the conductor walks on before `/setup-project` runs in S0a
- [ ] S0a no longer wakes crew bots; the files `/setup-project` writes go into the tree, carried by the conductor
- [ ] One active half: whenever the terminal types or scrolls, the stage is greyed out (about a third of its brightness) and nothing moves on it, and the other way round; every switch waits 0.5 s before the first move; scene durations in the scene file are stretched to fit
- [ ] Tests through the render command: the band order and heights per mode; on sampled frames the stage and the terminal are never both changing; after a switch the newly active half is unchanged for 0.5 s; the credits' cards pass the scrub check; `scripts/check` green and still fast
