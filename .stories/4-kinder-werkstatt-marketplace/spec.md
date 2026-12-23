# 4-kinder-werkstatt-marketplace: spec

Label: ready-for-agent

Entschieden aus `story.md` (Rahmen und Clarifications). Es gab keine
Unsicherheiten, also keine Probestücke.

## Problem Statement

Die deutsche Kinder-Werkstatt aus Story #3 ist fertig, aber niemand kann sie
einfach bekommen. Das öffentliche Repo `agentisch_arbeiten_fuer_11jaehrige`
ist leer, es gibt keine Installation und keine Anleitung. Wer die Skills
haben will, müsste einen Ordner von Hand kopieren. Das ist für Kinder und
Laien eine Hürde, bevor es überhaupt losgeht.

## Solution

Das Repo ist zugleich ein Plugin-Marketplace. Mit zwei Befehlen kommen alle
17 Skills in Claude Code, Codex oder Copilot CLI. Eine kurze deutsche README
zeigt für jedes Programm die zwei Befehle und den ersten Schritt. Danach
führt `werkstatt-einrichten` durch den Rest.

## User Stories

1. Als Kind möchte ich die Werkstatt mit zwei Befehlen installieren, damit
   ich schnell mit meiner Idee anfangen kann.
2. Als Erwachsener ohne Technik-Wissen möchte ich in der README lesen, was
   die Werkstatt ist, damit ich entscheiden kann, ob sie zu meinem Kind
   passt.
3. Als Nutzer von Claude Code möchte ich das Repo als Marketplace
   hinzufügen, damit ich nichts kopieren muss.
4. Als Nutzer von Codex möchte ich dasselbe Repo hinzufügen, damit ich kein
   anderes Programm brauche.
5. Als Nutzer von Copilot CLI möchte ich dasselbe Repo hinzufügen, damit ich
   kein anderes Programm brauche.
6. Als Erwachsener möchte ich in Claude Code die Werkstatt nur für ein
   Projekt installieren, damit meine eigenen Projekte bleiben, wie sie sind.
7. Als Nutzer von Codex oder Copilot CLI möchte ich vorher wissen, dass die
   Installation für den ganzen Rechner gilt, damit mich das nicht
   überrascht.
8. Als Kind möchte ich nach der Installation genau einen ersten Schritt
   sehen, damit ich weiß, was ich eintippe.
9. Als Kind möchte ich, dass `/vorhaben-starten` auch nach der Installation
   als Plugin eine leere Plan-Prüfung anlegt, damit mein Vorhaben
   vollständig ist.
10. Als Agent in einem eingerichteten Projekt möchte ich in den Regeln nur
    Verweise finden, die auch bei einer Plugin-Installation stimmen, damit
    ich nicht ins Leere suche.
11. Als Nutzer möchte ich nach einem Push die neue Fassung über den normalen
    Update-Befehl bekommen, damit ich keine Versionsnummern verfolgen muss.
12. Als Nutzer möchte ich wissen, unter welcher Lizenz die Werkstatt steht,
    damit ich sie weitergeben darf.
13. Als Matt Pocock möchte ich, dass mein Copyright-Vermerk mit den
    abgeleiteten Skills mitkommt, damit die MIT-Lizenz eingehalten ist.
14. Als Nutzer eines anderen Agenten möchte ich einen Hinweis auf einen
    zweiten Weg finden, damit ich es wenigstens versuchen kann.
15. Als Betreuer der Werkstatt möchte ich, dass `scripts/pruefen` kaputte
    oder widersprüchliche Plugin-Dateien meldet, damit kein Push die
    Installation zerstört.
16. Als Betreuer möchte ich, dass `scripts/pruefen` neue feste Pfade in den
    Installationsordner meldet, damit derselbe Fehler nicht wiederkommt.
17. Als Betreuer möchte ich, dass vor dem Veröffentlichen nach persönlichen
    Angaben gesucht wird, damit nichts Privates öffentlich wird.

## Implementation Decisions

### Marketplace und Plugin

- Beide Dateien liegen in `.claude-plugin/` im obersten Ordner von
  `kinder-werkstatt/`. Claude Code, Codex CLI und Copilot CLI lesen dieselben
  Dateien; es gibt keine zweite Fassung für Codex oder Copilot.
- Der Marketplace heißt `kinder-werkstatt`, das eine Plugin darin
  `werkstatt`. Der Installationsname ist also `werkstatt@kinder-werkstatt`.
- Die Quelle des Plugins ist das Repo selbst. Die Skills bleiben in
  `.claude/skills/`, damit ein geklontes Repo ohne Installation
  funktioniert. Der getestete Aufbau (Probe vom 2026-12-23):

  ```json
  { "name": "kinder-werkstatt",
    "owner": { "name": "<Name aus der LICENSE von how_we_work>" },
    "plugins": [ { "name": "werkstatt", "source": "./", "description": "…" } ] }
  ```

  ```json
  { "name": "werkstatt", "description": "…", "license": "MIT",
    "skills": ["./.claude/skills/"] }
  ```

- Keine der Dateien hat ein Feld `version`: Jeder Push gilt als neue Fassung
  (Q5).
- Die Befehle in den Texten an das Kind bleiben ohne Präfix (Korrektur des
  Users zum Aufruf).

### Verweise in den Skills

- Kein Skill und keine Vorlage nennt mehr den Pfad `.claude/skills/…`. Als
  Plugin liegen die Skills außerhalb des Projekts.
- Ein Skill verweist auf die Hilfsdatei eines anderen Skills relativ zu
  seinem eigenen Ordner (`../<skill>/<datei>`), wie es `bauen` und
  `code-pruefen` schon tun.
