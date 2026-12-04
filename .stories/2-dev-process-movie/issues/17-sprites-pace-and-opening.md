Label: ready-for-agent
Blocked by: 16

# 17: Sprites, pace and the opening: the first ~20 seconds

## What to build

The film's first ~20 seconds are drawn for real, so the user can judge the look before the rest is polished (spec: "Order of work" step 3, "One stage", "Look", "Pace"; story extensions 4–6). The film opens on a closed curtain carrying S0's title; in S0a the human types `/setup-project` and taps "y" through its sections, the curtain lifts on a dark workshop of switched-off bots, and each file the setup writes is carried in by a bot and brings a bot to life. Everything after S0a still renders as the continuous-stage animatic.

## Acceptance criteria

- [ ] Sprites for every role from 01's HD sheet: conductor, Standards, Spec, Security (police), Implementer, Merger with the shorter, chunkier heads; sub-agents half size; every sprite has hands that hold and pass things (story extension 4 addendum)
- [ ] Every scene's duration in the scene file is about 1.5× the animatic's (spec "Pace")
- [ ] The film opens on a closed curtain carrying S0's title; in S0a the curtain lifts and the workshop goes from dark to lit (story extension 5)
- [ ] Each written file (`AGENTS.md`, `docs/agents/*`, `scripts/check`) is carried onto the set by a bot's hands and brings a bot to life; what the human types is taken from the terminal by a bot
- [ ] The repo shows as `how_we_work`, without an owner; values come from the values file (issue #1)
- [ ] From S1 on, the film still renders as the continuous-stage animatic with placeholder boxes, without a cut where the polished opening hands over
- [ ] Tests through the render command stay green, including the no-cut test across the S0a→S1 boundary
