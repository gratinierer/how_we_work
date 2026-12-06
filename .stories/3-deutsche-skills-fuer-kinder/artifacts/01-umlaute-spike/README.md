# 01 — Spike: Umlaute in Skill-Namen

Kontext-Zeiger. Der vollständige Spike-Bericht mit Befehlen, Ausgaben und den
Test-Skills liegt auf dem lokalen Branch **`proto/3-01-umlaute-spike`**
(Commit `2c49968`, Ordner `spike-umlaute/`), nicht gepusht.

## Frage

Dürfen deutsche Skill-Bezeichner Umlaute und ß enthalten (`plan-prüfen`,
`geschichte-schließen`) oder müssen sie ASCII bleiben (`plan-pruefen`)?
Gleiches für erzeugte Datei- und Ordnernamen (`prüfung.md`).

## Ergebnis

**Claude Code 2.1.337 (getestet, headless, `--model haiku`):** Umlaute und ß
funktionieren vollständig.

- Das Modell listet `plan-prüfen`, `plan-pruefen`, `geschichte-schließen`.
- `claude -p "/plan-prüfen"` → Marker `BLAUWAL`; `/plan-pruefen` → `ZITRONE`;
  `/geschichte-schließen` → `FEUERDRACHE`. Auch NFD-Eingabe
  (`u` + kombinierendes Trema) trifft `plan-prüfen`.
- Natürliche Bitte („Bitte führe den plan-prüfen check aus.“) → Skill-Tool
  mit `{"skill":"plan-prüfen"}`, Antwort `BLAUWAL`; ebenso für
  `geschichte-schließen`.
- Doku <https://code.claude.com/docs/en/skills>, „Characters a skill name
  can't hold“: verboten sind nur Steuer- und unsichtbare Zeichen,
  Richtungszeichen, ungewöhnliche Leerzeichen, `<` und `>`.

**Agent-Skills-Spezifikation** (<https://agentskills.io/specification>):
widersprüchlich. Tabelle: „Lowercase letters, numbers, and hyphens only.“;
Abschnitt `name`: „May only contain unicode lowercase alphanumeric characters
(`a-z`, `0-9`) and hyphens“. Der Referenz-Validator
(<https://github.com/agentskills/agentskills/blob/main/skills-ref/src/skills_ref/validator.py>)
erlaubt ausdrücklich Unicode: „Skill names support i18n characters (Unicode
letters) plus hyphens.“ (NFKC, `isalnum()`, kleingeschrieben) — `plan-prüfen`
und `geschichte-schließen` sind dort gültig.

**GitHub Copilot** (Doku, nicht getestet):
<https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-skills>
— „This must be lowercase, using hyphens for spaces.“ Liest auch
`.claude/skills`. Zu Umlauten nichts gesagt.

**Cursor** (Doku, nicht getestet): <https://cursor.com/docs/context/skills>
leitet auf <https://docs.grok.com/build/agents-window/skills> (Grok Build) um:
„Lowercase letters, numbers, and hyphens only. Must match the parent folder
name.“ Liest auch `.claude/skills/` und `.cursor/skills/`. Zu Umlauten
nichts gesagt, eher ASCII gemeint.

**Tippen und Werkzeuge:** auf deutscher Tastatur problemlos; auf US- und
anderen Tastaturen nur über Tottasten/Compose/Option-Tasten, `ß` noch
schwerer. Das `/`-Menü vervollständigt, aber `/plan-pruefen` findet
`plan-prüfen` nicht. macOS legt Namen teils als NFD ab. `git status` zeigt
`prüfung.md` als `"pr\303\274fung.md"`, solange `core.quotepath` nicht
`false` ist (ausprobiert).

## Empfehlung

ASCII-Umschreibung (`ue`, `oe`, `ae`, `ss`) für Skill-Bezeichner sowie für
erzeugte Datei- und Ordnernamen: `plan-pruefen`, `geschichte-schliessen`,
`pruefung.md`. Umlaute bleiben im Text. Grund: in allen Quellen eindeutig
gültig, keine Tastatur-, NFC/NFD- oder Git-Anzeige-Stolpersteine; Claude Code
allein würde Umlaute zwar tragen, andere Agenten sind laut Doku unklar.
Alternative bei Umlauten: geht in Claude Code nachweislich; dann
`core.quotepath=false` über `setup-project` setzen.

**Urteil:** Namen ohne Umlaute (ASCII), Umlaute nur im Text. Entschieden vom User am 2026-12-06.
