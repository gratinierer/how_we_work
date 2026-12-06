Label: ready-for-agent

# 04: Grundgerüst und Prüf-Skript

## What to build

Im Unterordner `kinder-werkstatt/` dieses Repos, aufgebaut wie das spätere
Ziel-Repo `agentisch_arbeiten_fuer_11jaehrige`, entsteht das Grundgerüst,
auf dem alle weiteren Skills aufsetzen:

- der eine Prüfbefehl `scripts/pruefen` mit allen Prüfungen, die der
  Bauplan unter „Testing Decisions“ nennt,
- der Herkunfts-Vermerk (`how_we_work` Commit `f6dad8d`, je Skill sein
  englisches Vorbild),
- die MIT-Lizenz von Matt Pocock,
- `auswahl-frage` als erster Skill, mit den festen Formeln.

Danach kann jede weitere Aufgabe einen Skill hinzufügen, und
`scripts/pruefen` sagt sofort, ob er die Regeln einhält.

## Acceptance criteria

- [ ] `scripts/pruefen` läuft offline. Es zeigt bei Erfolg nichts und bei
      einem Fehler nur, was falsch ist (CODING_STANDARDS 2, 3, 5).
- [ ] Das Skript meldet jeden dieser Fehler, getestet mit kleinen
      Beispiel-Skills, die absichtlich falsch sind:
  - `name:` ist ungleich dem Ordnernamen
  - ein Name, Ordner oder Dateiname ist nicht ASCII
  - `gh`, `gh issue` oder GitHub kommt vor (außer im Herkunfts-Vermerk)
  - ein Verweis zeigt auf einen Skill außerhalb der festen Liste der 17
    deutschen Namen (ein Name der Liste, dessen Ordner noch fehlt, ist
    erlaubt)
  - eine englische Formel kommt vor (`(recommended)`, „Reply with the
    number“, „Shall we continue“)
  - eine Kind-Nachricht hat mehr als eine nummerierte Liste oder mehr als
    ein Fragezeichen
- [ ] Der Herkunfts-Vermerk und die MIT-Lizenz liegen neben den Skills und
      verweisen aufeinander.
- [ ] `auswahl-frage` übersetzt `decision-form`, mit den Formeln
      `(mein Vorschlag)`, „Welche Nummer nimmst du?“, „Ich verstehe das
      so: …“ und „Warum möchtest du es so lassen?“. Die Regel, dass es nur
      eine nummerierte Liste pro Nachricht gibt, steht darin.
- [ ] `kinder-werkstatt/scripts/pruefen` läuft auf dem echten Stand ohne
      Fehler, und `scripts/check` dieses Repos ruft es auf.
- [ ] Nichts darin lässt die Person oder den Rechner erkennen
      (SECURITY_RULES rule 5).
