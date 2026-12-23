Label: ready-for-human
Blocked by: 04

# 05: Abnahme in drei Programmen

Braucht den User: Codex CLI muss angemeldet sein (`codex login`).

## What to build

In Claude Code, Codex CLI und Copilot CLI ist die Werkstatt nach der README
von GitHub installiert, und das Kind kann loslegen. Die Notizen stehen in
dieser Story unter `artifacts/`.

## Acceptance criteria

- [ ] In jedem der drei Programme laufen in einem leeren Projekt
      `werkstatt-einrichten` und danach `vorhaben-starten`, mit der
      Schreibweise aus der README.
- [ ] `vorhaben-starten` klappt ohne das Präfix `werkstatt:`, in Claude Code
      und Copilot CLI mit `/`, in Codex mit `$`.
- [ ] `vorhaben-starten` legt die leere `plan-pruefung.md` aus der Vorlage an.
- [ ] Was nicht stimmt, ist in README oder Skills repariert oder als neue
      Aufgabe aufgeschrieben.
- [ ] Alles, was die Abnahme in den Profilen des Users installiert hat, ist
      wieder entfernt.
