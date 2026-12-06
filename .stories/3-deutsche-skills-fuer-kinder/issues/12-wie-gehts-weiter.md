Label: ready-for-agent
Blocked by: 11

# 12: `wie-gehts-weiter`

## What to build

Ein Kind tippt `/wie-gehts-weiter` oder `/wie-gehts-weiter 4`. Der Agent
liest die Dateien des Vorhabens und sagt in einer Nachricht, wo es steht
und was als Nächstes kommt. Dann fragt er: „Sollen wir gleich
weitermachen?“ Ohne Nummer nimmt er sie aus dem Branch-Namen `<n>-`. Das
ist `whats-next` auf Deutsch.

## Acceptance criteria

- [ ] Jeder Stand der Kette führt zum richtigen nächsten deutschen Skill:
  - keine Idee
  - Unklares offen
  - kein Bauplan
  - keine Aufgaben
  - nicht geprüft
  - Hinweise offen
  - gebaut
  - fertig
- [ ] Der Skill liest nur und schreibt nichts.
- [ ] Die Antwort ist eine Nachricht mit genau einer Frage.
- [ ] `scripts/pruefen` läuft ohne Fehler.
- [ ] Im Test-Repo stimmt die Antwort für mindestens drei verschiedene
      Stände.
