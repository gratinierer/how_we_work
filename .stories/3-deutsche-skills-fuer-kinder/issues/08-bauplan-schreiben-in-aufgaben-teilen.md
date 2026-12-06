Label: ready-for-agent
Blocked by: 06

# 08: `bauplan-schreiben`, `in-aufgaben-teilen`

## What to build

Ein Kind tippt `/bauplan-schreiben <vorhaben>`. Der Agent schreibt aus
`vorhaben.md` und den Antworten der geklärten Aufgaben die Datei
`bauplan.md`. Dann teilt `in-aufgaben-teilen` den Bauplan in nummerierte
Aufgaben mit `Wartet auf:`. Den Zuschnitt entscheidet der Agent immer
selbst und zeigt ihn danach ohne Frage. Das sind `to-spec` und `to-tickets`
auf Deutsch.

## Acceptance criteria

- [ ] `bauplan-schreiben` stoppt, solange eine Aufgabe mit `Art:` offen ist,
      und nennt sie.
- [ ] Jede Zeile `Folge fuer den Rahmen:` aus den geklärten Aufgaben kommt
      in den Bauplan.
- [ ] Die Abschnittsnamen von `bauplan.md` sind deutsch.
- [ ] Die Frage nach den Prüfstellen kommt einzeln, mit einer Auswahl.
- [ ] `in-aufgaben-teilen` stoppt, wenn `bauplan.md` fehlt oder leer ist.
- [ ] `in-aufgaben-teilen` stellt keine Frage zum Zuschnitt (Vorgabe des
      Users, Bauplan „Aufbau jedes Skills“).
- [ ] Die Aufgaben tragen `Wer: agent` oder `Wer: mensch` und
      `Wartet auf: NN` und sind in Abhängigkeitsreihenfolge nummeriert,
      nach der höchsten Nummer in `aufgaben/` und `aufgaben/fertig/`.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo läuft ein Durchlauf von der Idee bis zu den Aufgaben.
