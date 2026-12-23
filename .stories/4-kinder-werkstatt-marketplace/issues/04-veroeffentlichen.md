Label: ready-for-human
Blocked by: 01, 02, 03

# 04: Veröffentlichen

Läuft nach dem Bau-Lauf, wenn das Code-Review von 01 bis 03 keinen offenen
Befund mehr hat. Der User hat den Push auf `main` des Ziel-Repos ohne weitere
Nachfrage freigegeben (`story.md`, Q6). Ein Agent darf die Aufgabe erledigen;
`ready-for-human` hält sie nur aus dem Bau-Lauf heraus.

## What to build

Das öffentliche Repo `agentisch_arbeiten_fuer_11jaehrige` enthält den
geprüften Stand von `kinder-werkstatt/` und lässt sich von GitHub als
Marketplace hinzufügen.

## Acceptance criteria

- [ ] Am Ende enthält das Ziel-Repo genau den Inhalt von `kinder-werkstatt/`, mit
      gleichen Pfaden, und `scripts/pruefen` läuft dort ohne Fehler.
- [ ] Vor dem Push findet eine Suche nach persönlichen Angaben und
      Geheimnissen nichts außer dem, was `SECURITY_RULES.md` erlaubt.
- [ ] Jeder Commit auf `main` hat einen deutschen Betreff und den Trailer
      `Assisted-by: AI`, und er ist gepusht.
- [ ] Mit Wegwerf-Profilen lässt sich das Plugin von GitHub in allen drei
      Programmen installieren.
- [ ] Veröffentlicht wird in zwei Pushes: zuerst alles außer der README, nach
      der Installation in den Wegwerf-Profilen dann die README. Der
      Update-Befehl aus der README holt sie in jedem Programm.
