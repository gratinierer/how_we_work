Label: ready-for-agent

# 01: Als Plugin installierbar

## What to build

`kinder-werkstatt/` ist ein Plugin-Marketplace: Wer den Ordner in Claude Code,
Codex CLI oder Copilot CLI als Marketplace hinzufügt, kann
`werkstatt@kinder-werkstatt` installieren und bekommt alle 17 Skills.
`scripts/pruefen` meldet, wenn die Plugin-Dateien kaputt sind oder sich
widersprechen. Aufbau und Namen stehen in `spec.md`, „Marketplace und
Plugin“; die Naht in „Testing Decisions“.

## Acceptance criteria

- [ ] Marketplace- und Plugin-Datei sind da, im Aufbau aus `spec.md`, ohne
      Feld `version`, mit dem Namen aus der `LICENSE` als `owner`.
- [ ] `claude plugin validate` besteht (Warnungen zu README, Lizenz und Icon
      sind erlaubt).
- [ ] `scripts/pruefen` meldet auf Deutsch: eine fehlende Datei, ungültiges
      JSON, ungleiche Plugin-Namen, einen fehlenden Skills-Ordner und ein
      Feld `version`. Für jeden Fehlerfall gibt es ein Beispiel unter
      `tests/pruefen/`.
- [ ] Die vorhandenen Beispiele laufen unverändert weiter, und bei Erfolg
      bleibt `scripts/pruefen` still.
