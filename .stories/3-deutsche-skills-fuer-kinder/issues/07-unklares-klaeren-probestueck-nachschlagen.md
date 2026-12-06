Label: ready-for-agent
Blocked by: 06

# 07: `unklares-klaeren`, `probestueck-bauen`, `nachschlagen`

## What to build

Ein Kind tippt `/unklares-klaeren <vorhaben>`. Für jede offene Aufgabe mit
`Art:` baut der Agent ein Probestück (`probestueck-bauen`) oder schlägt
nach (`nachschlagen`). Er zeigt jedes Probestück einzeln und fragt jede
offene Wahl einzeln. Er schreibt die `## Antwort` und legt die Aufgabe in
`fertig/`. Das sind `de-risk`, `prototype` und `research` auf Deutsch. Das
Vorbild ist der Beispiel-Skill aus Ticket 02.

## Acceptance criteria

- [ ] `unklares-klaeren` baut auf dem Beispiel-Skill auf und hat diese
      Abweichungen aus dem Bauplan:
  - `idee-beschreiben` statt `rahmen-festlegen`
  - `## Idee`
  - `Folge fuer die Idee:` statt `Folge fuer den Rahmen:`
  - kein `by=auto`
  - kein Aufruf durch `deliver`
- [ ] `Art: ausprobieren` wird erst mit der Entscheidung des Kindes fertig.
      `Art: nachschlagen` wird ohne das Kind fertig.
- [ ] Ein Probestück mit mehreren offenen Wahlen wird eine Wahl pro
      Nachricht gefragt.
- [ ] Der Abschlussbericht ist geteilt:
  - zuerst ein Rückblick ohne Frage
  - dann je eine Nachricht pro Fund außerhalb des Auftrags
  - dann „Sollen wir gleich weitermachen?“
- [ ] `probestueck-bauen` nimmt seine Hilfsdateien mit (Logik und
      Oberfläche). Der Probebau liegt auf einem eigenen Branch, wird nicht
      gepusht, und ein Hinweis darauf steht unter `probestuecke/`.
- [ ] Jeder der drei Skills bringt seine übersetzte `agents/openai.yaml` mit.
- [ ] `nachschlagen` schreibt seine Ergebnisse als Datei ins Vorhaben.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo läuft der Durchlauf mit einer Aufgabe `ausprobieren`
      und einer Aufgabe `nachschlagen`.
