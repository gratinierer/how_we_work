Label: ready-for-agent
Blocked by: 24

# 25: Rework the flow: real skill exchanges, meaningful answers, two terminal fonts

## What to build

The fourth opening verdict (24, story extension 10) applied to the whole film: every scene's terminal exchanges follow what the skills really do, the human answers in short meaningful words, the human's and Claude's lines use two bitmap faces, the carried skill badge shows in full, and S0's description is clearer (spec: "Real flow", "Scenes" S0a, "Dialogue terminal", "Look").

## Acceptance criteria

- [ ] Every exchange in `movie/scenes.toml`, S0a to S12, is one the skill shown really has, checked against its `.claude/skills/<skill>/SKILL.md`, `AGENTS.md` and `docs/agents/issue-tracker.md`: only questions it really asks, in its order, shortened; nothing invented (no tracker question, no "5 default roles" question in S0a: `/setup-project` asks for the GitHub repo, whether to keep the default triage labels, and the `.gitignore` languages)
- [ ] `/setup-project` is shown as run once for the repo, not before every story: S0a's description no longer says "Before any story"
- [ ] The human never answers with a bare "y" or "yes": each answer is short and names what the human decides; the values file holds any real answer it shows
- [ ] The human's lines (typing, skill badges, answers) and Claude's lines are drawn in two clearly different bitmap faces: Claude keeps Spleen, the human's face is vendored under `movie/fonts/` with its licence file, Latin-1, no new dependency
- [ ] The skill badge a bot carries shows the whole skill name ("/setup-project", not "/setup-proje")
- [ ] S0's description reads "A real story run, filmed from the human's chair: the human decides, the agents build."
- [ ] Tests through the render command: the two faces differ for the human's and Claude's lines, a carried badge is drawn whole; `scripts/check` green and still fast
