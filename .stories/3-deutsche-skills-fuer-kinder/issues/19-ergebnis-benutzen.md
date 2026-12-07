Label: ready-for-agent
Blocked by: 18

# 19: Nach dem Bauen sagen, wie man das Ergebnis benutzt

## What to build

Der Bericht von `bauen` war im Probelauf gut, aber dem User fehlte das
Wichtigste (Notizen Punkt 8, siehe `artifacts/13-probelauf/notizen.md`): Was
kann ich mit dem Ergebnis anfangen, wo liegt es, und wie benutze ich es?

Direkt nach dem kurzen Rückblick des Abschluss-Berichts (und damit vor der
Schluss-Nachricht „Fertig mit bauen. …“) kommt eine eigene Nachricht ohne
Frage, wie es der Bauplan für die Nachrichten im langen Bericht verlangt
(„Aufbau jedes Skills“):

- wo das Ergebnis liegt (Ordner oder Datei),
- wie das Kind es öffnet oder startet, in einfachen Schritten,
- als Aussage, nicht als Frage: „Wenn du magst, starte ich es für dich.
  Schreib dann einfach: starte es.“

Die einzige Frage bleibt das Angebot am Schluss.

## Acceptance criteria

- [ ] Der Abschluss-Bericht von `bauen` enthält diese Nachricht vor „Fertig
      mit bauen“.
- [ ] Die Nachricht hat keine Frage; das Angebot zum Starten ist eine
      Aussage.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
