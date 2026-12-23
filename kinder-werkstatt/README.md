# Kinder-Werkstatt

Du hast eine Idee für ein Programm, zum Beispiel ein kleines Spiel? Hier baust
du sie Schritt für Schritt, zusammen mit einem KI-Agenten. Ein KI-Agent ist ein
Programm, mit dem du schreibst und das für dich Dateien anlegt und Code
schreibt.

Die Werkstatt besteht aus 17 Skills. Ein Skill ist wie ein Rezept: Er sagt dem
Agenten, wie er bei einem Schritt vorgehen soll. Erst beschreibt ihr die Idee,
dann macht ihr einen Plan, dann wird gebaut und geprüft.

Die Werkstatt ist für Kinder ab etwa 11 Jahren und für Erwachsene ohne
Technik-Wissen. Alles ist auf Deutsch.

## Was du brauchst

- Eines dieser Programme, fertig installiert und angemeldet: Claude Code,
  Codex CLI oder Copilot CLI. Lass dir dabei von einem Erwachsenen helfen.
- Git. Das Programm merkt sich jeden Stand deiner Arbeit.
- Internet.

## Installieren

Leg einen neuen, leeren Ordner für dein Projekt an und öffne darin ein
Terminal. Das ist das Fenster, in das man Befehle tippt. Du musst dieses Repo
nicht herunterladen.

Such dann dein Programm aus und gib die zwei Befehle nacheinander ein.

### Claude Code

```bash
claude plugin marketplace add gratinierer/agentisch_arbeiten_fuer_11jaehrige --scope project
claude plugin install werkstatt@kinder-werkstatt --scope project
```

Die Werkstatt gilt dann nur für diesen einen Ordner. Für ein neues Projekt gibst
du die Befehle dort noch einmal ein.

### Codex CLI

```bash
codex plugin marketplace add gratinierer/agentisch_arbeiten_fuer_11jaehrige
codex plugin add werkstatt@kinder-werkstatt
```

Die Werkstatt gilt dann für den ganzen Rechner, also auch für andere Projekte.

**Wichtig in Codex:** Steht in einer Nachricht ein Befehl mit `/` am Anfang,
schreibst du stattdessen `$`. Aus `/vorhaben-starten` wird
`$vorhaben-starten`. Das Installieren in Codex ist getestet, das Arbeiten mit
den Skills dort noch nicht.

### Copilot CLI

```bash
copilot plugin marketplace add gratinierer/agentisch_arbeiten_fuer_11jaehrige
copilot plugin install werkstatt@kinder-werkstatt
```

Die Werkstatt gilt dann für den ganzen Rechner, also auch für andere Projekte.

**Wichtig in Copilot:** Steht in einer Nachricht ein Befehl mit `/` am Anfang,
schreibst du hinter das `/` noch `werkstatt:`. Aus `/vorhaben-starten` wird
`/werkstatt:vorhaben-starten`.

### Andere Agenten

Für andere Agenten kannst du
`npx skills add gratinierer/agentisch_arbeiten_fuer_11jaehrige` versuchen; das
ist nicht getestet.

## Dein erster Schritt

Starte das Programm in deinem Ordner: `claude`, `codex` oder `copilot`. War es
schon offen, schließ es und starte es neu. Dann schreib:

- in Claude Code: `/werkstatt-einrichten`
- in Codex CLI: `$werkstatt-einrichten`
- in Copilot CLI: `/werkstatt:werkstatt-einrichten`

Der Agent fragt dich, wie er heißen soll. Danach sagt er dir, wie es
weitergeht.

## Die neueste Fassung holen

Öffne ein Terminal in deinem Projekt-Ordner, gib die Befehle für dein Programm
ein und starte es danach neu.

Claude Code:

```bash
claude plugin marketplace update kinder-werkstatt
claude plugin update werkstatt@kinder-werkstatt --scope project
```

Codex CLI:

```bash
codex plugin marketplace upgrade kinder-werkstatt
```

Copilot CLI:

```bash
copilot plugin marketplace update kinder-werkstatt
copilot plugin update werkstatt@kinder-werkstatt
```

## Lizenz

Die Werkstatt steht unter der [MIT-Lizenz](LICENSE). Du darfst sie benutzen,
ändern und weitergeben, wenn der Lizenztext dabei bleibt.

Einige Skills sind Bearbeitungen der Skills von Matt Pocock, auch unter der
MIT-Lizenz. Sein Vermerk steht in
[LIZENZ-mattpocock](.claude/skills/LIZENZ-mattpocock). Welche Skills das sind,
steht in [HERKUNFT.md](.claude/skills/HERKUNFT.md).
