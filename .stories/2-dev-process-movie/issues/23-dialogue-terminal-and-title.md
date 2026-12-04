Label: ready-for-agent
Blocked by: 22

# 23: Rework the opening: dialogue terminal, chapter banner, title opening, nicknames

## What to build

The third opening verdict (22, story extension 9) applied to the whole renderer and shown on the opening, S0 and S0a: the terminal becomes a dialogue, one exchange at a time, cleared after each answer; the caption banner becomes a book-style chapter title; the film opens like a great film with a "gratinierer presents" card and the title fading in; the agents get their nicknames (spec: "Dialogue terminal", "Nicknames", "Title opening", "Look", "One stage", "Scrub check", Further Notes "Exceptions"). From S1 on, the film stays the animatic, now with the dialogue terminal, the chapter banner and the nicknames, its terminal text rewritten into short, well-formed exchanges.

## Acceptance criteria

- [ ] Every terminal turn starts with a coloured speaker label, `Claude` or `You`; a skill the human starts shows as a badge and Claude replies naming it and what it does next ("I see you started /frame. I'll wake up the Spec Keeper.")
- [ ] One exchange at a time: a question and its answer, or a skill and Claude's reply, stand alone; the terminal clears after each answer
- [ ] Every scene's terminal text in the scene file is rewritten as short, well-formed exchanges ("Should I create .gitignore?")
- [ ] The caption banner reads as a book's chapter title ("Chapter 2 · Agreeing on the scope") with a short phase description that explains itself, for every scene
- [ ] The opening: a dark stage, a "gratinierer presents" card, then the title fades in large across the closed curtain with a slow light sweep, then the starring credits
- [ ] The nicknames on every credit and name card, with the one-line role: The Conductor, The Standard Bearer, The Spec Keeper, The Security Sheriff, The Codesmith, The Merge Master, The Risk Scouts
- [ ] The scrub check exempts the presenter name, held in the values file, on the presenter card only, and still refuses it anywhere else (R40); tests cover both
- [ ] Tests through the render command: speaker labels and badge kinds, the terminal empty after each answer, the presenter card, the one active half still holding; `scripts/check` green and still fast
