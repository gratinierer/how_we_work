Label: ready-for-agent
Blocked by: 18

# 19: Nach dem Bauen sagen, wie man das Ergebnis benutzt

## What to build

Der Bericht von `bauen` war im Probelauf gut, aber dem User fehlte das
Wichtigste (Notizen Punkt 8, siehe `artifacts/13-probelauf/notizen.md`): Was
kann ich mit dem Ergebnis anfangen, wo liegt es, und wie benutze ich es?

Vor der Schluss-Nachricht „Fertig mit bauen. …“ kommt eine eigene Nachricht:

- wo das Ergebnis liegt (Ordner oder Datei),
- wie das Kind es öffnet oder startet, in einfachen Schritten,
- ein Angebot, es gleich für das Kind zu starten.

## Acceptance criteria

- [ ] Der Abschluss-Bericht von `bauen` enthält diese Nachricht vor „Fertig
      mit bauen“.
- [ ] Die Nachricht hat höchstens eine Frage.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
