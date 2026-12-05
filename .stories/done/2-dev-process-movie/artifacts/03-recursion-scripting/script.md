# Script: the late scenes S7–S11 and the recursion

Freeform artifact for ticket 03. It builds on the storyboard from 01
(`../01-look-and-feel-mockup/storyboard.md`, layout A: terminal left, bot
workshop right) and keeps its scene numbers, runtimes and cut table.

The problem: S7 `to-tickets`, S8 `review-story`, S9 `implement-story`, S10
`review-code` (the climax) and S11 close show this story's own work. That
work happens while the movie is being built, so the movie's source is
written before its last scenes have happened.

## What the real files hold

The late scenes could only take real content from these places, as the
skills write them today (checked against story 23 in `.stories/done/`):

| Scene | Real source | What is in it |
|---|---|---|
| S7 | `issues/NN-*.md` (tickets without a `Type:` line) | the `# NN — Title` heading and the `Blocked by:` line |
| S8 | `review.md`, review journal | one row per pass; `Kind` = `review` or `walkthrough`; `Findings` such as `6 new` or `0 new, 0 resolved, 0 still open`; `By` names the reviewer model and the author model |
| S9 | `implementation.md` | **only** `- <ISO date> run started at <sha>` lines, one per run (story 23's has one line). The per-ticket record is in git: each ticket commit's body carries `Issue NN of story 2` and a `Seams:` line  |
| S10 | `code-review.md`, review journal | `check` rows (`green`), `code-review` rows (`Findings` such as `4 new: 1 standards, 3 spec, 0 security`; `Reviewed` as `01 @ <sha>..<sha>`), `walkthrough` rows (`2 resolved, 2 still open`); `By` names reviewer and author models |
| S11 | `issues/done/`, `.stories/done/` | which tickets moved; whether the story moved |

So the real material is mostly **counts, ticket titles and model names**.
`implementation.md` is thin on purpose; S9's real content is the git log.
The findings' `Description` texts are long, quote paths and sometimes the
repo owner, and do not fit 40 columns. No approach should put them on screen
verbatim.

The order in which these values come into existence matters:

- **S7 and S8 are history** by the time any movie code is written:
  `to-tickets` and `review-story` run before `implement-story`, and the
  implementation gate requires a current `review.md` with no `open` finding.
- **S9, S10 and S11 happen during and after** the `implement-story` run that
  builds the movie. `review-code` runs in step 9 of that run, after every
  ticket has merged, and reviews the movie's own source, including the scene
  that shows the review. Closing (step 10) follows immediately.

## 1. The three approaches

### (A) Script from the plan

Write S7–S11 from `spec.md` and the tickets. Ticket titles are real, since
they exist before implementation. Finding counts, rounds and outcomes are
made up but plausible ("2 findings, fixed").

- **Cost:** lowest. No parser, no data file, no step after close.
- **Honesty:** S7 is honest. S8 can be honest because it is already history,
  but only if someone copies the numbers in by hand, which makes it (C).
  S9–S11 are dramatised: the movie claims a review result that may not match
  `code-review.md` (story 23's real first round found 4, not 2). For a film
  whose pitch is "this is how this repo actually builds software", a wrong
  count is a small lie that anyone who opens `code-review.md` can catch.
- **Build order:** none. Render inside the ticket that builds the movie; the
  README embed lands in the same reviewed commit range.
- **Reproducible:** fully. A re-render after close gives the same movie.

### (B) Render last, replay the real logs

The movie source parses `review.md`, `code-review.md`, `implementation.md`,
the ticket files and the git log at render time, and the render runs as the
very last step, after close.

- **Cost:** highest. It needs a markdown-table parser, git-log reading,
  shortening of long titles to 40 columns, and an automatic scrubber that is
  trusted to catch everything, because nobody reviews the text before it is
  rendered. The scenes must also handle outcomes the script didn't plan,
  such as a stopped ticket, a resumed run or findings left for the user.
- **Honesty:** highest in principle: every number is the log's.
- **Build order:** the final render and the README GIF commit come **after**
  the story's own `review-code` and after the issues move to `done/`. That
  commit touches files outside `.stories/` and `docs/`, so under "Closing an
  issue or story" it needs another `code-review` row. That row is then
  missing from the movie, and so are its findings, if any.
- **Reproducible:** no, unless pinned. The logs keep changing: a later
  walkthrough row changes the counts, and moving the story to `.stories/done/`
  changes every path the parser reads. A re-render after close produces a
  different movie unless the render reads the logs at a fixed commit
  (`git show <sha>:<path>`), which adds more machinery.

### (C) Mix: scripted beats, real values from a small data file

The beats, bot actions, wording and timing are scripted (as in A). The
numbers, ticket titles and model names that differ from run to run come from
**one small, hand-written data file** next to the movie source, which the
render reads. Its format follows the pipeline chosen in ticket 02. It holds
values only, already shortened and scrubbed, and a `source: plan | logs`
marker with an `as_of` date.

- **Cost:** low to medium. A data file of about 20 values, one render-time
  guard (section 3), and one short refresh step after close.
- **Honesty:** S7 and S8 are real from the first render. S9–S11 start with
  plan values (`source: plan`) and become real at the refresh. Each value on
  screen comes from a named field in a named file (table in section 2).
  What stays scripted is the staging, not the facts.
- **Build order:**
  1. The `implement-story` ticket(s) build the source and fill the data file:
     S7/S8 from the real `issues/` and `review.md`, S9–S11 from the plan
     (every ticket merged, a plausible review). They render both cuts and
     add the README embed. Everything is in `review-code`'s range.
  2. `review-code` (step 9) reviews it, and its three reviewers read the
     scene that shows them. Issues close (step 10).
  3. **Refresh:** one commit after close copies the real values from
     `implementation.md`, the git log, `code-review.md` and `issues/done/`
     into the data file, sets `source: logs` and `as_of`, and re-renders
     both cuts. The diff is ~20 values, easy to check by eye for scrubbing.
     The gate this commit faces is an open choice (section 5).
- **Reproducible:** yes. The render reads only the committed data file, never
  the live logs, so a re-render after close, or a year later, gives the same
  movie. Later rows in `code-review.md` do not change it. Only a deliberate
  edit to the data file does.

### Side by side

| | (A) plan | (B) replay logs | (C) data file |
|---|---|---|---|
| Cost | lowest | highest (parser, auto-scrubber, unplanned outcomes) | low–medium (≈20 values, a guard, one refresh) |
| "Is this what really happened?" | S7 yes, S8 if copied, S9–S11 no | yes, every number | yes after refresh; staging scripted |
| Build order | render inside the ticket | render after close; the asset commit sits outside its own review | render inside the ticket, refresh after close |
| Re-render after close | same movie | different movie unless pinned to a sha | same movie |
| Scrubbing | scripted text only | automatic, unreviewed | by hand in a small diff, plus a guard |
| Risk of leaking real text | none | highest | low |

## 2. Recommendation: (C), and the S7–S11 script

**Recommend (C).** It is the only option that is both true and reproducible.
It keeps the frame's promise ("real skill names and the real files each step
leaves behind") down to the numbers, and it keeps the public asset's text
small enough for a human to check. (B)'s extra honesty over (C) covers only
the wording, which (C) takes from the skills anyway. (B) pays for it with a
parser, a blind scrubber and a movie that changes after release.

### The data file (fields)

Names are illustrative; ticket 02's pipeline picks the format.

```
source: plan | logs        as_of: <date>
tickets:      [{n, title, blocked_by}]     # title ≤ 22 cols, hand-shortened
story_review: {rounds, first_new, final_open, reviewer, author}
implement:    {runs, merged: [n], stopped: [n]}
code_review:  {check, rounds, first_new: {standards, spec, security},
               auto_resolved, final_open, reviewer, author}
close:        {done: [n], story_done}
```

Each value's real source:

| Field | File | Where in it |
|---|---|---|
| `tickets[].n`, `.title` | `issues/NN-*.md` (no `Type:` line) | file number; `# NN — Title` heading, shortened by hand |
| `tickets[].blocked_by` | same | `Blocked by:` line |
| `story_review.rounds` | `review.md` | count of journal rows with `Kind` = `review` |
| `story_review.first_new` | `review.md` | first `review` row, `Findings` (`N new`) |
| `story_review.final_open` | `review.md` | last `review` row, `Findings` (`… N still open`) |
| `story_review.reviewer` / `.author` | `review.md` | `By` of the last `review` row, as a short model name (e.g. "Sonnet", "Opus") |
| `implement.runs` | `implementation.md` | count of `- <date> run started at <sha>` lines |
| `implement.merged` | git log | ticket commits whose body has `Issue NN of story 2`, in merge order  |
| `implement.stopped` | `issues/` after the run | tickets that stayed open, if any |
| `code_review.check` | `code-review.md` | first `check` row, `Notes` (`green`) |
| `code_review.rounds` | `code-review.md` | count of `code-review` rows from this run |
| `code_review.first_new.*` | `code-review.md` | first `code-review` row, `Findings` (`N new: a standards, b spec, c security`) |
| `code_review.auto_resolved` | `code-review.md` | sum of `N resolved` over the `walkthrough` rows |
| `code_review.final_open` | `code-review.md` | findings table: rows with status `open` |
| `code_review.reviewer` / `.author` | `code-review.md` | `By` of the first `code-review` row (`<reviewer> (dispatched; code by <author>)`) |
| `close.done` | `issues/done/` | ticket numbers moved there |
| `close.story_done` | `.stories/done/2-dev-process-movie/`  | exists or not |

Everything else on screen is scripted: the prompts (taken from the skills'
own end lines, shortened), the bots' actions, the captions and the timing.

Notation below: terminal lines are fixed-width, ≤ 40 columns, with `{field}`
where the data file fills in a value; `>` is the human typing. Runtimes
are the storyboard's (video / GIF).

### S7. to-tickets (10 s / 4 s, the GIF folds S6 in)

Terminal:

```
to-spec is done. Next would be
/to-tickets. Shall we continue now?
> y
to-tickets: {tickets.count} tickets
 {n} {title}
 {n} {title}
     Blocked by: {blocked_by}
 {n} {title}
```

Bots: the conductor holds up the `spec.md` card and cuts it with scissors
into ticket cards, one per `tickets[]` entry. The cards line up, and dotted
arrows join each card to the cards in its `blocked_by`. Each lands in the
folder as `## issues/{n}-….md`.

- Caption, GIF: "Spec, then tickets." Video: "`to-tickets` cuts the spec
  into tickets with their blockers."
- Real: `tickets[]` (count, numbers, titles, blockers) from `issues/NN-*.md`.
  Scripted: the prompt text (to-spec's end line, shortened), scissors.
- GIF: shows at most three ticket lines. With more tickets, the last line
  reads ` … +{k} more`.

### S8. review-story (12 s / 4 s)

Terminal:

```
The tickets are published. Next
would be a review:
 a) /review-story 2 auto 3
 b) /review-story 2
> a
round 1: {first_new} findings
auto fixes, round {rounds}:
 {final_open} open. Plan is clean.
```

Bots: the conductor spawns one fresh Spec bot (it doubles as the
`review-story` reviewer, per 01) on a dotted line. Its badge shows
`{story_review.reviewer}`, not the conductor's model. It runs a magnifier
over the spec and ticket cards and hands back `{first_new}` finding slips.
The conductor fixes them and stamps each "fixed". The reviewer looks again,
`{rounds}` times in fast-forward, and gives a thumbs-up. A `## review.md`
card lands.

- Caption, GIF: "A fresh bot checks the plan." Video: "A fresh reviewer
  bot checks the plan before any code: `{rounds}` rounds."
- Real: `story_review.*` from `review.md`. Scripted: the a/b wording,
  shortened from to-tickets' end line, and the human's "a" (it could also
  have been "b"; S8 is history by then, so the data file can record which).
- If `final_open` > 0, the last line reads ` {final_open} wait for you.` and
  stays honest. The implementation gate would then have stopped, so this is
  unlikely.

### S9. implement-story (18 s / 7 s)

Terminal:

```
> /implement-story 2
gate: review current, 0 open
run log: implementation.md
 {n} {title}  merged
 {n} {title}  implementing
 {n} {title}  waiting
```

Then a fast-forward: every line in `implement.merged` reads `merged`, and
any line in `implement.stopped` reads `stopped`.

Bots: an `## implementation.md` card lands **first**, because the run log is
written at the start of the run, before any ticket. Then the conveyor runs
one ticket at a time: the conductor spawns an Implementer (hard hat, wrench)
into its own worktree box. It works with a small red/green lamp (`tdd`), and a
`scripts/check` lamp turns green. The Merger funnels the branch back into
the main line and the worktree box disappears. Then the next ticket. The video
shows one full loop and fast-forwards the rest; the GIF shows one loop.

- Caption, GIF: "One implementer per ticket, in turn." Video:
  "`implement-story`: one implementer bot per ticket, in turn."
- Real: the ticket order and outcome from the git log (`implement.merged`,
  `implement.stopped`), the titles from `tickets[]`. If `implement.runs` > 1,
  the second `implementation.md` line flashes a "resumed" stamp. Scripted:
  the lamps, the conveyor, the gate line.
- Plan values before the refresh: every ticket merged, in ticket order.

### S10. review-code, the climax (22 s / 11 s)

Terminal:

```
review-code base..HEAD auto 6
scripts/check ............ green
three reviewers, in parallel:
 Standards   Spec   Security
    {s}       {p}      {x}
auto fixes: {auto_resolved} resolved
round {rounds}: 0 new. Clean.
```

(`{s}`, `{p}`, `{x}` are `code_review.first_new.standards/spec/security`.)

Bots, in the storyboard's four beats:

1. **Spawn (3 s):** three half-size reviewers drop on dotted lines from the
   conductor's baton, all at once: Standards (spirit level, ruler), Spec
   (checklist scroll), Security (police cap, whistle). Their badges show
   `{code_review.reviewer}`, and the code's badge shows
   `{code_review.author}`: a different model reviews the code.
2. **Read (6 s):** all three read one long diff strip. In the video only,
   the strip scrolls past a tiny thumbnail of this very scene: they are
   reviewing the movie that shows them (see section 4).
3. **Report (6 s):** report cards fly back to the conductor showing `{s}`,
   `{p}` and `{x}`. The conductor fixes them unattended (the `auto`
   walkthrough) and stamps `{auto_resolved}` cards "resolved".
4. **Table (7 s):** the terminal table above fills in. If `{rounds}` > 1,
   the reviewers re-spawn briefly for the fix commits and return blank
   cards. A `## code-review.md` card lands.

- Caption, GIF: "Three reviewers at once." Video: "The climax: three
  reviewers at once: standards, spec, security."
- Real: `code_review.*` from `code-review.md` (check row, first
  `code-review` row's per-axis counts, walkthrough rows, the findings
  table's `open` rows, `By`). Scripted: the base..HEAD wording (shas never
  shown), the thumbnail, the motion.
- If `final_open` > 0 (a finding waited for the human), the last line reads
  `{final_open} need you.` and S11 gains one more "yes" tap. That is still one
  of the frame's four kinds of human move.
- Plan values before the refresh: `0 / 1 / 0`, `1 resolved`, `2` rounds.
  They are marked `source: plan` and are never published as final (section 5,
  choice 1).

### S11. close (8 s / 3 s)

Terminal:

```
review-code stopped clean.
Closed: {close.done}
Move story 2 to .stories/done/?
> y
```

Bots: the conductor carries the ticket cards from `issues/` to
`issues/done/`, then picks up the whole `2-dev-process-movie/` folder and
walks it to `.stories/done/`.

- Caption, GIF: "Done: everything moves to done/." (5 words) Video:
  "Close: tickets and story move to `done/`."
- Real: `close.done` from `issues/done/`, and `close.story_done`. If the
  story isn't moved, the last two lines are dropped. Scripted: the prompt
  wording (implement-story step 10's offer, shortened). No push, PR or
  `gh issue close` is shown. Each of those keeps its own ask outside the film.

### Column check

All terminal lines above are ≤ 40 columns with values of these widths:
`{n}` 2, `{title}` ≤ 22, counts ≤ 2 digits. The data file holds titles
already shortened, so the render never wraps or truncates on its own.

## 3. Scrubbing rules

What reaches the screen is the scripted text plus the data file's values.
Nothing is read from the logs at render time.

**Never on screen:**

- usernames, git user names, human names, emails, and the commit trailers
  that carry them (`Co-Authored-By`, `Assisted-by`), so trailers are never shown;
- the GitHub repo owner. `story.md`'s issue link names the owner, so the
  movie writes only `#2` and never the URL;
- account IDs and ARNs (12-digit numbers, `arn:`). This story touches no
  infra, but the same rule `/deploy-on-aws` masks by;
- absolute paths (`/home/…`, `/workspaces/…`, `~`). Only repo-relative
  paths (`.stories/…`, `issues/done/`);
- commit shas, short or long. Ranges read `base..HEAD`. A sha on screen tells
  an outsider nothing;
- finding `Description` and `Comments` text. Only counts and axes are shown;
- timestamps from journal rows. At most `as_of` as a date, video only.

**Allowed:**

- skill names, file names, ticket titles (hand-shortened), the story
  number `2`, and model family names ("Opus", "Sonnet"), which are public
  product names and show the "a different model reviews" point;
- the repo name: the storyboard's bare `sfa $` prompt stays. The GitHub
  repo name only ever appears paired with the owner, so it is not used
  (section 5, choice 3).

**Where the scrub happens: two layers.**

1. **By hand, in the data file.** Whoever fills or refreshes it copies only
   the fields in section 2, shortened. The refresh diff is ~20 values and
   is reviewed like any commit. This is the real scrub.
2. **A render-time guard**, as a check rather than a filter. Before writing
   frames, the render scans every on-screen string, scripted and data,
   for: `@` followed by a domain, `/home/`, `/workspaces/`, `~/`, 12-digit
   runs, `arn:`, hex runs of 7–40 characters with at least one digit and one
   letter, `github.com/`, and the git user name read from `git config
   user.name` at render time, so the name never has to be written in the repo.
   A hit **fails the render** with the string and scene. It never rewrites
   silently, because a silent rewrite would hide a leak in the source.

## 4. The ending wink

The storyboard's S12 already has the skill chain, the bots taking a bow,
and (video only) the `/deliver` line, and the GIF's last frame must match S0
for a seamless loop. Three options for the wink, which can be combined:

1. **The mirror.** After the bow, the terminal shows `README.md` scrolling
   to "How this repo is built". The embedded GIF's slot fills in, the camera
   zooms into it, and the frame inside is S0's title card. The zoom ends on
   S0, which is the GIF's seamless loop point. Caption, GIF: "You're watching
   its result." Video: "This movie is the story it shows. It's in the README
   you are reading."
2. **The last file card.** The workshop folder fills with one more card,
   the GIF itself under its real file name (the spec picks it), after
   `code-review.md`. The conductor files it with the others, and the end card reads "Made the way it shows."
   (GIF, 5 words). The quietest option, and it works in a still.
3. **The reviewers reviewed themselves.** A reprise of S10's beat 2: the three
   reviewers hold up their report card, and on it is a thumbnail of S10.
   Caption: "They reviewed this scene too." (video; GIF: "Reviewed by its
   own cast."). This is literally true: the movie's source is in
   `review-code`'s range in step 9.

Recommendation: **2 in the GIF** (cheap, legible at 800 px, no extra
seconds) and **1 in the video** (the payoff is worth ~4 s there). Option 3
is already seeded by the thumbnail in S10 beat 2, so it needs no extra scene.

## 5. Open choices for the user

1. **Approach:** (C) as recommended, or (A), or (B).
2. **The refresh commit's gate (C only).** The refresh comes after close and
   changes the data file and the rendered assets. Pick one:
   a) run one more `/review-code` on that commit. Its row is the one review
      the movie does not show, which the end card could own up to;
   b) keep the data file and the rendered assets under `docs/`, so by the
      letter of "Closing an issue or story" (files outside `.stories/` and
      `docs/`) no further review is owed. Where the source lives is the
      spec's decision, informed by ticket 02;
   c) skip the refresh: publish the plan values, with a video end-card note
      "late scenes scripted from the plan", which is honest (A) for S9–S11.
3. **Repo name on screen:** keep the bare `sfa $` prompt (recommended), or
   show the GitHub repo name too, with or without its owner.
4. **Model names:** show "Sonnet reviews Opus's code" badges in S8/S10
   (recommended: it makes the independence rule visible), or only "a
   different model".
5. **Bad news on screen:** if a ticket stops or a finding waits for the
   human, show it as it was (recommended, consistent with (C)'s honesty), or
   re-run until clean before the refresh.
6. **The wink:** option 2 in the GIF and 1 in the video (recommended), or
   another mix of 1, 2 and 3, or none.
7. **`as_of` date on screen:** in the video's end card ("numbers as of …"),
   or nowhere.
