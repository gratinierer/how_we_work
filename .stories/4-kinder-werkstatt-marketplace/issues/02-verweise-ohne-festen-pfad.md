Label: ready-for-agent

# 02: Verweise ohne festen Pfad

## What to build

Nach einer Installation als Plugin findet `vorhaben-starten` die Vorlage der
Plan-Prüfung, und die Regeln, die `werkstatt-einrichten` ins Projekt kopiert,
verweisen auf nichts, was es dort nicht gibt. `scripts/pruefen` meldet neue
feste Pfade. Siehe `spec.md`, „Verweise in den Skills“.

## Acceptance criteria

- [ ] `vorhaben-starten` verweist auf die Vorlage relativ zum eigenen
      Skill-Ordner.
- [ ] Die Vorlage der Vorhaben-Ablage nennt die Hilfsdatei nur mit Namen und
      Skill, ohne Pfad.
- [ ] `scripts/pruefen` meldet den Pfad `.claude/skills/` in jeder Datei
      eines Skills, mit einem Beispiel unter `tests/pruefen/`.
- [ ] Jede Datei, auf die ein Skill mit `../<skill>/<datei>` verweist, gibt es.
