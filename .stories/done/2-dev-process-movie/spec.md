# 2-dev-process-movie: spec

Settled from `story.md` (frame, clarifications, the S0a story extension and
story extension 2, mobile first),
the `## Answer`s of tickets 01–03, and their artifacts:
`artifacts/01-look-and-feel-mockup/` (storyboard, layouts, HD bot sheet),
`artifacts/02-rendering-pipeline-spike/` and
`artifacts/03-recursion-scripting/script.md`.

## Problem Statement

Many people hear "agentic development" but can't picture what it is: who
types what, what the agents actually do, where the human still decides, and
what the process leaves behind. This repo has a concrete, skill-driven
workflow (`setup-project → start-story → de-risk → to-spec → to-tickets →
review-story → implement-story → close`), but it only exists as prose in
`docs/agents/issue-tracker.md` and the skills. An outsider has nothing to
watch.

Making a movie of it is costly to get right: scene order, pacing and the
in-between action are only judged well once you can watch them, and
polishing pixel-art scenes that later get cut or reordered is wasted work.

## Solution

A short movie of this very story's run, told from the human's point of
view, in one portrait 4:5 frame made for phones: a workshop on top where
pixel-art bots (the agents and sub-agents) do most of the work, captions
in a band in the middle, and a terminal below where the human types skills
and answers at the doors. It opens with `/setup-project` lifting the
curtain and bringing the bots to life, and climaxes with three parallel
`review-code` reviewer bots.

It comes in two cuts from one reproducible source: a detailed video (MP4,
captions, no audio) first, and a looping README GIF of the whole film
rendered from the settled video afterwards (story extension 12).

The work starts with a rough **animatic**: every scene on the real timeline
with its caption, placeholder bots and the storyboard's frames, cheap to
make and to re-render. The user decides the scenes and their orchestration
on the animatic. Only then are scenes polished one by one, and the film
stays watchable at every step.

## User Stories

