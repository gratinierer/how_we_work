Label: ready-for-agent
Blocked by: 13, 16, 17, 18, 19, 20

# 15: Kopie ins Ziel-Repo

## What to build

Nach der Abnahme kommt der Inhalt von `kinder-werkstatt/` in das Repo
`/workspaces/agentisch_arbeiten_fuer_11jaehrige`: die 17 Skills, das
Prüf-Skript, der Herkunfts-Vermerk und die Lizenz. Danach kann jemand das
Ziel-Repo klonen und mit `/werkstatt-einrichten` loslegen.

Der User hat am 2026-12-06 ausdrücklich erlaubt, dass der Agent bei
dieser Aufgabe den ersten Commit im Ziel-Repo macht (Antwort auf R19 in
`review.md`). Das ist die Erlaubnis nach `commit-policy.md` für genau
diesen einen Commit. Das Ziel-Repo hat keine Story-Nummer, darum entfallen
dort die Regeln für `(#n)` und den Branch-Namen. Es wird auf `main`
committet und nicht gepusht.

## Acceptance criteria

- [ ] Das Ziel-Repo enthält genau den Inhalt von `kinder-werkstatt/`, mit
      denselben Pfaden (`.claude/skills/`, `scripts/pruefen`, Vermerk,
      Lizenz).
- [ ] `scripts/pruefen` läuft im Ziel-Repo ohne Fehler.
- [ ] Der erste Commit im Ziel-Repo hat einen deutschen Betreff und den
      Trailer `Assisted-by: AI`. Er nennt `how_we_work` #3 als Herkunft und
      wird nicht gepusht.
- [ ] Nichts darin lässt die Person oder den Rechner erkennen
      (SECURITY_RULES rule 5).
