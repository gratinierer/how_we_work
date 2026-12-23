# Abnahme: Notizen

2026-12-23, Claude Code 2.1.357 und Copilot CLI 1.0.116 (hat sich während der
Tests selbst auf 1.0.129 aktualisiert). In beiden: Plugin von GitHub
installiert, leerer Ordner, `werkstatt-einrichten`, dann `vorhaben-starten`
mit der Idee „Würfel für das Terminal“. Die Antworten gab ein Agent, meist
„OK“. Ein Kind hat nicht mitgemacht.

| Prüfung | Claude Code | Copilot CLI |
|---|---|---|
| Einrichten bis zum Commit | ja | ja |
| Vorhaben mit branch `1-terminal-wuerfel` und Commit | ja | ja |
| `plan-pruefung.md` gleich der Vorlage | ja | ja |
| `/vorhaben-starten "…"` ohne Präfix | ja | nein: `Unknown command` |
| `/werkstatt:vorhaben-starten "…"` | ja | ja |
| `/werkstatt-einrichten` ohne Text dahinter | ja | ja, ergänzt das Präfix selbst |

- Folge: Die README erklärt das Präfix für Copilot CLI.
- `werkstatt-einrichten` lässt sich in Copilot CLI nicht mit `copilot -p`
  starten, weil der Skill nur vom Menschen gestartet werden darf.
- Codex CLI: nur Installation und Update getestet, keine Sitzung.
- Die Testinstallationen sind aus beiden Profilen entfernt.
