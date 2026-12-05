# 01 — Look and feel: human's-eye view and bot characters

Label: ready-for-human
Type: prototype

## Question

What does the movie look like? Settle, on storyboard stills the user reacts to:

- **The human's view (ego perspective):** what the viewer sees over the
  human's shoulder — a terminal on a screen, hands at a keyboard, a chat
  pane — and how typing `/start-story`, answering a grill round and saying
  "yes" read on screen.
- **The bots:** a character sheet for the lovely-looking agent bots — the
  main agent, a reviewer sub-agent, an implementer sub-agent — and how a
  sub-agent visibly spawns and reports back (the climax per the frame).
- **The two cuts:** which stills survive into the stripped-down README GIF
  versus the detailed video.

Artifact: storyboard stills (one per workflow phase) plus a bot character
sheet, under `artifacts/`. Resolves on the user's verdict.

Context: `story.md` (Frame, Clarifications Q2, Q3, Q4).

## Answer

Verdict by the user on 2026-12-04, after three rework rounds (pixel
version wanted; roles must differ by silhouette, not colour only; main
agent as a conductor, Security as a police bot; higher pixel resolution):

- **Bot style:** HD pixel art — `bots-pixel-hd.svg` (27–42 × 35–42 cell
  sprites, 1-cell outline, three tones per colour). Each role has its own
  silhouette: conductor main agent (purple, tailcoat, bow tie, baton with
  notes), Standards (square, spirit level, ruler), Spec (round, checklist
  scroll), Security (police: navy uniform with orange accents, peaked cap,
  star badge, whistle, stop glove), Implementer (stocky, hard hat, tool
  belt, wrench), Merger (Y-shaped, two heads, funnel body). Spawned
  sub-agents are half size on dotted lines from the conductor's baton.
- **Follow-up accepted with the verdict:** make the Merger's heads shorter
  and chunkier (they read as lollipops) when the real sprites are built.
- **`review-story` reviewer:** the Spec bot doubles as it.
- **Layout:** A — split screen, the human's terminal left, the bot
  workshop right.
- **Palette:** warm off-white background with the role colours.
- **GIF cut:** as in `storyboard.md` (~55 s; S6 to-spec folded into S7).
  Video cut ~2:28.
- **Typing:** animated typing in the video, lines appearing at once with a
  blinking cursor in the GIF.
- **Hands at the keyboard:** only in S1 (`/start-story`) and S3 (grill).

Rejected for comparison, kept in the artifact: the smooth `bots.svg`, the
low-res `bots-pixel.svg`, layout B.

Artifact: [artifacts/01-look-and-feel-mockup/](../artifacts/01-look-and-feel-mockup/)
(`README.md`, `storyboard.md`, `layouts.md`, `bots-pixel-hd.svg`).

Addendum 2026-12-04 (the user, after seeing `layouts.svg`): layout A
confirmed again. The storyboard's stills are the **milestones only**; the
movie must show continuous action *between* them — the agents visibly
working, checking and thinking (reading files, running checks, weighing a
finding, handing work on), not a slideshow of keyframes.

Frame impact: In gains "continuous action between the storyboard
milestones: agents shown working, checking and thinking"; the spec must
define these in-between beats per phase, and the video length (~2:28) and
GIF budget are re-checked against them (the 02 spike allows ~3× its S10
motion within 8 MB).
