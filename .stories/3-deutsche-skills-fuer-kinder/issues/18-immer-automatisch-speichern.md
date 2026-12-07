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
  (`commit-regeln.md`: „Push nie, außer …“).
- **Auf einem branch ohne `<n>-`-Präfix** (zum Beispiel `main`) wechselt der
  Skill selbst auf den branch des Vorhabens, an dem er arbeitet, und legt ihn
  mit `git switch -c <n>-<kurzname>` an, wenn er fehlt. Das Vorhaben kennt
  der Skill wie bisher aus seinem Argument oder dem branch. Ist es so nicht
  eindeutig, darf er fragen, *welches Vorhaben* gemeint ist; das ist keine
  Frage nach branch oder commit. Die Auswahl „(a) bestehendes Vorhaben / (b)
  neues Vorhaben“ aus den Commit-Regeln und die Halte-Punkte „falscher
  branch, frag“ (zum Beispiel in `bauen`, `plan-pruefen`, `code-pruefen`
  und den beiden `*-hinweise-klaeren`) entfallen.
- **`ohne-commit` bleibt** als Argument, das das Kind von sich aus angeben
  kann. Gefragt wird danach nie; die Nachricht „Das Kind will nicht
  speichern“ bleibt nur für diesen Fall.
- **Umfang:** Der User schrieb „niemals rückfragen in allen Schritten“. Damit
  sind die Fragen nach branch und Speichern gemeint. Fragen nach einer echten
  Entscheidung über das Vorhaben (Name, Idee, Hinweise) bleiben.

## Acceptance criteria

- [ ] Kein Skill und keine Regel-Vorlage enthält noch eine Frage, ob ein
      branch angelegt oder ob gespeichert werden soll.
- [ ] `vorhaben-starten` legt den branch selbst an.
- [ ] `commit-regeln.md` beschreibt nur noch den einen festen Weg.
- [ ] Auf `main` oder einem anderen branch ohne `<n>-`-Präfix wechselt
      jeder Skill selbst auf den branch des Vorhabens.
- [ ] Kein Skill pusht ungefragt.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
