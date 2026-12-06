Label: ready-for-agent
Blocked by: 08, 09

# 10: `code-pruefen`, `code-hinweise-klaeren`

## What to build

Ein Kind tippt `/code-pruefen`. Drei Prüfer schauen gleichzeitig auf das
Gebaute:

- auf die Regeln (`CODE_REGELN.md`)
- auf den Bauplan
- auf die Sicherheit (`SICHERHEITS_REGELN.md`)

Ihre Hinweise stehen in `code-pruefung.md`, und
`code-hinweise-klaeren` geht sie einzeln mit dem Kind durch. Das sind
`review-code` und `address-code-review-findings` auf Deutsch.

## Acceptance criteria

- [ ] Die drei Prüfer werden dem Kind beim ersten Mal mit einem Bild
      erklärt („drei Lehrer schauen auf drei Dinge“).
- [ ] Die Vorlage für `code-pruefung.md` ist deutsch, mit denselben
      Statuswerten wie `plan-pruefung.md`, den Achsen `code-regeln`,
      `bauplan` und `sicherheit` und den Nummern `C<n>`.
- [ ] Die Sperre auf die Regeldateien liest `Zuletzt geprueft:` mit der
      40-Tage-Regel, und die Commit-Texte `Aufgabe NN von Vorhaben <n>` und
      `Nahtstellen:` werden gefunden.
- [ ] Jeder Hinweis kommt in einer eigenen Nachricht mit einer Auswahl.
- [ ] „So lassen“ fragt nach dem Grund.
- [ ] `code-pruefen` bringt die übersetzten Hilfsdateien
      `MINIMAL-CHANGE.md` und `smell-baseline.md` mit und liest
      `MATERIALITY.md` aus `plan-pruefen`; `caller-mode.md` fällt weg.
- [ ] Die Abschlussberichte beider Skills sind geteilt wie im Bauplan.
- [ ] Mit `allein` laufen Prüfen und Abarbeiten im Wechsel, wie bei `auto`.
- [ ] Commits tragen `(#<n>)` und `Assisted-by: AI`.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo läuft ein Durchlauf mit einer kleinen Änderung, die
      einen Hinweis auslöst.
