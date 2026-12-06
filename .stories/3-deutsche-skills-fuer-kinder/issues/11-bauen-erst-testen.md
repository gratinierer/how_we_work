Label: ready-for-agent
Blocked by: 09, 10

# 11: `bauen`, `erst-testen`

## What to build

Ein Kind tippt `/bauen <vorhaben>`. Der Agent baut die Aufgaben eine nach
der anderen und schreibt dabei immer zuerst den Test (`erst-testen`). Er
führt `bautagebuch.md` und prüft am Ende mit `code-pruefen`. Danach
schließt er die Aufgaben nach `aufgaben/fertig/` und das Vorhaben nach
`.vorhaben/fertig/` ab. Das sind `implement-story` und `tdd` auf Deutsch,
ohne GitHub.

## Acceptance criteria

- [ ] Vor dem Bauen greift dieselbe Sperre wie bei `implement-story`: Ohne
      Prüfung, mit offenen Hinweisen oder mit einer veralteten Prüfung
      stoppt `bauen` und fragt.
- [ ] Die Sperre wird dem Kind in einem Satz erklärt, die technischen
      Feinheiten bleiben im Agenten-Teil.
- [ ] Gebaut wird auf dem Branch `<n>-<kurzname>`, ohne
      `gh issue develop`.
- [ ] Commits tragen `(#<n>)` und `Assisted-by: AI`.
- [ ] Gepusht wird nur, wenn das Kind darum bittet.
- [ ] Eine Aufgabe, deren Commits Dateien außerhalb von `.vorhaben/` und
      `docs/` ändern, kommt erst nach `fertig/`, wenn eine
      `code-pruefung`-Zeile ihren letzten Commit erreicht und kein Hinweis
      gegen sie `offen` ist (wie „Closing an issue or story“).
- [ ] Der Abschlussbericht ist geteilt wie im Bauplan: Rückblick ohne
      Frage, dann je ein Punkt, dann „Sollen wir gleich weitermachen?“.
- [ ] Beim Abschluss läuft die Prüfung auf doppelte Nummern. Es gibt kein
      `gh issue close`.
- [ ] `erst-testen` behält Rot, Grün, Aufräumen und erklärt es dem Kind
      mit einem Bild.
- [ ] `erst-testen` bringt die übersetzten `mocking.md` und `tests.md`
      mit und verweist nicht auf `codebase-design`; `bauen` liest
      `MINIMAL-CHANGE.md` aus `code-pruefen`.
- [ ] `bautagebuch.md` ist deutsch.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo läuft ein Vorhaben mit einer Aufgabe bis `fertig/`.
