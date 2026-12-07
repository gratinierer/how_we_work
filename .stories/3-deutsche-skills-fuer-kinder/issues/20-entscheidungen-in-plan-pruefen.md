Label: ready-for-agent
Blocked by: 18

# 20: Wichtige Entscheidungen in plan-pruefen festhalten

## What to build

Wichtige Entscheidungen (in how_we_work: ADRs) werden nicht zuverlässig
aufgeschrieben (Notizen Punkt 9, siehe `artifacts/13-probelauf/notizen.md`).
In der deutschen Fassung schreibt kein Skill sie auf. Der User möchte das
in `plan-pruefen` haben.

- `plan-pruefen` prüft am Ende jedes Durchgangs, ob der Bauplan eine
  Entscheidung enthält, die alle drei Bedingungen erfüllt: schwer
  rückgängig zu machen, ohne Erklärung überraschend, und eine echte Abwägung
  zwischen Möglichkeiten (wie `ADR-FORMAT.md` in how_we_work).
- Ist das so, schreibt es eine kurze Entscheidungs-Datei unter
  `docs/entscheidungen/NNNN-<kurzname>.md`: Was wurde entschieden, warum, und
  was folgt daraus. Die Datei wird mit dem Rest des Durchgangs gespeichert.
- Wird eine frühere Entscheidung umgeworfen, bekommt sie einen neuen
  Merkzettel. Der alte bleibt stehen und bekommt nur die Zeile
  `Ersetzt durch: NNNN`; sein Text wird nie geändert.
- Das Kind bekommt dazu höchstens einen Satz mit einem Bild (zum Beispiel
  „ein Merkzettel, warum wir es so gebaut haben“) und keine Frage.
- Die AGENTS.md-Vorlage aus `werkstatt-einrichten` nennt den Ordner, damit
  andere Skills die Entscheidungen lesen.

## Acceptance criteria

- [ ] `plan-pruefen` schreibt eine Entscheidungs-Datei, wenn eine
      Entscheidung die drei Bedingungen erfüllt, und sonst keine.
- [ ] Eine umgeworfene Entscheidung bekommt einen neuen Merkzettel, der
      alte nur die Zeile `Ersetzt durch: NNNN`.
- [ ] Der Ordner `docs/entscheidungen/` ist in der AGENTS.md-Vorlage
      genannt.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
