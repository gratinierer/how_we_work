# 3-deutsche-skills-fuer-kinder: map

## Destination

Eine fertige `spec.md` für die deutsche, kindgerechte Fassung der Skills:
Namen, Ton, Schreibweise und Nummerierung ohne GitHub sind entschieden, bereit
für `to-tickets`.

## Notes

- Rahmen und Clarifications: `story.md`.
- Ziel-Repo: `/workspaces/agentisch_arbeiten_fuer_11jaehrige`, abgeleitet
  von `how_we_work` Commit `f6dad8d`.
- Zielgruppe: Kinder ab etwa 11 Jahren; „du“, kurze Sätze, Alltagsbilder.
- Prototype-Tickets werden nur mit dem Urteil des Users entschieden.
- Vorgabe des Users (2026-12-06): ein Punkt nach dem anderen, mit genau einer klaren Frage an das Kind; auch feste Formeln wie `(recommended)` werden übersetzt.

## Decisions so far

<!-- one line per closed ticket: [title](issues/done/NN-*.md): gist -->

- [Umlaute in Skill-Namen](issues/done/01-umlaute-in-skill-namen-spike.md): Namen von Skills, Dateien und Ordnern in ASCII (`ue`/`oe`/`ae`/`ss`), Umlaute nur im Text.
- [Namen und Ton](issues/done/02-namen-und-ton-mockup.md): Werkstatt-Bild (Vorhaben, Bauplan, Aufgabe, Probestück, Hinweis), Namensliste mit `idee-beschreiben` für frame, überall eine Frage pro Nachricht, nur `Wer: agent`/`Wer: mensch`, `werkstatt-einrichten` entscheidet Standards selbst.
- [Nummerierung ohne GitHub](issues/done/03-nummerierung-ohne-github-skizze.md): nächste freie Nummer aus Ordnern und Branches, `(#n)` im Commit-Betreff, Prüfung auf doppelte Nummern beim Start und beim Abschluss, keine `Nummer:`-Zeile.

## Fog

- Wie `setup-project` Deutsch als führende Sprache festlegt (eine Zeile in
  `AGENTS.md`, eine Regel in jeder Vorlage oder beides), sobald Namen und
  Ton stehen.
- Wie der Probelauf als Abnahme aussieht (welche Beispiel-Idee, wo er
  dokumentiert wird), sobald die Skills spezifiziert sind.
