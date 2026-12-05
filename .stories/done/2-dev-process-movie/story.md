# 2-dev-process-movie

Authored: 2026-12-04 by claude-opus-5-5

GitHub issue: [#2](https://github.com/gratinierer/how_we_work/issues/2)

**Goal:** an animated movie of our agentic dev process — a detailed video and
a README GIF — so people who hear "agentic development" can see what it is.

## Frame

**Reading:** "Agentic development" is a phrase many people hear but can't
picture. This story produces a short movie showing how this repo actually
builds software, using its own creation as the plot: from the human's point
of view, someone first types `/setup-project`, which lifts the curtain on a
dark workshop and brings the bots to life, then types `/start-story` with the
idea "visualize our dev process", answers the frame and grill questions, gives verdicts and says
"yes" at the doors. Most of the screen time goes to cute bot characters, the
agents and sub-agents, working through `de-risk`, `to-spec`, `to-tickets`,
`review-story`, `implement-story` (one implementer bot per ticket) and the
three parallel `review-code` reviewer bots. Audience: outsiders — README
visitors, LinkedIn, talks, colleagues.

**Touches:**
- FE / BE / infra / data: none
- security: published assets show only scripted or scrubbed text (no
  usernames, emails, account IDs or absolute home paths)
- docs/assets: the video, the GIF, their reproducible source, a README
  section, a link from `issue-tracker.md`

**In:**
- A storyboard of this story's own run through `setup-project → start-story →
  de-risk → to-spec → to-tickets → review-story → implement-story → close`,
  filmed from the human's point of view, with the human at five beats: the
  setup answers, the idea, the frame and grill, a de-risk verdict, and "yes"
  taps
- An opening scene S0a, between the title card and `start-story`:
  `/setup-project` lifts the curtain and its files bring the bots to life
- Bot characters for the agents; parallel sub-agents visibly spawn and
  report back, as the climax
- Real skill names and the real files each step leaves behind
- **Mobile first:** one portrait 4:5 master for every cut, stacked: the
  workshop on top, a caption band in the middle, the terminal below
- **Detailed cut:** a video (MP4, 1080×1350), on-screen captions, no audio
- **README cut:** a looping GIF (648×810), ≤ 60 s, ≤ 8 MB, legible at
  648 px in the README and at full width on a phone
- One reproducible source in the repo that renders both cuts
- A README embed under "How this repo is built" with alt text, plus a link
  from "Story workflow" in `docs/agents/issue-tracker.md`

**Out:**
- `/deliver` (at most a closing title card)
- Narration, voice-over or music
- Embedding on the botrefugium.com website; the LinkedIn posting itself
- Separate scenes for each sub-skill (`grilling`, `decision-form`,
  `address-*` loops)

**Uncertainties:**
- Look and feel — what the human's view looks like (terminal on screen,
  hands, chat) and the bot character design → **mockup** (storyboard stills
  plus a bot character sheet)
- Rendering pipeline — what renders both a video and a ≤ 8 MB GIF
  reproducibly in the devcontainer, where no GIF/video tooling is installed
  yet → **spike**
- The recursion problem — the movie shows `implement-story` and
  `review-code` of this very story, which run while the movie is made:
  script the late scenes from the plan, or render last and replay the real
  logs → **freeform** (a scripting decision, settled with the user on the
  storyboard)

## Clarifications

Framed in-session on 2026-12-04 from the freeform idea:

> I need to visualize our dev process, like we can see in
> docs/agents/issue-tracker.md in an animated gif. the background: many
> people hear "agentic development" but can't imagine, what this exactly is.
> I want to show that. concrete with our skills. the interaction of a human
> starting with /start-story and being involved with the steps but mainly
> the agents and subagents work. It should be like a movie.

**Corrections:** the first draft was accepted with no corrections ("nothing").

**Grill round** (recommendation → answer):

1. Keep `/deliver` Out, at most a closing title card? → **Yes.**
2. Show four human beats (idea, frame+grill, de-risk verdict, "yes" taps),
   with agent scenes dominating? → **Partly:** show it from an ego
   perspective — the human typing — but not completely abstract: the agents
   should be lovely-looking bots working.
3. Show parallel sub-agents literally spawning and reporting back, as the
   climax? → **Yes.**
4. Cap the GIF at ≤ 60 s and ≤ 8 MB? → **Changed:** make a real, detailed
   video (e.g. for LinkedIn) plus a stripped-down GIF for the README. The
   caps apply to the GIF; video and audio-free captions moved In.
5. Embed in `README.md` under "How this repo is built", link from
   `issue-tracker.md`'s "Story workflow"? → **Yes.**
6. Scripted or scrubbed text only, whichever story is used? → **Changed
   scope:** use this story itself, recursively, as the movie's plot.
   Scrubbing still applies. This replaced the "real vs fictional story"
   uncertainty with the recursion-problem one.

**Story extension** (2026-12-04, after de-risk, before `to-spec`):

> /setup-project is the first step to show. it makes the agents alive or -
> it removes the curtain

Grill round (recommendation → answer):

1. Use both images: a stage curtain lifts on a dark, empty workshop with
   switched-off bots; each file `/setup-project` writes (`AGENTS.md`,
   `docs/agents/*`, `scripts/check`) lights a bot up? → **Yes.**
2. A new scene **S0a** between the title card (S0) and `start-story` (S1),
   with no renumbering, so the closed artifacts 01 and 03 keep their
   references; the spec lists the scenes, S0a included? → **Yes.**
3. S1's "zzz → wakes up" becomes "the main bot looks up, ready", since the
   bots come alive in S0a? → **Yes.**
4. The human types `/setup-project` and taps "y" through its sections
   (repo, triage labels, `.gitignore` languages); the files land on the
   workshop side; the repo shows as `how_we_work`, without the owner's
   username? → **Yes.**
5. S0a runs 10 s in the video (total ~2:38) and 3 s in the GIF (total
   ~58 s, within the 60 s cap)? → **Yes.**
6. S0a's text comes from the real run (issue #1), added to the
   hand-scrubbed data file decided in ticket 03? → **Yes.**
7. No new uncertainty ticket: S0a reuses the settled look (01), pipeline
   (02) and scripting (03), so the story goes straight to `to-spec`?
   → **Yes.**

**Story extension 2: mobile first** (2026-12-04, after the first reviews,
before implementation):

> as i also want to launch the movie on mobile: shouldn't we render it with
> horizontal split, robots up, shell down with a mobile first optimized
> resolution?

Grill rounds (recommendation → answer):

1. One portrait master for every cut (video, README GIF, talks), replacing
   01's layout A, rather than a second layout beside it? → **Yes.**
2. Aspect 4:5 (shows uncropped in the LinkedIn feed, sane height in a
   README) rather than 9:16? → **Yes.**
3. Captions in a band between the workshop and the terminal, clear of the
   players' bottom overlays? → **Yes.**
4. Native canvas 216×270, integer-upscaled: video ×5 (1080×1350), GIF ×3
   (648×810, fits the README column), preview 216×270; sprites keep their
   cell sizes; ~43 terminal columns? → **Yes.**
5. Starting split top to bottom: workshop 140 px, caption band 26 px (two
   lines of ~36 characters), terminal 104 px (13 lines); the 06 verdict may
   retune it? → **Yes.**
6. GIF caps stay ≤ 60 s and ≤ 8 MB; "legible" means at 648 px in the README
   and at full width on a phone? → **Yes.**
7. Closed artifacts 01 and 02 stay as history; the animatic re-lays each
   landscape storyboard frame (right half, the workshop, on top; left half,
   the terminal, below)? → **Yes.**
8. Record it as a story extension, update spec, tickets 04, 07, 13 and issue
   #2, then re-review the story? → **Yes.**

**Story extension 3: contact address** (2026-12-04, before implementation):

> add watchdog@botrefugium.com as contanct for any questions in the end

Confirmed by the user, including the change to rule 3: the video's end card
shows `watchdog@botrefugium.com` as the contact for questions. Rule 3 of
`SECURITY_RULES.md` now allows exactly that address on the end card and in
the values file that feeds it; the scrub check exempts it there and nowhere
else. Not on the GIF or in the README.

**Story extension 4: one stage, a real movie** (2026-12-04, the user's first
verdict on the animatic of ticket 04):

> we never shoud hard switch from scene to scene, we have one stage, and
> everything has to feel like a realy movie - forget that it will become a
> git later, first we need a great movie, with bots entering and leaving
> the stage,

Grill round (recommendation → answer):

1. One continuous take: one stage on screen all film, no frame ever cuts; a
   scene is a stretch of time on that stage, its caption fades or types over
   the last one, and the terminal is one scrolling shell session, never
   cleared? → **Yes.**
2. The conductor stays on stage all film; sub-agents walk in from the wings
   when spawned, stay on their dotted line while working and walk off when
   done; files and props stay on the set and pile up; the human is off
   stage, present only through the terminal? → **Yes.**
3. A fixed camera on one set that fits the 216×270 frame, no pans or
   zooms for now; camera moves may come later as polish? → **Yes.**
4. Each scene in the scene file states who is on stage and which props
   are on the set at its end; the render animates the change (walk-ins,
   walk-offs, props appearing) at the start of the next scene, so
   reordering stays a one-line edit? → **Yes.**
5. The README GIF waits: GIF durations and GIF captions leave the scene
   file and the full render makes the MP4 only, until the video is settled
   (12) and 13 derives the GIF; the `--preview` GIF stays as a quick-look
   tool? → **Yes.**
6. A new ticket 16 reworks the animatic into this continuous stage, still
   with placeholder boxes; 06 stays open for the full verdict (order,
   durations, captions, which scenes stay, S0a) on its render, and 07–11
   wait for it? → **Yes.**

Addendum, same day:

> not to forget: the input/output really has to pass the bots "hands", so
> it feels like the are working on that. if seen it partially in scene
> 1:05, just to be sure that is the concept of the film

Confirmed as the film's concept (1:05 is the end of S4, where the de-risk
sub-agents carry their answers back): every input and output passes through
a bot's hands. A bot picks it up, carries it, works on it and hands it on:
files, tickets, findings, report cards, and what the human types, which a
bot takes from the terminal. Nothing appears on the set or slides in by
itself.

**Story extension 5: the animatic verdict** (2026-12-04, the user's verdict on
ticket 16's continuous-stage animatic, closing 06):

> better! look at 2:08, in this phases something happens, but we don't see
> what. we just see many file, but not the content. i would like to have a
> overlay ober the file-rectangles, where the content of the code-review.md
> is growing in this phase, it should look like we are zooming into
> code-review.md and see it filling.

Grill round (recommendation → answer):

1. In S10, `code-review.md` grows out of its shelf box into a large overlay
   over the shelf, the bots still visible above; its table fills row by row
   as each reviewer hands in a card (journal row, one row per finding, a
   status flipping from `open` to `resolved` when the fix lands), and it
   shrinks back at the scene's end. The camera stays fixed; the overlay only
   looks like a zoom? → **Yes.**
2. The rows show short one-line paraphrases held in the values file (such as
   `C1 standards open: crash when every scene is dropped`); the scrub check
   allows finding rows from the values file inside the overlay only;
   verbatim log text stays forbidden and the other classes still apply?
   → **Yes (b).**
3. The same file zoom for `story.md` filling with the grill answers (S3),
   `review.md` filling with the plan review (S8), and the ending's mirror
   wink into the README and its GIF? → **Yes.**
4. Built in 07 with S10, then used by 09 (S3), 10 (S8) and 11 (the ending);
   no new animatic round first? → **Yes.**
5. The rest of the verdict:
   - a) Open on an empty dark stage, the crew walking in during S0?
     → **"i need a curtian in end and beginning"**: the film opens on a
     closed curtain (S0's title on it), `/setup-project` lifts it in S0a,
     and the curtain falls again after the bow at the end.
   - b) S1's repeated `$ claude` goes? → **Yes.**
   - c) The S10 report cards stay; S12's bow and the `/deliver` card stay?
     → **"why /deliver? teh deliver skill should not play a role here"**:
     `/deliver` leaves the film entirely, no card and no mention; the
     report cards and the bow stay.
   - d) Order, durations and captions stay (~2:38)? → **"slower, it's hard
     to follow, the film can be longer without a problem."**: order and
     captions stay; every scene slows down so each move can be followed,
     about 1.5× as a start (~4 min), settled at the video verdict (12).
   - e) The `~ beat ~` labels become drawn in-between actions in polish?
     → **Yes.**

**Story extension 6: an opening checkpoint** (2026-12-04, before the
polish run):

> what about: render first 20 seconds, then recheck with me and decide, how
> to go on?

Grill round (recommendation → answer):

1. A new first polish ticket, 17: the bot sprites for every role with hands
   that hold and carry, the slower pace for the whole scene file, S0 on the
   closed curtain and S0a lifting it; the rest still renders as the
   animatic; 08 merges into it, 07 keeps S10 and the file zoom, 09 loses S0?
   → **Yes.**
2. A human checkpoint, 18: the user watches the first ~20 s and decides how
   to go on (look, pace, curtain, and whether the rest is polished in one go
   or with another checkpoint); 07, 09, 10 and 11 wait for it? → **Yes.**
3. After a short story review, an `/implement-story` run builds only 17,
   reviews it and stops at 18, with the opening rendered for the user?
   → **Yes.**

**Story extension 7: the opening verdict** (2026-12-05, the user's verdict on
ticket 17's polished opening, closing 18):

> some points:
> * we have to intoduce each agent
> * everything moves much to fast, have the speed
> * terminal needs more colour, especially question-answer
> * the resoution is to low, too "pixely"
> * the files must be redered as a tree (maybe not all files are show at each moment)
> * "how this repo is built" is a bad claim "how gte your work done with agent" or so

Grill round (recommendation → answer):

1. Each bot gets a name card and a one-line role as it wakes in S0a? →
   **"not all agents on the stage each time, they leave the stage, if no
   work is todo for an agent and come back (with name shown), when
   requested by the orchestrator"**: a sub-agent is on stage only while it
   has work; it leaves when idle and walks back in when the orchestrator
   calls it, its name card and one-line role shown each time it enters.
   The conductor stays on stage all film.
2. Everything at half speed (walks, carries, typing), scenes stretched to
   fit, the film about 7–8 min? → **Yes.**
3. Terminal colours: `$ ` prompt dim grey, the human's typing bright white,
   the agent's questions cyan, the human's answers bold green, "wrote …"
   and file names yellow, results and verdicts magenta, errors and open
   findings red; the carried chips keep their line's colour? → **Yes.**
4. Resolution: finer pixel art, drawn at 540×675 and scaled ×2 to
   1080×1350, bots redrawn with more detail, larger bitmap fonts?
   → **Yes (a).**
5. The shelf becomes a growing file tree like `tree`'s output; bots carry a
   file to its place in it; only the branch being worked on is open, the
   rest fold to `…`; the file zoom grows out of a file's tree line?
   → **Yes.**
6. The title becomes "How to get your work done with agents", on the curtain and as the
   README section heading? → **Yes.**
7. Ticket 19 reworks the opening with all of the above, then another opening
   checkpoint (20) before S10 and the rest? → **Yes.**

**Story extension 8: the second opening verdict** (2026-12-05, the user's
verdict on ticket 19's reworked opening, closing 20):

> improve
> * we have the stage up, the banner in the middle und the terminal bottom, put banner to top, and make backgoundcolour different on stage mybe let it look little technical. make some propostions in artifact
> * we have to inroduce the agents on the curtain, every agents itroduces it self: who am I? whats my work? like the classic starring in old movies. the stage is empty, when curtain goes up
> * it is hard to concetrate, when thigs happen in terminal and on stage, we have to "grey" out the incactive part. never simultanious things happen, it's always in one of them. if terminal or stage gets active, delay 0,5 sec, before action starts

Grill round (recommendation → answer):

1. Which technical stage background, from nine mock-ups (blueprint,
   control room, graph paper, circuit board, oscilloscope, server rack,
   isometric floor, registration marks, night shift)? → **"let's try it
   with h"**: the isometric floor, a light floor with a 30° grid (H).
2. The whole cast, the conductor included, introduces itself on the
   closed curtain before it lifts, one card each, full size: who it is
   and what its work is, like a classic film's "starring" credits; the
   stage is empty when the curtain goes up and the conductor walks on
   after? → **Yes to all.**
3. Only one half is active at a time: the inactive half (stage or
   terminal) is greyed out at about a third of its brightness; on each
   switch the newly active half waits 0.5 s before anything moves; the
   film grows by roughly 15–20 s? → **Yes.**
4. Ticket 21 reworks the opening with all of the above, then another
   opening checkpoint (22) before S10 and the rest? → recorded as the
   same path as extension 7's, by the user's go-ahead to "try it".

**Story extension 9: the third opening verdict** (2026-12-05, the user's
verdict on ticket 21's reworked opening, closing 22):

> we have to improve the terminal: it has to be more dialogue looking: it must bet clear, what claude asks and what te human answers. skills muss be distiguished, so claude can say: "i see you started the skill. i will wakeup the agent". and always one ointerction after the other in the terminal. always clear the terminal after every answer. the questions must be shorts but well formulated: "e.g. should I create .gitignore?"

> leave the most top badge, it has to be selfexplaining. show the title more like a great movie in the beginng. give the agents cooler but meanigful nicknames

Grill round (recommendation → answer):

1. Who speaks: each turn starts with a coloured speaker label, `Claude`
   and `You`, like a script? → **Yes (speaker labels).**
2. A skill the human starts shows as a badge (`[ /frame ]`), and Claude
   answers naming it and what it does next ("I see you started /frame.
   I'll wake up the Spec Keeper.")? → **Yes (badge and reply).**
3. One exchange per screen: a question and its answer, or a skill and
   Claude's reply, stand alone, and the terminal clears after each answer,
   replacing "never cleared"? → **Yes.** Questions are short and well
   formed ("Should I create .gitignore?").
4. The top banner: drop it, or keep it self-explaining? → **"2 + give it
   look like a chapter title in a book with a short meaningful pase
   description"**: kept, styled as a book's chapter title with a short
   phase description that explains itself.
5. Nicknames that keep the role in the name? → **"spec is just to lame,
   maybe 'The Specauthor' or something like that, keep the mening in the
   name"**, then the set: The Conductor (Main), The Standard Bearer
   (Standards), The Spec Keeper (Spec), The Security Sheriff (Security),
   The Codesmith (Implementer), The Merge Master (Merger), The Risk Scouts
   (the de-risk sub-agents). **Yes.**
6. The title like a great film: a dark stage, a short "presents" card,
   then the title fades in large across the curtain with a slow light
   sweep, then the starring credits? → **"1 is fine, but not claude
   presents, but gratinierer presents"**.
7. "gratinierer presents" breaks SECURITY_RULES.md rule 3 (no usernames or
   GitHub owner names in published videos and GIFs): a studio name, a
   waiver, or no presenter card? → **Waive rule 3 for it** (R40): this one
   name, on the presenter card only.
8. Is that the whole verdict? → **Yes, record it.** The length (9:08),
   the greying and the credits stay as they are; ticket 23 reworks the
   opening, 24 is the next checkpoint.

**Story extension 10: the fourth opening verdict** (2026-12-05, the user's
verdict on ticket 23's reworked opening, closing 24):

> looks fine now, but there are some little issues i the flow:
> * the skill never asks, if 5 roles should be used
> * the main agtent takes "/setup-proje" not "/setup-project"
> * setup-project is not necessary before any story, but once
> * check the real flow in the skills and the Agents.MD and issu_tracker.md don't invent anything. there is no need for it
> * who types, and who does the work can be misunderstood. make this clearer
> * the human should not answer  with yes, let the human give short but meaningful answers
> * also in the terminal: use another font for human and claude

Grill round (recommendation → answer):

1. Two fonts: Claude keeps Spleen, the human gets a second, clearly
   different bitmap face, vendored with its licence like Spleen? →
   **Yes (two bitmap faces).**
2. The Prologue line "who types, and who does the work": which wording? →
   **"A real story run, filmed from the human's chair: the human decides,
   the agents build."**
3. How far the "real flow only" rule reaches: every scene's exchanges
   checked against the skills' `SKILL.md`, `AGENTS.md` and
   `docs/agents/issue-tracker.md`, only questions a skill really asks, in
   its order, shortened, nothing invented? → **Every scene.**
4. How to go on: ticket 25 reworks the flow, 26 is a fifth opening
   checkpoint, and S10 and the rest wait for it? → **Yes (rework, then
   checkpoint).** The dialogue terminal, chapter banner, title opening and
   nicknames stand ("looks fine now").

**Story extension 11: the fifth opening verdict** (2026-12-05, the user's
verdict on ticket 25's reworked flow, closing 26):

> opening is fine

No changes: the real-flow exchanges, the human's answers, the two terminal
fonts and the carried badge stand. The polish goes on with S10 (07) and
the rest (09, 10, 11), as spec "Order of work" step 3 says.

**Story extension 12: the full-length GIF** (2026-12-05, after the video
verdict 12, before 13):

> drop the specs limit, we try it with the full size gif

The README GIF is no longer a stripped-down cut: it is the whole settled
film, every scene at its video duration, nothing dropped, at the native
540×675 and 10 fps, lines appearing at once. The 60 s and 8 MB caps go
(they were this story's choice, not a GitHub limit; ~14 MB expected at
02's ~23 KB/s). The GIF ends like the video, with the curtain's end card;
the GIF-only file card "Made the way it shows." is dropped. The
user's answers on the resolution and the ending, asked in this session.

