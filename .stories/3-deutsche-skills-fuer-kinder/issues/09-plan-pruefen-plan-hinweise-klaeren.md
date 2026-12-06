Label: ready-for-agent
Blocked by: 08

# 09: `plan-pruefen`, `plan-hinweise-klaeren`

## What to build

Ein Kind tippt `/plan-pruefen <vorhaben>`. Ein anderes Modell als das, das
den Bauplan geschrieben hat, prüft Bauplan und Aufgaben. Das Ergebnis steht
in `plan-pruefung.md`. `plan-hinweise-klaeren` geht die Hinweise einzeln
mit dem Kind durch, Hinweis für Hinweis. Mit `allein` läuft beides ohne
Rückfragen und fragt nur, was ein Mensch entscheiden muss. Das sind
`review-story` und `address-story-review-findings` auf Deutsch.

## Acceptance criteria

- [ ] Die Vorlage für `plan-pruefung.md` ist deutsch:
  - die Statuswerte `offen`, `erledigt`, `bleibt-so`, `ersetzt` und
    `tipp`
  - die Achsen, `P<n>`, die Journal-Arten und Argumente aus der Tabelle
    „Feste Namen, die Agenten lesen“ im Bauplan
- [ ] Die Regel „wer schreibt, prüft nicht selbst“ bleibt (`Geschrieben:`)
      und wird dem Kind beim ersten Mal mit einem Bild erklärt.
- [ ] Jeder Hinweis kommt in einer eigenen Nachricht mit einer Auswahl.
      Die Ausgänge sind die aus der Namensliste.
- [ ] „So lassen“ fragt „Warum möchtest du es so lassen?“ und speichert die
      Antwort des Kindes.
- [ ] `plan-pruefen` bringt die übersetzten Hilfsdateien `MATERIALITY.md`
      (der Test hinter `tipp`), `rules-axis.md` und `next.md` mit;
      `plan-hinweise-klaeren` liest `MATERIALITY.md` von dort.
- [ ] Die Abschlussberichte beider Skills sind geteilt wie im Bauplan.
- [ ] `allein` ersetzt `auto`, mit denselben Grenzen.
- [ ] Die Regel, die bei einem veralteten Bauplan greift, steht nur im
      Agenten-Teil.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo läuft ein Durchlauf mit mindestens einem Hinweis.
