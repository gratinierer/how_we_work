Label: ready-for-agent

# 18: Immer automatisch branch anlegen und speichern

## What to build

Im Probelauf hat Petterson mehrmals gefragt, ob er einen branch anlegen oder
einen commit machen soll (Notizen Punkt 4 und 7, siehe
`artifacts/13-probelauf/notizen.md`). Das Kind soll diese Fragen nie mehr
sehen. Jeder Skill legt den branch eines Vorhabens selbst an und speichert
selbst, sobald es etwas zu speichern gibt.

- `vorhaben-starten` legt den branch `<n>-<kurzname>` immer selbst an, ohne
  Auswahl „neuer branch oder hier speichern“.
- Kein Skill fragt mehr „Soll ich … speichern?“ oder „Soll ich die
  Sicherheits-Regeln jetzt speichern?“. Er speichert und sagt in einem
  kurzen Satz, dass er gespeichert hat (Speicherpunkt-Bild beim ersten Mal).
- `docs/regeln/commit-regeln.md` (Vorlage in `werkstatt-einrichten`) wird
  dadurch einfacher: keine Wahlmöglichkeiten mehr, nur die eine Regel.
- Gespeichert werden weiter nur die Dateien, die der Skill selbst geändert
  hat, mit Namen, nie alles auf einmal.
- Hochladen (push) passiert weiter nur, wenn das Kind darum bittet
  (SECURITY_RULES rule 3).

## Acceptance criteria

- [ ] Kein Skill und keine Regel-Vorlage enthält noch eine Frage, ob ein
      branch angelegt oder ob gespeichert werden soll.
- [ ] `vorhaben-starten` legt den branch selbst an.
- [ ] `commit-regeln.md` beschreibt nur noch den einen festen Weg.
- [ ] Kein Skill pusht ungefragt.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
