# 4-kinder-werkstatt-marketplace

Authored: 2026-12-23 by claude-opus-5-6

GitHub issue: [#4](https://github.com/gratinierer/how_we_work/issues/4)

**Goal:** Die deutsche Kinder-Werkstatt aus Story #3 lässt sich als
Plugin-Marketplace direkt aus dem GitHub-Repo
`agentisch_arbeiten_fuer_11jaehrige` installieren.

## Frame

**Reading:** Die Kinder-Werkstatt ist fertig, aber niemand außer uns kann sie
einfach benutzen: Das GitHub-Repo `agentisch_arbeiten_fuer_11jaehrige` ist
leer, und eine Installation gibt es nicht. Diese Story macht das Repo zum
Plugin-Marketplace. Wer Claude Code, Codex oder Copilot CLI hat, installiert
die 17 Skills mit zwei Befehlen und kann mit dem Einrichten loslegen.
Zielgruppe sind Kinder ab etwa 11 und Laien, beim Installieren oft mit einem
Erwachsenen daneben.

**Touches:** FE: none. BE: none. Infra: das öffentliche GitHub-Repo, erster
Push. Data: none. Security: Das Repo wird öffentlich lesbar, also vorher auf
persönliche Angaben prüfen; `SECURITY_RULES.md` Regel 3 bekommt eine enge
Ausnahme.

**In:**
- `.claude-plugin/marketplace.json` und `plugin.json`, eine Quelle für alle
  drei Programme, ohne Versionsnummer: Jeder Push gilt als neue Fassung.
  `owner` ist der Name aus der `LICENSE` von `how_we_work`.
- Die zwei festen Pfade auf `.claude/skills/plan-pruefen/…` (in
  `vorhaben-starten/SKILL.md` und `werkstatt-einrichten/vorhaben-ablage.md`)
  funktionieren auch als Plugin.
- Eine kurze deutsche README: was es ist, Installation je Programm, erster
  Schritt. Sie empfiehlt die Installation nur für das eine Projekt, wo das
  Programm das kann, und sagt es dazu, wo es nicht geht.
- Eine `LICENSE` für die eigenen Teile: MIT, derselbe Name wie in
  `how_we_work`. Der Vermerk zu Matt Pocock bleibt.
- `SECURITY_RULES.md` Regel 3 erlaubt zusätzlich die Adresse des Ziel-Repos
  in dessen README und den Lizenz-Namen in `LICENSE` und `marketplace.json`.
- `scripts/pruefen` prüft auch die zwei JSON-Dateien.
- Geändert wird in `kinder-werkstatt/`, danach wird ins Ziel-Repo kopiert,
  dort auf `main` committet und ohne weitere Nachfrage gepusht.
- Abnahme: Installation von GitHub in allen drei Programmen, dort jeweils
  `werkstatt-einrichten` und `vorhaben-starten` gestartet.

**Out:**
- Eintrag in offizielle Marketplaces von Anthropic, OpenAI oder GitHub
- Cursor, Gemini CLI und andere; die README nennt höchstens
  `npx skills add` als ungetesteten Weg
- Die Befehle in den Texten an das Kind umschreiben: Sie bleiben ohne Präfix
- Die englischen Skills von `how_we_work` als Marketplace
- Film, Erklärseiten und Logo
- Neue Skills oder geänderte Abläufe
- Automatisches Kopieren zwischen den beiden Repos
- Eigene Versionsnummern

**Uncertainties:** none

## Clarifications

Ursprüngliche Anfrage (2026-12-23): „wenn wir das ganze als skill marketplace
in github abieten wollen, wie geht das für die gängistens Agenten am
einfachsten?“ Dann: „es gibt eine einfachere methode direkt aus dem repo über
eine json-file, das habe ich in einem anderen Projekt gesehen...“

Vorab getestet (2026-12-23), mit einer lokalen Kopie und Wegwerf-Profilen:
Mit `source: "./"` und `"skills": ["./.claude/skills/"]` installieren Claude
Code, Codex CLI 0.170.0 und Copilot CLI 1.0.116 das Plugin aus derselben
`.claude-plugin/marketplace.json`. Claude Code zeigt alle 17 Skills. In
Codex und Copilot wurde nur die Installation geprüft, keine Sitzung.

### Korrekturen

Der Entwurf nannte zwei Unsicherheiten, beide als spike:

- **Aufruf der Skills als Plugin** (klappt `/vorhaben-starten` ohne Präfix?)
  → „funktioniert, das weiß ich“. Verstanden als: Der Aufruf klappt ohne
  Präfix, darum bleiben die rund 50 Stellen in den Texten, wie sie sind. Die
  Abnahme prüft es noch einmal.
- **Laufen die Skills in Codex und Copilot, samt Hilfsdateien und
  Helfer-Agenten?** → „ja, das geht“. Auch das prüft die Abnahme.

### Grill-Runde

- **Q1 Name in der Lizenz:** MIT mit demselben Namen wie in `how_we_work`?
  → ja
- **Q2 GitHub-Name in der README:** Regel 3 eng um die Adresse des
  Ziel-Repos erweitern, `owner` nur „Kinder-Werkstatt“? → `owner` kann der
  Name aus der Lizenz sein. Der Ausnahme wurde nicht widersprochen; sie
  umfasst damit auch diesen Namen.
- **Q3 E-Mail in den Commits:** Die zwei vorhandenen Commits im Ziel-Repo
  enthalten eine E-Mail-Adresse, die mit dem Push sichtbar wird. In Ordnung,
  wenn es ein Alias ist? → ja, die Commits bleiben, wie sie sind.
- **Q4 Wo installiert wird:** Empfiehlt die README die Installation nur für
  das eine Projekt, wo es geht? → ja
- **Q5 Updates:** Jeder Push gilt als neue Fassung, ohne Versionsnummern?
  → ja
- **Q6 Pushen:** Push als Teil der Story, mit Nachfrage direkt davor? →
  „nein, einfach pushen, gleich nach main (mergen)“. Verstanden für das
  Ziel-Repo, um das die Frage ging. Der Branch dieser Story in `how_we_work`
  folgt weiter `commit-policy.md`.
- **Q7 Titel und Ordner:** → ja