1. As an outsider who heard "agentic development", I want to watch a short movie of a real agentic workflow, so that I can picture what it is.
2. As an outsider, I want to see the process from the human's seat, so that I understand where a person types, answers and decides.
3. As an outsider, I want the agents shown as distinct, likeable bot characters, so that I can tell who is doing what without reading code.
4. As an outsider, I want each bot role to differ by silhouette, not only colour, so that the roles read even on a small screen or for colour-blind viewers.
5. As an outsider, I want the movie to open with `/setup-project` lifting the curtain on a dark workshop, so that I see that the rules come first and bring the agents to life.
6. As an outsider, I want to see the files each step leaves behind (`AGENTS.md`, `story.md`, `spec.md`, tickets, review records), so that I see the process is concrete and inspectable.
7. As an outsider, I want to see sub-agents visibly spawn from the main agent and report back, so that parallel agent work becomes tangible.
8. As an outsider, I want the climax to show three parallel reviewers (Standards, Spec, Security), so that I see that code is checked from several angles.
9. As an outsider, I want continuous action between the milestones (agents reading, checking, thinking, handing work on), so that it feels like a movie, not a slideshow.
10. As an outsider, I want captions instead of audio, so that I can watch muted on LinkedIn or in a talk.
11. As an outsider, I want bad news shown as it happened (a stopped ticket, a finding waiting for the human), so that I trust the movie is honest.
12. As a README visitor, I want a looping GIF of the whole film that stays legible at 540 px, so that I get the idea without leaving the page.
13. As a README visitor, I want the GIF under "How to get your work done with agents" with alt text, so that it is findable and accessible.
14. As a reader of `docs/agents/issue-tracker.md`, I want a link from "Story workflow" to the movie, so that the prose and the picture meet.
15. As the maintainer, I want a rough animatic of the whole film first, so that I can decide scenes, order and timing before anyone polishes a scene.
16. As the maintainer, I want the scenes defined as data in one file (order, duration, caption, frame, values used), so that reordering, cutting or stretching a scene is a one-line edit.
17. As the maintainer, I want a fast preview mode (native 540×675, 10 fps, GIF only), so that each check of a change comes back almost instantly.
18. As the maintainer, I want to render a single scene by name, so that I can iterate on one scene without rendering the film.
19. As the maintainer, I want a contact sheet with one still per scene, so that I can judge the arc at a glance.
20. As the maintainer, I want to give a verdict on the animatic before polishing starts, so that the expensive work follows a settled plan.
21. As the maintainer, I want polished scenes to replace placeholder scenes one at a time, starting with S10 and S0a, so that the best value lands first and the film is always complete.
22. As the maintainer, I want one command to render every output, so that the movie is reproducible by anyone in the devcontainer.
23. As the maintainer, I want the render to need no system packages and no browser, so that it runs in the devcontainer as is.
24. As the maintainer, I want real values (ticket titles, finding counts, review rounds) read from one committed data file, never from live logs, so that a re-render gives the same movie.
25. As the maintainer, I want values that do not exist yet marked as plan values, so that the movie can be built before the story closes.
26. As the maintainer, I want one refresh commit, once every other ticket is done, that swaps plan values for real ones, so that the final movie is honest about this story's own run.
27. As the maintainer, I want the render to fail on forbidden patterns in the data and captions, so that no username, email, owner, account ID, path, hash or timestamp is ever published.
28. As the maintainer, I want the GIF rendered only after the video is settled, as the whole film with no cut of its own (story extension 12), so that I don't maintain two cuts.
29. As the maintainer, I want the rendered GIF committed and the MP4 left out of git, so that the README embed works and the repo stays small.
30. As the maintainer, I want the Spleen font credited in the README and on the end card, so that its BSD-2-Clause licence is honoured.
31. As the maintainer, I want the render's tests to run in `scripts/check`, so that reviews and CI catch a broken movie build.
32. As a LinkedIn viewer on a phone, I want the video in portrait 4:5 at 1080×1350, so that it fills the feed uncropped and stays sharp.
33. As a viewer of the video, I want the ending mirror wink (the README appears, a file zoom into its GIF), so that the recursion lands.
34. (Dropped by story extension 12: the GIF is the whole film and ends like the video.)
35. As a phone viewer, I want the bots on top, the captions in the middle and the shell below, so that I can follow both without turning the phone.

## Implementation Decisions

**Order of work** (this session's decision, on top of 02's video-first
sequencing):

1. **Animatic.** One render of the whole film from the scene file: each
   scene shows its storyboard ASCII frame, re-laid stacked (workshop on top,
   terminal below)
   drawn with the terminal font on the real timeline, its caption, and
   placeholder bots (labelled boxes that appear or slide). Ships with the
   scene file, the preview mode, the scene filter and the contact sheet.
   Then (story extension 4) the animatic is reworked into one continuous
   take on one stage (ticket 16): each scene's end state (cast and props)
   replaces its storyboard frame, which stays reference only, and the
   verdict is given on that.
2. **User verdict on the animatic:** scenes, order, durations, captions and
   in-between beats are settled on it. The scene file records the outcome.
3. **Polish scene by scene,** replacing placeholders with the HD pixel-art
   bots and real motion. First the sprites, the pace and the opening, S0
   and S0a (17), then the user's verdict on those first ~20 s (18, story
   extension 6), which decides how the rest goes on; by that verdict the
   opening is reworked (19: finer canvas, file tree, terminal colours, cast
   entrances, half speed, the new title) and checked again (20, story
   extension 7), then reworked once more (21: banner on top, isometric
   stage, the cast credits on the curtain, one active half at a time) and
   checked again (22, story extension 8), then reworked once more (23:
   the dialogue terminal, chapter-title banner, the film's title opening,
   the nicknames) and checked again (24, story extension 9), then reworked
   once more (25: the real flow, meaningful answers, two terminal fonts,
   the clearer prologue line) and checked again (26, story extension 10);
   then S10 (the climax) and the rest.
   Each polished scene lands in the same film; the film stays complete.
4. **Video settled,** then the GIF is rendered from it (02): the whole
   film, no separate cut (story extension 12).
