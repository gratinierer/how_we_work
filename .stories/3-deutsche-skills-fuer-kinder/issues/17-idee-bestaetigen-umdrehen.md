Label: ready-for-agent
Blocked by: 18

# 17: Idee bestätigen statt „Was möchtest du ändern?“

## What to build

In `idee-beschreiben` endet jede Nachricht über einen Teil der Idee mit „Was
möchtest du hier ändern?“. Der User möchte es umgekehrt (Notizen Punkt 3,
siehe `artifacts/13-probelauf/notizen.md`): „Wenn es so für dich passt,
schreib OK. Wenn du etwas ändern möchtest, schreib einfach deine Wünsche
auf.“ Ein „OK“ geht zum nächsten Punkt weiter.

## Acceptance criteria

- [ ] Keine Nachricht in `idee-beschreiben` fragt mehr „Was möchtest du hier
      ändern?“.
- [ ] Jede dieser Nachrichten endet mit dem neuen Satz, und „OK“ führt zum
      nächsten Punkt.
- [ ] `kinder-werkstatt/scripts/pruefen` ist grün.
