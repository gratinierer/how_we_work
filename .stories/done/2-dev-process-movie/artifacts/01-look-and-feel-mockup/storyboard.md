# Storyboard: "How this repo is built"

Low-fidelity stills for ticket 01. One still per scene, drawn in
**layout A** (split screen; see `layouts.md` for layout B). Every still is
the human's-eye view: we look over the human's shoulder at one monitor. The
left half is the human's terminal, the right half is the bots' **workshop**,
where the agents work and the story folder fills with files.

Plot: this story's own run (story 2, idea "visualize our dev process").
All on-screen text is scripted. It shows no usernames, emails, account IDs,
repo owner names or home paths; the prompt is the bare `sfa $`.

Legend for the sketches:

```
 [o_o]   main agent bot          (o_o)  sub-agent bot (smaller)
 [R]     reviewer bot            [I]    implementer bot (with wrench)
 [M]     merger bot              ....   dotted spawn line (parent to child)
 >       human typing            ##     file card appearing in the folder
```

## Runtimes

| Cut | Runtime | Notes |
|---|---|---|
| Video (MP4, captions, no audio) | **~2:28** (148 s) | all 13 scenes |
| README GIF (loop) | **~55 s** | 12 scenes, shortened; S6 merged into S7; captions only on key beats |

GIF budget check: 55 s ≤ 60 s. Legibility at 800 px means the GIF uses at
most ~40 terminal columns per half and captions of ≤ 6 words; the video
keeps the longer captions below.

---

## S0. Title card

```
+----------------------------------------------------------------------+
|                                                                      |
|                 [o_o]    How this repo is built                      |
|                 /|_|\    one idea, many agents, one human            |
|                                                                      |
|                (o_o) (o_o) (o_o)   <- small bots wave                |
+----------------------------------------------------------------------+
```

- Caption (video): "Agentic development, filmed from the human's chair."
- Video: 4 s. GIF: **kept, shortened** to 2 s, caption dropped.

## S1. start-story: the idea

The camera starts over the human's shoulder (hands on a keyboard at the
bottom edge), then settles on the monitor.

```
+-------------------------------------+--------------------------------+
| sfa $ claude                        |  WORKSHOP          .stories/   |
| > /start-story "visualize our dev   |                    2-dev-      |
|   process"_                         |      [o_o] zzz     process-    |
|                                     |      /|_|\  -> !   movie/      |
|                                     |                     ## story.md|
|                                     |                     ## review. |
|                                     |   GitHub issue #2 opened       |
+-------------------------------------+--------------------------------+
           (\_  keyboard  _/)     <- human's hands, only in S1 and S3
```

- Caption: "A human has an idea and types one command: `/start-story`."
- On screen: the main bot wakes up, creates `.stories/2-dev-process-movie/`
  with `story.md` and an empty `review.md`, and issue #2.
- Video: 12 s. GIF: **kept, shortened** to 5 s.

## S2. frame: the one-page scope

```
+-------------------------------------+--------------------------------+
| Frame (draft)                       |      [o_o]                     |
|  Reading: outsiders can't picture   |      /|_|\  holds up a page:   |
|   "agentic development"             |    +------------------+        |
|  In:  storyboard, bots, MP4 + GIF   |    | Reading  Touches |        |
|  Out: /deliver, narration, music    |    | In       Out     |        |
|  Uncertainties: look, pipeline,     |    | Uncertainties    |        |
|   recursion                         |    +------------------+        |
| What's wrong or missing here?       |                                |
| > nothing_                          |                                |
+-------------------------------------+--------------------------------+
```

- Caption: "`frame`: the bot drafts the scope. The human corrects it."
- Video: 10 s. GIF: **kept, shortened** to 3 s.

## S3. grill: one round of questions