5. **Last ticket (15),** in the last `implement-story` run (13–15), after
   every other ticket is merged: the refresh commit with real values, a
   re-render and the README GIF commit, all inside the ticket; that run's
   `/review-code` then covers it. A review fix that changes the scene or
   values file re-renders and re-commits the GIF in the same fix commit
   (03, moved from "after close" to the story's last ticket by the user).

**Scenes.** The storyboard's S0–S12 plus **S0a** between the title card and
S1 (story extension, answers 2–3): the curtain has lifted on an empty
stage, the conductor walks on and runs `/setup-project` alone, once for
the repo, not before every story (story extension 10): no
sub-agent works in setup, and each file it writes (`AGENTS.md`,
`docs/agents/*`, `scripts/check`) is carried by the conductor into the
tree (story extension 8, replacing the earlier "each file lights a bot
up"; the cast is introduced on the curtain instead). S1's "zzz → wakes up"
becomes "the main bot looks up, ready", and S1 doesn't type `$ claude` again:
the session started in S0a (story extension 5). The human answers each setup
section the skill really asks in a few meaningful words (story extension
10, replacing the tapped "y"); the repo shows as `how_we_work`. S0a takes 10 s (the GIF
runs the video's durations, story extension 12). Scene numbers are not
renumbered. The storyboard has no S0a frame: the animatic drafts S0a's frame
and caption from this description, in the storyboard's style, and the
animatic verdict settles them. The terminal prompt in every scene is the
bare `$ `, replacing the storyboard's `sfa $` (the old repo; short for the
terminal's columns).

**One stage** (story extension 4). The film is one continuous take on one
set, never cut. A scene is a stretch of time on that stage: its caption
fades or types over the previous one, and the terminal is one shell session
that is cleared after every exchange (story extension 9, see "Dialogue
terminal"; it was "scrolls on and is never cleared"). The conductor stays on stage all film;
sub-agents walk in from the wings when spawned, stay on their dotted line
while they work and walk off when done; files and props stay on the set and
pile up as the story grows; the human is off stage, present only through
the terminal. Every input and output passes through a bot's hands (the
film's concept, story extension 4 addendum): a bot picks it up, carries it,
works on it and hands it on (files, tickets, findings, report cards, and
what the human types, taken from the terminal); nothing appears on the set
or slides in by itself. The camera is fixed on the one set that fits the frame; camera
moves may come later as polish. The film opens on a closed curtain carrying
S0's title; the whole cast, the conductor included, introduces itself in
front of it one by one, full size, each with a card saying who it is and
what its work is, like a classic film's "starring" credits (story
extension 8); the curtain lifts on an empty stage, the conductor walks on,
and `/setup-project` runs in S0a; and it falls again after the
bow at the end (story extension 5). The curtain's title, and the film's
claim, is "How to get your work done with agents" (story extension 7).

**Nicknames** (story extension 9). Each agent has a nickname that keeps
its role in the name, shown on its credit card and its name card with the
one-line role: The Conductor (Main), The Standard Bearer (Standards), The
Spec Keeper (Spec, also the `review-story` reviewer), The Security Sheriff
(Security), The Codesmith (Implementer), The Merge Master (Merger), The
Risk Scouts (the de-risk sub-agents).

**Title opening** (story extension 9). The film opens like a great film:
a dark stage, a short card "gratinierer presents" (R40, a waiver of rule 3
for this one card), then the title "How to get your work done with
agents" fades in large across the closed curtain with a slow light sweep;
then the starring credits.

**Cast on stage** (story extension 7). A sub-agent is on stage only while it
has work: it walks in when the conductor calls it, its name card and a
one-line role shown each time it enters (Main, the conductor, runs the
skills; Standards checks the code against the house rules; Spec checks it
does what was asked; Security is the police bot; Implementer writes the
code, one ticket at a time; Merger brings finished work home), and it walks
off when its work is done. The conductor stays on stage all film, from
the moment it walks on after the curtain lifts (story extension 8).

**One active half** (story extension 8). Things never happen on the stage
and in the terminal at once: at any moment one half is active and the
other is greyed out, at about a third of its brightness. On every switch
the newly active half waits 0.5 s before anything moves in it.

**File tree** (story extension 7). The files on the set are a growing file
tree, drawn like the `tree` command's output, not a shelf of boxes: bots
carry a file to its place in the tree; only the branch being worked on is
open, the rest fold to `…`, so the tree never fills the stage.

**Dialogue terminal** (story extension 9). The terminal reads as a
dialogue: every turn starts with a coloured speaker label, `Claude` or
`You`, so it is always clear what Claude asks and what the human answers.
A skill the human starts shows as a badge (`[ /frame ]`), and Claude
answers naming it and what it does next ("I see you started /frame. I'll
wake up the Spec Keeper."). One exchange at a time: a question and its
answer, or a skill and Claude's reply, stand alone on the screen, and the
terminal clears after each answer. Claude's questions are short and well
formed ("Should I create .gitignore?").

**Real flow** (story extension 10). Every exchange in every scene is one
the skill shown really has, checked against its `SKILL.md`, `AGENTS.md`
and `docs/agents/issue-tracker.md`: only the questions it really asks, in
its order, shortened to fit; nothing invented. The human never answers
with a bare "y": each answer is short but meaningful (it names what the
human decides). The human's lines and Claude's lines are drawn in two
different bitmap faces: Claude keeps Spleen, the human's lines use a
second, clearly different face. A skill badge a bot carries shows the
whole skill name. S0's description reads "A real story run, filmed from
the human's chair: the human decides, the agents build."

**Terminal colours** (story extension 7). One colour per kind of line: the
`$ ` prompt dim grey, the human's typing bright white, the agent's
questions cyan, the human's answers bold green, "wrote …" and file names
yellow, results and verdicts magenta, errors and open findings red. A chip
a bot carries keeps its line's colour.

**File zoom** (story extension 5). Where a file is where the work happens,
it grows out of its line in the file tree into a large overlay over the
tree, the bots still visible above, fills line by line as the bots hand in
their work, and shrinks back into its line at the scene's end. It is an overlay, not a camera
move. Used for `story.md` filling with the grill answers (S3), `review.md`
filling with the plan review (S8), `code-review.md` in the climax (S10: the
journal row, one row per finding as each reviewer hands in a card, a status
flipping from `open` to `resolved` when the fix lands) and the ending's
mirror wink into the README and its GIF. Its content comes from the values
file, like every drawn value.

**Pace** (story extensions 5 and 7). Slow enough to follow every move:
every walk, carry and line of typing at half the speed of ticket 17's
opening, scenes stretched to fit, plus the 0.5 s pause at each switch of
the active half (story extension 8), the film about 8 min, settled at the
video verdict (12); the film may be longer.

**Scene file.** One committed data file is the single source of the film's
structure: an ordered list of scenes, each with an id (`S0`, `S0a`, …), a
video duration, the caption, the cast on stage and the props on the set at
the scene's end, which drawing it uses (animatic or polished drawer), and
which data-file values it shows. The render animates the change from one
scene's end state to the next (walk-ins, walk-offs, props appearing) at the
start of the next scene (story extension 4). Reordering, cutting or
stretching a scene is an edit to this file only. The GIF has no fields of
its own: it runs every scene at its video duration (story extension 12).

**Values data file** (03, approach C). About 20 real values (ticket titles,
per-axis finding counts, review rounds, S0a's setup answers from issue #1,
and the file-zoom content: the grill answers, the plan review's and the
climax's journal and finding rows as short paraphrases)
in one small committed file, each with `source: plan` or `source: logs` and
an `as_of` date. The render never reads `.stories/` logs, and draws from
nothing but the scene and values files; only the scrub check reads git
(the username and owner, see "Scrub check").

**Render command.** One `uv run` command (02): Python, Pillow,
imageio-ffmpeg, versions pinned in the script header and a committed script
lock file that records hashes, installed only from it (`uv run --locked`);
Python pinned to `==3.14.*` (the devcontainer's interpreter), with no
interpreter download (`--no-python-downloads`): a missing 3.14 fails with a
clear message (rules 6 and 8). No system packages, no browser. Source in a top-level `movie/` folder,
starting from the spike's code (render script, sprites, fonts, lock file),
which lives only on the local branch `proto/2-02-rendering-pipeline`, not on
the story branch. Modes:

- full: MP4 1080×1350, h264 yuv420p, 30 fps, animated typing; from 13 on
  also the GIF 540×675 (the native canvas, ×1), 10 fps, one exact palette, no dithering, lines
  appear at once (until then the full render makes the MP4 only, story
  extension 4);
- preview: native 540×675, 10 fps, GIF only;
- scene filter: render only the named scene(s);
- contact sheet: one PNG with one still per scene, in scene-file order.

All modes draw at the native 540×675 canvas (4:5, mobile first; story
extension 2; finer pixel art by story extension 7, replacing 216×270) and
upscale by an integer: ×2 for the video, ×1 for the GIF.

**Look** (01, layout changed by story extension 2). One portrait 4:5
layout for every cut, stacked top to bottom: the caption band (styled as
a book's chapter title, "Chapter 2 · Agreeing on the scope", with a short
phase description that explains itself, story extension 9), the
workshop and the terminal (banner on top by story extension 8), in the
proportions of the first split (26/140/104 of 270), at 540×675 (story
extension 7); larger bitmap fonts keep the caption
and the terminal legible on a phone. This replaces 01's layout A. The stage is a light isometric floor, a
30° grid (mock-up H, story extension 8), not the warm off-white; HD pixel
bots with one silhouette per role: conductor main agent, Standards, Spec
(also the `review-story` reviewer), Security as a police bot, Implementer,
Merger (with the shorter, chunkier heads asked for in 01's verdict).
Sub-agents are half size on dotted lines from the conductor's baton; the
bots are redrawn with more detail for the finer canvas (story extension 7).
The human appears only as the typing in the terminal: no keyboard hands (story extension 4, R23). Spleen bitmap fonts, in larger sizes for the 540×675 canvas; the human's terminal lines in a second bitmap face (story extension 10), vendored under `movie/fonts/` with its licence, and credited next to Spleen wherever Spleen is credited.

**In-between action** (01 addendum). Every phase shows agents working
between milestones: reading files, running checks, weighing a finding,
handing work on. The animatic marks these beats as captioned placeholders;
the verdict on the animatic settles them per phase, and the polish tickets
draw them.

**Recursion and honesty** (03). Scripted beats, real values. S7/S8 values
are real from the first render; S9–S11 start as plan values. Bad news is
shown as it happened. Model badges "Sonnet reviews Opus's code" in S8/S10.

**Scrub check** (03). Before any frame, GIF or MP4 is written, the render
scans every string it will draw, whatever its source (scene file, values
file, storyboard frames, code-held cards such as the end card, the file
card and the mirror-wink README text), and fails, writing nothing, when one
contains a forbidden pattern (rule 4): usernames, emails, the GitHub
owner, account IDs or ARNs, hostnames and URLs, absolute paths, commit
hashes, finding texts, timestamps (rules 3 and 4). Two exact strings are
exempt, both held in the values file and allowed only on the video's end
card (rule 3): the contact address `watchdog@botrefugium.com`, and this
repo's URL, held in the values file (so frames stay
identical), checked at render time to equal the `origin` remote's URL, and
allowed only on the video's end card (rule 3); the owner stays forbidden
everywhere else. Finding rows inside a file-zoom overlay are exempt from
the "finding texts" class (story extension 5): short one-line paraphrases
held in the values file, never verbatim log text; every other class still
applies to them. The presenter name `gratinierer`, held in the values
file, is exempt only on the title opening's presenter card (R40, a waiver
of rule 3, story extension 9); the username stays forbidden everywhere
else. Allowed: skill and file names, shortened ticket titles, `#2`,
model family names, the bare `$ ` prompt. The username and the GitHub owner
are read at render time by the scrub check alone, from `git config
user.name` and the `origin` remote's owner, so they never enter the repo
(the presenter name of R40 aside, held in the values file);
drawing never uses them, so frames stay identical on every machine. Tests
pass a fixture list instead (R11, the user's decision).

**Endings** (03). Video: the bow, the mirror wink (README appears, a file
zoom into its GIF, whose first frame is S0), the curtain falls, and an end
card with "numbers as of <date>",
this repo's URL, the contact address for questions
(`watchdog@botrefugium.com`), the Spleen credit as font, author and licence without a
URL ("Spleen by Frederic Cambus, BSD-2-Clause"), and the note that the last
run's review (tickets 13–15,
the refresh commit included) is the one the movie doesn't show. GIF: the same ending, no card of its own
(story extension 12).

**Outputs.** The GIF is committed (README embed); the MP4 is not committed.
README gains a "How to get your work done with agents" section with the GIF and alt text,
and the Spleen credit; `docs/agents/issue-tracker.md`'s "Story workflow"
links to it.

## Testing Decisions

- **One seam: the render command** (confirmed with the user). Tests run it
  on a scene file and a values file and check only its outputs; nothing
  inside the renderer is tested directly, so scenes can move from animatic
  to polished drawing without touching the tests.
- What the tests check:
  - output dimensions per mode (1080×1350 MP4, 540×675 preview, and from 13
    on the 540×675 GIF);
  - frame count equals the sum of scene durations × fps for the mode;
  - the scene filter renders only the named scenes;
  - the contact sheet holds one tile per scene, in scene-file order;
  - the GIF runs every scene at its video duration (story extension 12);
  - the scrub check fails the render on each forbidden pattern class and
    passes on the allowed ones;
  - a render from the same inputs gives identical frames (reproducibility).
- Tests use small fixture scene files (two or three short scenes) so they
  run in seconds; one test renders the real scene file in preview mode.
- `scripts/check` runs the tests, quiet on success.
- Prior art: none in this repo yet. The 02 spike (`proto/2-02-rendering-pipeline`)
  shows the render and measurement approach.

## Out of Scope

- `/deliver`: it plays no role in the film, not even a closing card (story
  extension 5, the user's verdict).
- Narration, voice-over or music.
- Embedding on the botrefugium.com website; the LinkedIn posting itself.
- Separate scenes for each sub-skill (`grilling`, `decision-form`,
  `address-*` loops).
- Reading live logs at render time, or drawing anything from git.
- A browser or HTML/SVG capture pipeline.
- Committing the MP4.

## Further Notes

Exceptions:

- R40: rule 3, 2026-12-05, the user wants the film to open with "gratinierer presents" and waived rule 3 for that one presenter card
- R41: rule 5, 2026-12-05, ok here

Frame impact carried from the closed uncertainty tickets:

- **01 (look and feel):** In gains "continuous action between the storyboard
  milestones: agents shown working, checking and thinking"; the spec must
  define these in-between beats per phase, and the video length (~2:28) and
  GIF budget are re-checked against them (the 02 spike allows ~3× its S10
  motion within 8 MB).
- **02 (rendering pipeline):** the README GIF becomes a second phase derived
  from the settled video, not a co-equal cut built alongside it; the spec
  orders the work video-first and fixes the GIF's scene cut only after the
  video is settled.
- **03 (recursion scripting):** In gains the post-close refresh commit and
  its extra `/review-code`, and the render-time scrub check.

Other notes:

- The in-between beats per phase are defined on the animatic, not in this
  spec: that is the point of building it first (01's frame impact is met by
  the animatic verdict). Runtimes ~2:38 / ~58 s are re-checked there.
- The scope was written in sfa and still names its README section and
  `issue-tracker.md` link; how_we_work has no `README.md` yet, so the ticket
  that embeds the GIF creates the README with the "How to get your work done with agents"
  section.
- Open choice left by 02: GIF at 10 fps stays unless the animatic shows a
  need for 12.