- Die Vorlage der Vorhaben-Ablage wird ins Projekt kopiert, dort stimmt kein
  relativer Pfad. Sie nennt die Hilfsdatei darum nur mit Namen und Skill.

### README und Lizenz

- Die README ist deutsch, kurz und in der Sprache der Werkstatt: was es ist,
  was man braucht, Installation je Programm, erster Schritt, Lizenz.
- Für Claude Code zeigt sie die Installation nur für das eine Projekt
  (Marketplace und Plugin mit Projekt-Geltung). Für Codex und Copilot CLI
  sagt sie, dass die Installation für den ganzen Rechner gilt (Q4).
- Der erste Schritt ist je Programm so geschrieben, wie das Programm Skills
  aufruft: `/werkstatt-einrichten` in Claude Code,
  `/werkstatt:werkstatt-einrichten` in Copilot CLI,
  `$werkstatt-einrichten` in Codex. Die Abnahme hat gezeigt, dass Copilot CLI
  einen Befehl mit Text dahinter nur mit Präfix kennt; die README sagt das.
- Für Codex sagt die README zusätzlich: Steht in einer Nachricht ein Befehl
  mit `/`, schreibt man in Codex stattdessen `$`. Die Texte an das Kind
  bleiben, wie sie sind.
- Sie nennt je Programm den Befehl, der die neueste Fassung holt.
- Für andere Agenten nennt sie `npx skills add` in einem Satz, als nicht
  getestet.
- Eine `LICENSE` im obersten Ordner: MIT, Jahr und Name wie in der `LICENSE`
  von `how_we_work` (Q1). Der Vermerk zu Matt Pocock bleibt bei den Skills;
  die README nennt beides.

### Sicherheit

- Rule 3 wird eng erweitert (Q2): Erlaubt sind zusätzlich die Adresse des
  Ziel-Repos in dessen README und der Name des Lizenzgebers in `LICENSE` und
  im `owner` der Marketplace-Datei, und die Adresse eines fremden
  Open-Source-Projekts in einer Quellenangabe (Entscheidung des Users zu R6).
  Der Herkunfts-Vermerk behält darum seinen Link auf ponytail. Die
  Installationsbefehle brauchen den Besitzer-Teil der Adresse.
  Rule 5 nimmt dieselben Adressen aus (Entscheidung des Users zu C5).
  `Last reviewed` ändert nur der User.
- Vor dem Push wird der ganze Inhalt nach persönlichen Angaben durchsucht
  (rules 1, 3 und 5). Die E-Mail-Adresse in den zwei vorhandenen Commits hat
  der User freigegeben (Q3).

### Veröffentlichen und Abnahme

- Quelle bleibt `kinder-werkstatt/`. Nach einem Code-Review ohne offene
  Befunde wird der Inhalt mit gleichen Pfaden ins Ziel-Repo kopiert, dort auf
  `main` committet und ohne weitere Nachfrage gepusht (Q6; am 2026-12-23 beim
  Start von `/deliver` bestätigt). Commits in `how_we_work` bleiben lokal.
- Die Aufgaben zum Veröffentlichen und zur Abnahme laufen deshalb nicht im
  Bau-Lauf, sondern danach.
- Die Abnahme braucht in jedem Programm eine angemeldete Sitzung. Sie läuft
  in Claude Code und Copilot CLI. Codex CLI hat der User am 2026-12-23
  herausgenommen („codex lassen wir“): Dort sind nur Installation und Update
  getestet.
- Was die Abnahme in den Profilen des Users installiert, entfernt sie danach
  wieder.

## Testing Decisions

- Ein guter Test prüft das Verhalten von außen: Ordner hinein, Meldungen und
  Exit-Code heraus.
- Es gibt genau eine Naht, und sie besteht schon: `scripts/pruefen` in
  `kinder-werkstatt/`, das `scripts/check` mitlaufen lässt. Vorbild sind die
  Beispiel-Ordner unter `tests/pruefen/` mit ihrer Datei `erwartet`.
- Neu geprüft, je mit einem Beispiel für den Fehlerfall:
  - Beide Plugin-Dateien sind da und gültiges JSON.
  - Der Name des Plugins ist in beiden gleich.
  - Der Skills-Ordner aus der Plugin-Datei existiert im Repo.
  - Keine der Dateien hat ein Feld `version`.
  - Kein Skill nennt den Pfad `.claude/skills/`.
- JSON liest ein echter Parser aus dem devcontainer (Node), ohne neue
  Abhängigkeit und ohne Netz.
- Die Installation in den drei Programmen ist kein automatischer Test, weil
  sie Netz und Anmeldung braucht. Sie gehört zum Veröffentlichen, der Lauf
  der Skills in einer Sitzung zur Abnahme.

## Out of Scope

- Eintrag in offizielle Marketplaces von Anthropic, OpenAI oder GitHub
- Getestete Unterstützung für Cursor, Gemini CLI und andere
- Die Befehle in den Texten an das Kind umschreiben
- Die englischen Skills von `how_we_work` als Marketplace
- Film, Erklärseiten und Logo
- Neue Skills oder geänderte Abläufe
- Automatisches Kopieren zwischen den beiden Repos
- Eigene Versionsnummern

## Further Notes

- Probe vom 2026-12-23 mit lokaler Kopie und Wegwerf-Profilen: Der Aufbau
  oben ließ sich in Claude Code, Codex CLI 0.170.0 und Copilot CLI 1.0.116
  installieren. Claude Code zeigte alle 17 Skills. Weil das ganze Repo
  mitkommt, kam auch der Vermerk zu Matt Pocock mit.

### Exceptions

- R6: rule 3, 2026-12-23, Quellenangaben zu fremden Open-Source-Projekten
  dürfen deren Adresse nennen; die zwei vorhandenen Commits im Ziel-Repo
  bleiben, wie sie sind.