```
+-------------------------------------+--------------------------------+
| Grill 4/6: cap the GIF at 60 s?     |      [o_o]  ?                  |
|  recommended: yes                   |      /|_|\                     |
| > changed: a real video too, and a  |   question cards flip by:      |
|   short GIF for the README_         |   [1 yes][2 partly][3 yes]     |
|                                     |   [4 changed][5 yes][6 changed]|
|                                     |                                |
|                                     |   ## issues/01 look-and-feel   |
|                                     |   ## issues/02 pipeline spike  |
|                                     |   ## issues/03 recursion       |
+-------------------------------------+--------------------------------+
           (\_  keyboard  _/)
```

- Caption: "One grill round. Every answer goes into `story.md`."
- On screen: three uncertainty tickets drop into `issues/`.
- Video: 16 s (shows Q2, Q3, Q4 typed; others flip by). GIF: **kept,
  shortened** to 5 s (only Q4 typed).

## S4. de-risk: sub-agents retire the unknowns

First visible spawn, a small foreshadowing of the climax: two independent
tickets, two sub-agents in parallel; ticket 03 waits, blocked by 01.

```
+-------------------------------------+--------------------------------+
| /de-risk 2                          |          [o_o]                 |
|  01 mockup  ...... running          |         .:    :.               |
|  02 spike   ...... running          |        .:      :.              |
|  03 freeform  blocked by 01         |    (o_o)        (o_o)          |
|                                     |    pencil       test tube      |
|                                     |    storyboard   GIF? MP4?      |
|                                     |    ## artifacts/01-...         |
|                                     |    ## artifacts/02-...         |
+-------------------------------------+--------------------------------+
```

- Caption: "`de-risk`: one sub-agent per open question, side by side."
- Video: 14 s. GIF: **kept, shortened** to 6 s.

## S5. de-risk: the human's verdict

```
+-------------------------------------+--------------------------------+
| 01 Look and feel                    |      [o_o]  holds up the       |
|  1) layout A, split screen          |      /|_|\  storyboard still   |
|  2) layout B, zoom into the machine |    +-------------+             |
|  3) something else                  |    | [o_o] | >_  |             |
| > 1_                                |    +-------------+             |
|                                     |   ## issues/01  ## Answer      |
+-------------------------------------+--------------------------------+
```

- Caption: "The human decides. The bot records the verdict."
- Video: 8 s. GIF: **kept, shortened** to 3 s.

## S6. to-spec

```
+-------------------------------------+--------------------------------+
| de-risk is done. Next would be      |      [o_o]  typing fast        |
| to-spec. Continue now?              |      /|_|\  on a tiny desk     |
| > y_                                |                                |
|                                     |    ## spec.md  (decisions only,|
|                                     |       cites story + answers)   |
+-------------------------------------+--------------------------------+
```

- Caption: "A 'y' at the door. `to-spec` writes the decisions down."
- Video: 8 s. GIF: **dropped** (its "y" and `spec.md` flash fold into S7).

## S7. to-tickets

```
+-------------------------------------+--------------------------------+
| > y_                                |      [o_o]  scissors           |
|  to-tickets: 0N tickets             |      /|_|\  cut spec.md into   |
|   01 ...                            |    [01]--->[02]--->[0N]        |
|   02 ...  Blocked by: 01            |      \______________/          |
|   0N ...                            |    ## issues/NN-*.md           |
+-------------------------------------+--------------------------------+
```

