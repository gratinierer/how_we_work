# 01: Look and feel mockup

Artifact for `issues/01-look-and-feel-mockup.md`.

## Question

What does the movie look like: the human's-eye view (how typing
`/start-story`, a grill answer and a "y" read on screen), the bot
characters (main agent, reviewer and implementer sub-agents, how a
sub-agent spawns and reports back), and which stills survive into the
README GIF versus the detailed video.

## Files

- `storyboard.md`: 13 stills (S0 title to S12 end card), drawn in layout A,
  each with its caption, video duration and GIF fate. Video ~2:28, GIF
  ~55 s.
- `layouts.svg`: the S10 review-code climax drawn as the real 800 × 450
  frame in layout A, and as three beats in layout B, with the HD sprites
  (generated from `bots-pixel-hd.svg`; open it in a browser).
- `layouts.md`: two layouts for the human's-eye view, A (split screen) and
  B (full-screen terminal, camera zooms into the machine), both sketching
  the S10 `review-code` climax.

The character sheet comes in three versions with the same roster. After the
first verdict, every role now has its own silhouette and prop, and color is
only a second cue. The friendly face is the one shared trait.

- `bots.svg`: **smooth** style, flat rounded shapes.
- `bots-pixel.svg`: **pixel** style, low resolution: sprites of 16 to 19
  by 16 to 20 cells (7 px per cell, 4 px for spawned sub-agents), flat
  colors from an 18-color palette.
- `bots-pixel-hd.svg`: **pixel** style, about double resolution: sprites of
  27 to 42 by 35 to 42 cells (4 px per cell, 2 px for spawned sub-agents),
  about the same size on the sheet. Each part has a 1-cell dark outline
  and three tones per color (highlight, base, shadow). The extra cells go
  to readable props: ruler ticks, checklist rows with checks, the cap and
  chest badges, the whistle, the belt tools, the baton with notes.

Both pixel sheets use `crispEdges` and are generated from scripts kept
outside the repo. The SVGs are plain text and can be edited by hand.

The roster, the same in all three:

- Main agent: tall conductor in a tailcoat with visible tails and a bow
  tie, one arm raised with a baton, music notes at its tip (purple). In the
  spawn pose the dotted lines start at the baton tip.
- Reviewer, Standards: square block, spirit level on its head, ruler
  (blue).
- Reviewer, Spec: round ball, checklist scroll (green).
- Reviewer, Security: police bot, peaked cap with a star badge, star badge
  on the chest, whistle, one arm raised in a white "stop" glove (navy
  uniform, orange accents).
- Implementer: stocky and wide, hard hat, tool belt, wrench (yellow).
- Merger: Y shape, two heads on one funnel body (pink).
- Spawn pose: the three reviewers smaller on dotted lines from the main
  agent, a report card returning on a solid line.

The storyboard follows the real phases and files from "Story workflow" in
`docs/agents/issue-tracker.md`. It has two spawn moments: `de-risk` (two
ticket sub-agents side by side, S4) as a foreshadowing, and `review-code`
(three reviewers, S10) as the climax. `implement-story` shows implementer
bots strictly one at a time, as the skill runs them.

## Open design choices (your verdict)

1. **Layout:** A (split screen, cause and effect side by side, simpler, a
   smaller GIF) or B (full-screen terminal plus zoom into the machine, more
   cinematic, bigger shots, harder to keep ≤ 8 MB). Recommended: A.
2. **Bot style:** smooth (`bots.svg`), low-res pixel (`bots-pixel.svg`)
   or HD pixel (`bots-pixel-hd.svg`). Smooth scales cleanly to the video's
   size. Pixel fits a terminal and compresses well in a GIF (few colors,
   flat areas), but needs integer scaling to stay crisp. HD pixel reads
   better at 800 px and in the half-size sub-agent pose, at the cost of
   about three times the colors and more GIF bytes. Silhouettes are
   distinct per role in all three.
3. **Palette:** the sketched purple / blue / green / orange / yellow / pink
   on a warm off-white, or a dark terminal-themed background. Also: the
   single `review-story` reviewer (S8) has no sprite yet. It could reuse the
   Spec reviewer, since it checks the plan, or get its own silhouette.
   And: the police bot is navy with orange accents, to stay clear of the
   light-blue Standards bot; the alternative is an orange uniform.
4. **GIF scene cut:** as proposed (drop S6 `to-spec` into S7, shorten all
   others, 55 s), or a harder cut (for example drop S2 frame and S5 verdict
   too, so the GIF is ~45 s and focuses on bots).
5. **Human typing:** a real typing animation (more human, costs seconds and
   frames) or instant lines with a blinking cursor. Possible mix: typing in
   the video, instant in the GIF.
6. **Hands at the keyboard:** shown only at S1 and S3 (as sketched), always,
   or never (screen only).

Not decided here: whether S7 to S11 are scripted or replayed from real logs
(ticket 03, blocked by this one).
