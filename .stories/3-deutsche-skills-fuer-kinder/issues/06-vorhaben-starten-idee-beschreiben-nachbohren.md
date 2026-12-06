Label: ready-for-agent
Blocked by: 05, 14

# 06: `vorhaben-starten`, `idee-beschreiben`, `nachbohren`

## What to build

Ein Kind tippt `/vorhaben-starten "meine Idee"`. Der Agent beschreibt die
Idee Teil für Teil, jeweils mit einer Frage. Dann bohrt er nach, eine Frage
pro Nachricht, jede mit Vorschlag. Am Ende liegt `.vorhaben/<n>-<kurzname>/`
mit `vorhaben.md` (`## Idee` und Klärungen) und einer leeren
`plan-pruefung.md` da. Zu jedem unklaren Punkt gibt es eine Aufgabe mit
`Art:` sowie `landkarte.md`. Das sind `start-story`, `frame` und `grilling`
auf Deutsch, ohne GitHub-Issue.

## Acceptance criteria

- [ ] Die Nummer ist die nächste freie, gesucht in `.vorhaben/*`,
      `.vorhaben/fertig/*` und in den lokalen Branches `<n>-*`.
- [ ] Ein doppelter `<n>-`-Präfix wird beim Start erkannt und gemeldet. Das
      Umnummerieren folgt dem Bauplan.
- [ ] Bevor der Ordner entsteht, bestätigt das Kind den Kurznamen mit einer
      einzigen Frage.
- [ ] `idee-beschreiben` zeigt die Teile „Worum es geht“, „Was es berührt“,
      „Drin“, „Nicht drin“ und „Unklar“ einzeln.
- [ ] `nachbohren` stellt eine Frage pro Nachricht, mit Vorschlag und ohne
      „oder“.
- [ ] Am Ende kommt das Angebot „**Fertig mit vorhaben-starten.** Als
      Nächstes käme … Sollen wir gleich weitermachen?“
- [ ] Ein ganz großes Vorhaben bekommt einen Hinweis zum Teilen, und das
      Kind wählt einen kleineren Teil.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Der Durchlauf mit einer kleinen Idee im Test-Repo (eingerichtet mit
      05) erzeugt nur deutsche Dateien.
