Label: ready-for-agent
Blocked by: 05

# 14: Regel-Vorlagen `vorhaben-ablage.md` und `commit-regeln.md`

## What to build

Die beiden Regel-Vorlagen, die `werkstatt-einrichten` in jedes Repo legt,
auf Deutsch und ohne GitHub. Alle deutschen Skills verweisen auf sie als
die eine Stelle für ihre Regeln, so wie die englischen Skills auf
`docs/agents/issue-tracker.md` und `commit-policy.md`. Das ist die größte
Übersetzung der Story, darum ist sie eine eigene Aufgabe.

## Acceptance criteria

- [ ] `vorhaben-ablage.md` übersetzt jeden Abschnitt von
      `issue-tracker.md`, den die 17 Skills brauchen:
  - Ablauf eines Vorhabens und Konventionen, mit den deutschen Namen
  - Start aus einer Idee, ohne GitHub-Issue (Nummer, Prüfung auf
    doppelte Nummern, Umnummerieren aus Ticket 03)
  - Beschreibung der Idee (`## Idee`)
  - Prüf-Datei und Code-Prüf-Datei
  - die Sperre vor dem Bauen mit ihrem sha-Test (nur für Agenten)
  - Abschluss einer Aufgabe und eines Vorhabens, mit der Sperre „erst nach
    `code-pruefen`“
  - Worktrees und die Wege für `ausprobieren`-Aufgaben
- [ ] Abschnitte, die nur gestrichenen Skills dienen (`deliver`,
      `wayfinder`), fallen weg.
- [ ] `commit-regeln.md` übersetzt `commit-policy.md` ohne GitHub:
  - `(#<n>)` im Betreff und Trailer `Assisted-by: AI`
  - Commit ohne Nummer: (a) ein bestehendes Vorhaben oder (b)
    `vorhaben-starten`
  - die Ausnahme für Skills, die selbst committen
  - die Commit-Konventionen, die `code-pruefen` liest (siehe Bauplan,
    „Namen und Schreibweise“)
- [ ] Beide liegen als Vorlagen im Skill `werkstatt-einrichten` aus
      Aufgabe 05, und der Skill legt sie als `docs/regeln/vorhaben-ablage.md`
      und `docs/regeln/commit-regeln.md` an (vorhandene Dateien ergänzt er
      nur).
- [ ] `scripts/pruefen` läuft ohne Fehler.
