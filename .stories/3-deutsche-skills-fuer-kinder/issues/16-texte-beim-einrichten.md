Label: ready-for-agent
Blocked by: 18

# 16: Einfachere Texte beim Einrichten

## What to build

Vier Texte aus dem Probelauf werden so, wie der User es vorschlägt
(Notizen Punkt 1, 2, 5 und 6, siehe `artifacts/13-probelauf/notizen.md`):

- **Name (1):** Nach dem Vorschlag „Petterson“ fragt Petterson nicht „Wie
  soll ich heißen?“, sondern „Soll ich so heißen?“. Ein anderer Name kann
  einfach hingeschrieben werden.
- **Erste Idee (2):** Statt „Hast du eine Idee, schreib: /vorhaben-starten
  "deine Idee"“: „Jetzt können wir mit deiner ersten Idee loslegen. Schreib:
  /vorhaben-starten "Ich möchte …"“.
- **Sicherheits-Regeln (5):** Nicht „damit dein Rechner sicher bleibt“,
  sondern „damit dein Arbeitsergebnis sicher bleibt“, überall, wo die Regeln
  so erklärt werden.
- **Datum eintragen (6):** Wo das Kind gebeten wird, das heutige Datum in
  eine Regel-Datei einzutragen, kommt dazu: „Oder sag mir, dass ich das
  Datum eintragen soll.“ Auf dieses Wort hin trägt Petterson das Datum ein.
  Das gilt in `werkstatt-einrichten`, `plan-pruefen`, `code-pruefen` und
  `bauen`.

## Acceptance criteria

- [ ] Die vier Texte stehen in allen Skills so wie oben.
- [ ] Die Namens-Nachricht hat genau eine Frage („Soll ich so heißen?“).
      Die Nachrichten zur ersten Idee und zum Datum bleiben ohne Frage.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