- Caption: "`to-tickets` cuts the spec into tickets with their blockers."
- Ticket titles stay placeholders until `spec.md` exists (see "Open:
  recursion" below).
- Video: 10 s. GIF: **kept, shortened** to 4 s, caption "spec, then tickets".

## S8. review-story

```
+-------------------------------------+--------------------------------+
| to-tickets is done. Next would be   |   [o_o] ..... (R) fresh        |
| review-story.                       |              magnifier over    |
|  a) auto   b) step by step          |              spec + tickets    |
| > a_                                |                                |
|                                     |   (R): "2 findings"  -> fixed  |
|                                     |   ## review.md                 |
+-------------------------------------+--------------------------------+
```

- Caption: "A fresh reviewer bot checks the plan before any code."
- Video: 12 s. GIF: **kept, shortened** to 4 s.

## S9. implement-story: one implementer per ticket

A conveyor belt: implementer bots work the tickets **one at a time**, each in
its own worktree; a merger bot merges each branch back.

```
+-------------------------------------+--------------------------------+
| > /implement-story 2                |   ticket queue  [01][02][0N]   |
|  01 ... done, merged                |          |                     |
|  02 ... implementing                |   [o_o]..(I) wrench, in its    |
|  0N ... waiting                     |          own worktree box      |
|                                     |          |                     |
|                                     |         (M) merges -> branch   |
|                                     |   ## implementation.md         |
+-------------------------------------+--------------------------------+
```

- Caption: "`implement-story`: one implementer bot per ticket, in turn."
- Video: 18 s (one full loop, then fast-forward). GIF: **kept, shortened**
  to 7 s (one loop).

## S10. review-code: the climax

Three reviewer bots spawn **in parallel** from the main bot, each on a dotted
line, each reads the same diff, then all three report back side by side.

```
+-------------------------------------+--------------------------------+
| review-code since <base>            |             [o_o]              |
|  Standards  ...                     |          .:   :   :.           |
|  Spec       ...                     |        .:     :     :.         |
|  Security   ...                     |     (R)      (R)      (R)      |
|                                     |   Standards  Spec   Security   |
|  three reviews in parallel          |    blue     green    orange    |
|                                     |     |  report cards fly back   |
|                                     |     +------> [o_o] <------+    |
|                                     |   ## code-review.md            |
+-------------------------------------+--------------------------------+
```

- Caption: "The climax: three reviewers at once: standards, spec, security."
- Beats: spawn (3 s), read the diff together (6 s), report cards fly back
  (6 s), side-by-side table in the terminal (7 s).
- Video: 22 s. GIF: **kept, shortened** to 11 s (spawn, read, report).

## S11. close

```
+-------------------------------------+--------------------------------+
| All tickets done. Close story 2?    |    [o_o] carries the folder    |
| > y_                                |    issues/      -> issues/done/|
|                                     |    2-dev-...    -> .stories/   |
|                                     |                    done/       |
+-------------------------------------+--------------------------------+
```

- Caption: "Close: tickets and story move to `done/`."
- Video: 8 s. GIF: **kept, shortened** to 3 s.

## S12. End card

```
+----------------------------------------------------------------------+
|   start-story > de-risk > to-spec > to-tickets > review-story >      |
|   implement-story > close                                            |
|                                                                      |
|   [o_o] (o_o) (o_o) (R)(R)(R) (I) (M)  take a bow                    |
|                                                                      |
|   (video only:) "/deliver runs the whole chain in one go."           |
+----------------------------------------------------------------------+
```

- Caption (video): "The human made 4 kinds of moves. The bots did the rest."
- Video: 6 s. GIF: **kept, shortened** to 2 s, no `/deliver` line; the last
  frame matches S0 so the loop is seamless.

---

## Cut table

| Scene | Video | GIF |
|---|---|---|
| S0 Title | 4 s | 2 s, shortened |
| S1 start-story | 12 s | 5 s, shortened |
| S2 frame | 10 s | 3 s, shortened |
| S3 grill | 16 s | 5 s, shortened |
| S4 de-risk spawn | 14 s | 6 s, shortened |
| S5 de-risk verdict | 8 s | 3 s, shortened |
| S6 to-spec | 8 s | dropped (folded into S7) |
| S7 to-tickets | 10 s | 4 s, shortened |
| S8 review-story | 12 s | 4 s, shortened |
| S9 implement-story | 18 s | 7 s, shortened |
| S10 review-code climax | 22 s | 11 s, shortened |
| S11 close | 8 s | 3 s, shortened |
| S12 End card | 6 s | 2 s, shortened |
| **Total** | **148 s (~2:28)** | **55 s** |

## Open: recursion

S7 to S11 show work that happens while this movie is being made. Their
ticket titles, finding counts and file names stay placeholders here
(`0N`, "2 findings"); ticket 03 decides whether they get scripted from the
plan or replayed from the real logs.
