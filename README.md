# how_we_work

## How to get your work done with agents

A real story run, filmed from the human's chair: the human decides, the agents build.

![The film](movie/how-we-work.gif)

### How to start

1. Clone the repo:

   ```sh
   git clone https://github.com/gratinierer/how_we_work.git
   cd how_we_work
   ```

2. Log in to the GitHub CLI (`gh auth login`): every story is backed by a
   GitHub issue, which the agent creates for you.
3. Start your coding agent in the repo folder: Claude Code (`claude`),
   GitHub Copilot, Cursor, or any agent that reads `AGENTS.md` and the
   skills under `.claude/skills/`.
4. Hand it your idea:

   ```text
   /start-story "my idea"
   ```

From there the agent leads: each step ends with "X is done. Next would be
Z. Shall we continue with it now?", and a yes runs the next step. Lost
track? `/whats-next` tells you where a story stands.

### The workflow the agents lead you through

```text
start-story → de-risk → to-spec → to-tickets → review-story → implement-story → close
```

- **start-story**: you and the agent agree on the frame, what is in and
  out, and what is still uncertain. Each uncertainty becomes a ticket.
- **de-risk**: each uncertainty is settled with an artifact: a mockup, a
  spike, a data-model sketch or some research.
- **to-spec**: the decisions are written down in `spec.md`.
- **to-tickets**: the spec is cut into small tickets that block each other
  where they must.
- **review-story**: a second model reviews the plan before any code exists.
- **implement-story**: agents build the tickets one at a time, test first,
  then other models review the code on three axes: standards, spec and
  security.
- **close**: the tickets and the story move to `done/`.

You decide at every step; the agents do the work and ask when something is
yours to decide. Everything lands in `.stories/<n>-<slug>/` as plain
markdown. The details are in
[`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md).

### The film

The film is rendered from `movie/scenes.toml` and `movie/values.toml` by
`movie/render.py`; its usage docstring lists the render modes.

Fonts: Spleen by Frederic Cambus, BSD-2-Clause; Sony Fixed by Sony Corp.,
HPND. Their licences are in `movie/fonts/`.
