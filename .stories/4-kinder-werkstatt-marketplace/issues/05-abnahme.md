Label: ready-for-human
Blocked by: 04

# 05: Abnahme in Claude Code und Copilot CLI

Der User hat Codex CLI am 2026-12-23 aus der Abnahme genommen („codex lassen
wir“). Die README sagt, dass die Skills dort noch nicht getestet sind.

## What to build

In Claude Code und Copilot CLI ist die Werkstatt nach der README
von GitHub installiert, und das Kind kann loslegen. Die Notizen stehen in
dieser Story unter `artifacts/`.

## Acceptance criteria

- [ ] In beiden Programmen laufen in einem leeren Projekt
      `werkstatt-einrichten` und danach `vorhaben-starten`, mit der
      Schreibweise aus der README.
- [ ] `vorhaben-starten` klappt in Claude Code ohne das Präfix `werkstatt:`. Wo
      ein Programm das Präfix braucht, sagt es die README.
- [ ] `vorhaben-starten` legt die leere `plan-pruefung.md` aus der Vorlage an.
- [ ] Was nicht stimmt, ist in README oder Skills repariert oder als neue
      Aufgabe aufgeschrieben.
- [ ] Alles, was die Abnahme in den Profilen des Users installiert hat, ist
      wieder entfernt.
