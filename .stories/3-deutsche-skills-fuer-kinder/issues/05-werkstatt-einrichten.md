Label: ready-for-agent
Blocked by: 04, 14

# 05: `werkstatt-einrichten`

## What to build

Ein Kind tippt in einem leeren Ordner `/werkstatt-einrichten`. Der Agent
fragt nur nach seinem Namen und schlägt „Petterson“ vor. Alles andere
entscheidet er selbst. Danach sagt er in einer Nachricht ohne Frage, was er
angelegt hat. Das ist `setup-project` auf Deutsch, ohne GitHub (Bauplan:
„Identität des Haupt-Agenten“, „Sprachregeln“, „`werkstatt-einrichten`
entscheidet selbst“).

## Acceptance criteria

- [ ] Im leeren Ordner ist der Name die einzige Frage. Wer keinen eigenen
      Namen schreibt, bekommt „Petterson“.
- [ ] Ohne Repo legt der Skill ohne Nachfrage `git init -b main` an.
- [ ] Er legt diese Dateien an:
  - `.gitignore` mit Basisblock und den mitgelieferten Blöcken der
    erkannten Sprachen, ohne Download
  - `AGENTS.md` mit Identität, allen Sprachregeln des Bauplans, „Deutsch
    als führende Sprache“ und dem Abschnitt zu den Skills
  - `docs/regeln/vorhaben-ablage.md` und `docs/regeln/commit-regeln.md`,
    beide ohne GitHub
  - die Gerüste `CODE_REGELN.md`, `SICHERHEITS_REGELN.md` und
    `scripts/pruefen`
- [ ] Eine bestehende Datei wird nicht überschrieben, er ergänzt nur, was
      fehlt.
- [ ] `vorhaben-ablage.md` und `commit-regeln.md` kommen aus den Vorlagen
      von Aufgabe 14.
- [ ] `AGENTS.md` enthält, wie der AGENTS.md-Block von `setup-project`, die
      Sperren „Vor dem Bauen“, „Vor dem Abschluss einer Aufgabe“ und „Am
      Anfang einer Arbeit: gibt es schon ein Vorhaben?“, auf Deutsch und
      ohne GitHub.
- [ ] `triage-labels`, `domain.md` und `github.md` gibt es nicht mehr. Es
      gibt nur noch `Wer: agent` und `Wer: mensch`.
- [ ] Im frischen Test-Repo legt er ein Gerüst `scripts/pruefen` an, das
      ohne Fehler läuft. Ein vorhandenes `scripts/pruefen` (wie das
      Prüf-Skript des Ziel-Repos aus Aufgabe 04) bleibt unverändert.
- [ ] Das Prüf-Skript des Ziel-Repos läuft ohne Fehler.
- [ ] Ein Durchlauf in einem frischen Test-Repo zeigt nur deutsche Texte
      und genau eine Frage.
