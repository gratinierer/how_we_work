# 3-deutsche-skills-fuer-kinder: spec

Label: ready-for-agent

Entschieden aus `story.md` (Rahmen, Clarifications, der Nachtrag nach
de-risk zur Identität des Haupt-Agenten) und aus den `## Answer`s der
Tickets 01–03 mit ihren Probestücken:
`artifacts/01-umlaute-spike/README.md` (Spike-Branch
`proto/3-01-umlaute-spike`), `artifacts/02-namen-und-ton/`
(`namensliste.md`, `bilder.md`, `beispiel-skill/SKILL.md`) und
`artifacts/03-nummerierung/skizze.md`.

## Problem Statement

Viele finden keinen Zugang zu den Skills und der Arbeitsweise von
`how_we_work`. Die Skills sind englisch, ihre Namen sind abstrakt
(`de-risk`, `to-spec`, `frame`), und eine Nachricht mischt oft viele
Informationen mit mehreren Fragen. Außerdem setzen sie GitHub voraus: ein
Konto, `gh` und Issues. Für ein Kind oder einen Erwachsenen ohne
Technik-Wissen sind das drei Hürden auf einmal: die fremde Sprache, die
abstrakten Begriffe und die Werkzeuge.

## Solution

Im Repo `agentisch_arbeiten_fuer_11jaehrige` gibt es eine deutsche Fassung
der Skills, geschrieben für Kinder ab etwa 11 Jahren und damit auch für
Erwachsene ohne Technik-Wissen verständlich. Das Repo ist eine **Werkstatt**:
Darin entstehen **Vorhaben**, für die man eine **Idee beschreibt**,
Unklares mit **Probestücken** klärt, einen **Bauplan** schreibt, ihn in
**Aufgaben** teilt, ihn prüfen lässt, baut und das Gebaute prüfen lässt.

Der Haupt-Agent hat einen Namen, den das Kind beim Einrichten selbst
aussucht (Vorschlag: Pettersson). Er spricht von sich als „ich“ und mit dem
Kind als „du“. Jede Nachricht bringt einen Punkt und endet mit höchstens
einer klaren Frage. Für Entscheidungen bekommt das Kind nummerierte
Antworten und schreibt nur die Nummer zurück. GitHub braucht niemand mehr:
Vorhaben werden im Repo selbst nummeriert.

## User Stories

1. Als Kind möchte ich die Skills auf Deutsch aufrufen können, damit ich
   verstehe, was ich tippe.
2. Als Kind möchte ich Skill-Namen, die sagen, was passiert
   (`unklares-klaeren` statt `de-risk`), damit ich den richtigen Schritt
   finde, ohne zu raten.
3. Als Kind möchte ich Skill-Namen ohne Umlaute, damit ich sie auf jeder
   Tastatur tippen kann und die Autovervollständigung sie findet.
4. Als Kind möchte ich dem Haupt-Agenten am Anfang einen Namen geben, damit
   er sich wie ein Helfer anfühlt und nicht wie eine Maschine.
5. Als Kind möchte ich einen Vorschlag für den Namen bekommen (Pettersson),
   damit ich nicht lange überlegen muss.
6. Als Kind möchte ich, dass der Agent von sich als „ich“ spricht, damit
   ich weiß, wer gerade redet.
7. Als Kind möchte ich in jeder Nachricht nur einen Punkt lesen, damit ich
   nicht durcheinanderkomme.
8. Als Kind möchte ich am Ende einer Nachricht genau eine Frage, damit ich
   weiß, was ich antworten soll.
9. Als Kind möchte ich bei einer Entscheidung nur eine Nummer schreiben
   müssen, damit Antworten leicht sind.
10. Als Kind möchte ich nie zwei nummerierte Listen in einer Nachricht
    sehen, damit meine Nummer nicht falsch verstanden wird.
11. Als Kind möchte ich bei jeder Entscheidung den Vorschlag des Agenten
    sehen („mein Vorschlag“), damit ich weiß, was er an meiner Stelle
    nehmen würde.
12. Als Kind möchte ich, dass schwierige Dinge mit einem Bild aus dem Alltag
    erklärt werden (Probe-Muffin, Speicherpunkt im Spiel), damit ich sie
    mir vorstellen kann.
13. Als Kind möchte ich, dass ein Bild nur beim ersten Mal kommt, damit die
    Nachrichten kurz bleiben.
14. Als Kind möchte ich die Wörter `commit` und `branch` einmal erklärt
    bekommen, damit ich sie danach selbst benutzen kann.
15. Als Kind möchte ich keine Wörter wie sha, Worktree oder Frontier lesen
    müssen, damit ich nicht an Technik hängen bleibe.
16. Als Kind möchte ich die Werkstatt mit einem einzigen Befehl einrichten
    (`/werkstatt-einrichten`), damit ich gleich anfangen kann.
17. Als Kind möchte ich beim Einrichten nur gefragt werden, was wirklich ich
    entscheiden muss, damit es schnell geht.
18. Als Kind möchte ich mit `/vorhaben-starten "meine Idee"` ein Vorhaben
    beginnen, damit meine Idee eine Nummer und einen Ordner bekommt.
19. Als Kind möchte ich kein GitHub-Konto brauchen, damit ich ohne
    Anmeldung loslegen kann.
20. Als Kind möchte ich, dass mein Vorhaben eine kurze Nummer bekommt
    („Vorhaben 4“), damit ich darüber reden kann.
21. Als Kind möchte ich die Beschreibung meiner Idee Teil für Teil sehen
    und korrigieren, damit ich jeden Teil verstehe.
22. Als Kind möchte ich beim Nachbohren eine Frage nach der anderen
    bekommen, damit ich in Ruhe überlegen kann.
23. Als Kind möchte ich bei jeder Frage den Vorschlag des Agenten sehen,
    damit ich mit „ja“ zustimmen kann.
24. Als Kind möchte ich Unklares an einem Probestück ansehen, damit ich
    entscheiden kann, statt raten zu müssen.
25. Als Kind möchte ich bei einem Probestück mit mehreren offenen Fragen
    eine nach der anderen entscheiden, damit ich nichts übersehe.
26. Als Kind möchte ich, dass der Agent Dinge selbst nachschlägt, damit ich
    nichts suchen muss, was er finden kann.
27. Als Kind möchte ich, dass aus allem Besprochenen ein Bauplan wird, damit
    klar ist, was gebaut wird.
28. Als Kind möchte ich, dass der Bauplan in kleine Aufgaben geteilt wird,
    damit man sieht, was nacheinander passiert.
29. Als Kind möchte ich, dass ein anderer Prüfer den Bauplan liest, damit
    Fehler gefunden werden, bevor gebaut wird („wer die Hausaufgabe gemacht
    hat, korrigiert sie nicht selbst“).
30. Als Kind möchte ich die Hinweise des Prüfers einzeln durchgehen und bei
    jedem entscheiden, damit ich die Kontrolle behalte.
31. Als Kind möchte ich einen Hinweis begründet so lassen dürfen, damit
    meine Entscheidung zählt.
32. Als Kind möchte ich, dass der Agent erst einen Test schreibt und dann
    baut, damit man sieht, dass es funktioniert.
33. Als Kind möchte ich, dass drei Prüfer das Gebaute ansehen, jeder auf
    etwas anderes („drei Lehrer schauen auf drei Dinge“), damit wenig
    durchrutscht.
34. Als Kind möchte ich die Hinweise der drei Prüfer einzeln entscheiden,
    damit ich verstehe, was repariert wird.
35. Als Kind möchte ich jederzeit `/wie-gehts-weiter` fragen können, damit
    ich weiß, wo mein Vorhaben steht.
36. Als Kind möchte ich nach jedem Schritt gefragt werden, ob wir gleich
    weitermachen, damit ich Pausen machen kann.
37. Als Kind möchte ich alle Dateien in meinem Vorhaben auf Deutsch lesen
    können (`vorhaben.md`, `bauplan.md`, `plan-pruefung.md`), damit ich
    nachschauen kann, was passiert ist.
38. Als Kind möchte ich erledigte Aufgaben und Vorhaben im Ordner `fertig/`
    finden, damit ich sehe, was ich geschafft habe.
39. Als Erwachsener ohne Technik-Wissen möchte ich dieselben Skills nutzen
    können, damit ich ohne Einführung mitarbeiten kann.
40. Als Kind mit einer Tastatur, die nicht deutsch ist, möchte ich alle
    Befehle ohne Sonderzeichen tippen können, damit ich nicht hängen
    bleibe.
41. Als Agent möchte ich im Agenten-Teil jedes Skills genaue Regeln haben,
    damit ich richtig arbeite, auch wenn der Text für das Kind einfach ist.
42. Als Agent möchte ich die Sprachregeln und meinen Namen an einer Stelle
    finden, die ich immer lese, damit sie für jeden Skill gelten.
43. Als Agent möchte ich die nächste freie Vorhaben-Nummer selbst finden,
    damit niemand eine Nummer vergeben muss.
44. Als Agent möchte ich eine doppelte Vorhaben-Nummer beim Start und beim
    Abschluss bemerken, damit ich umnummerieren kann, bevor etwas
    durcheinandergerät.
45. Als Agent möchte ich, dass mein Commit-Betreff `(#<n>)` trägt, damit
    jeder Commit zu seinem Vorhaben gehört.
46. Als Agent möchte ich, dass `werkstatt-einrichten` Standards selbst
    entscheidet, damit das Kind nur eine Frage bekommt.
47. Als Betreuer der Werkstatt möchte ich ein Prüf-Skript, das bei jeder
    Änderung die Skill-Dateien prüft, damit Fehler früh auffallen.
48. Als Betreuer möchte ich wissen, von welchem Stand von `how_we_work` die
    deutsche Fassung kommt, damit ich später Änderungen nachziehen kann.
49. Als Betreuer möchte ich, dass die Lizenz der übernommenen Skills
    mitkommt, damit die Weitergabe erlaubt ist.
50. Als Betreuer möchte ich die Skills in ein beliebiges leeres Repo
    kopieren und dort einrichten können, damit sie nicht nur in einem Repo
    funktionieren.

## Implementation Decisions

### Ort und Umfang

- Gebaut wird hier in `how_we_work`, im Unterordner `kinder-werkstatt/`
  auf dem Branch dieser Story (Entscheidung des Users zu R5,
  2026-12-06). Der Unterordner ist aufgebaut wie das spätere Ziel-Repo:
  die Skills unter `kinder-werkstatt/.claude/skills/<name>/`, dazu
  `kinder-werkstatt/scripts/pruefen`, der Herkunfts-Vermerk und die
  Lizenz. So laufen `/implement-story` und `/review-code` mit den Regeln und
  dem `scripts/check` dieses Repos. Die deutschen Skills liegen dabei nicht
  im `.claude/skills/` dieses Repos und kommen den englischen nicht in die
  Quere.
- `scripts/check` dieses Repos ruft `kinder-werkstatt/scripts/pruefen` auf
  (CODING_STANDARDS 3).
- Erst am Ende kopiert Aufgabe 15 den Inhalt von `kinder-werkstatt/` in das
  Repo `agentisch_arbeiten_fuer_11jaehrige`, mit einem ersten Commit dort.
- `kinder-werkstatt/` und das Ziel-Repo enthalten in diesem Schritt keine README, keinen Film und
  keine Regeldateien. `AGENTS.md` und die Regeldateien legt
  `werkstatt-einrichten` erst an, wenn es läuft.
- Es gibt 17 Skills. Jeder entspricht einem englischen Skill:

  | Englisch | Deutsch |
  |---|---|
  | setup-project | `werkstatt-einrichten` |
  | start-story | `vorhaben-starten` |
  | frame | `idee-beschreiben` |
  | grilling | `nachbohren` |
  | de-risk | `unklares-klaeren` |
  | prototype | `probestueck-bauen` |
  | research | `nachschlagen` |
  | decision-form | `auswahl-frage` |
  | to-spec | `bauplan-schreiben` |
  | to-tickets | `in-aufgaben-teilen` |
  | review-story | `plan-pruefen` |
  | address-story-review-findings | `plan-hinweise-klaeren` |
  | implement-story | `bauen` |
  | tdd | `erst-testen` |
  | review-code | `code-pruefen` |
  | address-code-review-findings | `code-hinweise-klaeren` |
  | whats-next | `wie-gehts-weiter` |

  Quelle: Ticket 02 (`namensliste.md`), mit `idee-beschreiben` statt
  `rahmen-festlegen` laut Urteil.
- Jeder Skill übernimmt die Abläufe, Regeln und Stopps seines englischen
  Vorbilds. Ausnahmen sind nur die Abweichungen in diesem Bauplan:
  GitHub, Schritt für Schritt, gestrichene Verweise und die Einrichtung.
- Hilfsdateien, die ein Skill mitbringt (zum Beispiel die Vorlagen von
  `setup-project`, `LOGIC.md` und `UI.md` von `prototype`, die
  Agenten-Konfigurationen unter `agents/`), werden mit übersetzt, soweit
  die deutschen Skills sie brauchen. Was nur einen gestrichenen Skill
  bedient, fällt weg. Im Einzelnen:

  | Hilfsdatei (Englisch) | Kommt mit | Aufgabe |
  |---|---|---|
  | `codebase-design/MATERIALITY.md` (der Test hinter `tipp`) | als Hilfsdatei von `plan-pruefen`, von dort auch von `plan-hinweise-klaeren`, `code-pruefen` und `code-hinweise-klaeren` gelesen | 09 |
  | `codebase-design/MINIMAL-CHANGE.md` | als Hilfsdatei von `code-pruefen`, von dort auch von `bauen` gelesen | 10 |
  | `review-story/rules-axis.md`, `review-story/next.md` | mit `plan-pruefen` | 09 |
  | `review-code/smell-baseline.md`, `review-code/caller-mode.md` | `smell-baseline.md` mit `code-pruefen`; `caller-mode.md` fällt weg (nur für `deliver`) | 10 |
  | `tdd/mocking.md`, `tdd/tests.md` | mit `erst-testen` | 11 |
  | `prototype/LOGIC.md`, `prototype/UI.md` | mit `probestueck-bauen` | 07 |
  | `setup-project`-Vorlagen | mit `werkstatt-einrichten`; die Regel-Vorlagen `vorhaben-ablage.md` und `commit-regeln.md` sind eine eigene Aufgabe | 05, 14 |
  | `agents/openai.yaml` je Skill | übersetzt mit seinem Skill, in dessen Aufgabe | 04–12 |

  Der Skill `codebase-design` selbst bleibt draußen. `erst-testen` verweist
  nicht mehr auf ihn; was `tdd` dort nachschlägt, steht in seinen eigenen
  Hilfsdateien oder in `MINIMAL-CHANGE.md`.

### Namen und Schreibweise (Tickets 01 und 02)

- Namen von Skills, Dateien, Ordnern, Kopfzeilen-Schlüsseln und
  Status-Werten sind ASCII, klein geschrieben, mit Bindestrichen. Aus
  Umlauten werden `ue`, `oe`, `ae`, aus ß wird `ss`. Im Fließtext stehen
  die Umlaute normal.
- Der `name:` im Frontmatter ist gleich dem Ordnernamen.
- Die erzeugten Ordner und Dateien heißen so: `.vorhaben/`,
  `.vorhaben/<n>-<kurzname>/`, `vorhaben.md`, `bauplan.md`,
  `plan-pruefung.md`, `code-pruefung.md`, `bautagebuch.md`, `landkarte.md`,
  `aufgaben/NN-<kurzname>.md`, `probestuecke/<NN>-<kurzname>/` und
  `fertig/`, für Aufgaben wie für Vorhaben.
- Die Regeldateien, die `werkstatt-einrichten` anlegt, sind
  `AGENTS.md` (bleibt so, weil die Werkzeuge diesen Namen suchen),
  `docs/regeln/vorhaben-ablage.md`, `docs/regeln/commit-regeln.md`,
  `CODE_REGELN.md`, `SICHERHEITS_REGELN.md` und `scripts/pruefen`.
  Dazu kommt später der Ordner `docs/entscheidungen/` für die Merkzettel
  aus `plan-pruefen` (Aufgabe 20); er wird erst beim ersten Merkzettel
  angelegt.
  `github.md`, `triage-labels.md` und `domain.md` entfallen.
- Die festen Begriffe, Kopfzeilen, Status-Werte, Ausgänge der Hinweise und
  festen Formeln gelten wie in `namensliste.md`. Zwei Abweichungen:
  - Der Abschnitt „Frame“ in `vorhaben.md` heißt `## Idee`. Seine Teile
    heißen „Worum es geht“, „Was es berührt“, „Drin“, „Nicht drin“ und
    „Unklar“.
  - Wo `namensliste.md` „Rahmen“ sagt, gilt „Idee“. Die Kopfzeile
    `Frame impact:` heißt darum `Folge fuer die Idee:`, auch dort, wo der
    Beispiel-Skill noch `Folge fuer den Rahmen:` schreibt.
- Feste Namen, die Agenten lesen, und die `namensliste.md` noch offen
  lässt. Ich habe sie als Standard entschieden, ASCII nach Ticket 01:

  | Englisch | Deutsch |
  |---|---|
  | Journal-`Kind`: `review` / `code-review` / `walkthrough` / `check` | `pruefung` / `code-pruefung` / `durchgang` / `pruefbefehl` |
  | Achsen in `plan-pruefung.md`: `factual` / `consistency` / `completeness` / `convention` / `staleness` / `rules` | `fakten` / `stimmigkeit` / `vollstaendigkeit` / `ablage` / `veraltet` / `regeln` |
  | Achsen in `code-pruefung.md`: `standards` / `spec` / `security` | `code-regeln` / `bauplan` / `sicherheit` |
  | Hinweis-Nummern `R<n>` / `C<n>` | `P<n>` (Plan) / `C<n>` (Code) |
  | Kopfzeile `Last reviewed: YYYY-MM-DD` in den Regeldateien | `Zuletzt geprueft: JJJJ-MM-TT`, mit derselben 40-Tage-Regel |
  | Commit-Text `Issue NN of story <n>` / `Seams:` | `Aufgabe NN von Vorhaben <n>` / `Nahtstellen:` |
  | Trailer `Assisted-by: AI`, `Co-Authored-By:` | bleiben englisch, weil Git sie als Trailer liest |
  | Argumente `auto` / `nocommit` / `full` / `check=force` | `allein` / `ohne-commit` / `ganz` / `pruefen=erzwingen` |

- Die Werkstatt liefert nur die Namen. Bei Fragen an das Kind darf ein
  besseres Alltagsbild stehen, so wie `bilder.md` es sammelt.

### Identität des Haupt-Agenten

- `werkstatt-einrichten` fragt als einzige Frage nach dem Namen für den
  Haupt-Agenten und schlägt „Pettersson“ vor. Schreibt das Kind nichts
  Eigenes, gilt der Vorschlag.
- Der Name steht mit den Sprachregeln in einem eigenen Abschnitt von
  `AGENTS.md`. Die Datei lesen alle Agenten, also gilt beides für jeden
  Skill und für jede Sitzung.
- Der Haupt-Agent spricht von sich immer als „ich“. Helfer-Agenten
  (Sub-Agenten) sprechen nie direkt mit dem Kind. Was sie herausfinden,
  erzählt der Haupt-Agent als „meine Helfer“.

### Sprachregeln (gelten für jede Nachricht an das Kind)

Sie stehen in `AGENTS.md` und noch einmal kurz im Agenten-Teil jedes
Skills, der mit dem Kind spricht:

- Du-Form, kurze Sätze, einfache Wörter. Abstrakte Begriffe vermeiden. Wo
  ein Fachwort nötig ist, wird es beim ersten Mal mit einem Alltagsbild
  erklärt.
- Ein Punkt pro Nachricht.
- Höchstens eine Frage pro Nachricht, und zwar am Ende. Sie enthält kein
  „oder“. Nachrichten, die auf keine Entscheidung warten, haben keine
  Frage.
- Höchstens eine nummerierte Liste pro Nachricht, und das ist immer die
  Auswahl. Alles andere steht als Aufzählung ohne Nummern. Grund: Das
  Terminal zählt zwei nummerierte Listen durch, und die Antwort des Kindes
  wird dann falsch gelesen. Das ist bei der Arbeit an dieser Story
  passiert.
- Ein Alltagsbild nur beim ersten Auftreten eines Begriffs.
- Die Git-Wörter `commit` und `branch` bleiben englisch und werden einmal
  erklärt („Speicherpunkt im Spiel“, „zweiter Spielstand“).
- Technische Feinheiten wie sha-Test, Worktree, Frontier oder `Claimed`
  stehen nur im Agenten-Teil, nie in einer Nachricht an das Kind.
- Feste Formeln: `(mein Vorschlag)`, „Welche Nummer nimmst du?“, „Ich
  verstehe das so: …“, „Warum möchtest du es so lassen?“, „**Fertig mit
  <skill>.** Als Nächstes käme …“, „Sollen wir gleich weitermachen?“ und
  die OK-Formel „Wenn es so für dich passt, schreib OK. Wenn du etwas
  ändern möchtest, schreib einfach deine Wünsche auf.“

### Aufbau jedes Skills

- Jeder Skill hat zwei klar getrennte Teile:
  - **Für den Agenten:** genaue Regeln, darf technisch sein.
  - **Was das Kind sieht:** die Nachrichten als wörtliche Beispieltexte,
    jede mit einem Punkt und höchstens einer Frage.
- Das Vorbild dafür ist der Beispiel-Skill in
  `artifacts/02-namen-und-ton/beispiel-skill/SKILL.md`. Er wird
  `unklares-klaeren`, umbenannt nach den Abweichungen oben.
- `nachbohren` fragt einzeln statt in Runden: eine Frage pro Nachricht mit
  Vorschlag, in der Reihenfolge des Entscheidungsbaums.
- `idee-beschreiben` zeigt seinen Entwurf Teil für Teil, je ein Teil mit
  der OK-Formel (Probelauf, Aufgabe 17): „Wenn es so für dich passt, schreib
  OK. Wenn du etwas ändern möchtest, schreib einfach deine Wünsche auf.“
  Ein „OK“ führt zum nächsten Teil.
- `in-aufgaben-teilen` entscheidet den Zuschnitt der Aufgaben immer selbst
  (Größe, Reihenfolge, `Wartet auf:`). Anders als `to-tickets` legt es dem
  Kind die Aufteilung nicht zur Abstimmung vor. Es zeigt sie danach in einer
  Nachricht ohne Frage. Diese Vorgabe hat der User beim to-tickets dieser
  Story am 2026-12-06 gemacht.
- Jeder lange Abschlussbericht (von `unklares-klaeren`, `plan-pruefen`,
  `plan-hinweise-klaeren`, `code-pruefen`, `code-hinweise-klaeren` und
  `bauen`) verteilt sich auf
  mehrere Nachrichten: ein kurzer Rückblick ohne Frage, dann je eine
  Nachricht pro Fund außerhalb des Auftrags, dann das Angebot
  „weitermachen?“.

### Ohne GitHub (Ticket 03)

- Die Vorhaben-Nummer ist die nächste freie Nummer. `vorhaben-starten`
  sucht die größte `<n>` in `.vorhaben/*`, `.vorhaben/fertig/*` und in den
  lokalen Branch-Namen `<n>-*` und zählt eins dazu. Es gibt keine
  Zähler-Datei.
- `vorhaben-starten` und der Abschluss eines Vorhabens prüfen, ob es einen
  `<n>-`-Präfix doppelt gibt. Bei einem Fund wird das noch nicht gemergte
  Vorhaben umnummeriert:
  - der Ordner mit `git mv`,
  - der Branch wird umbenannt,
  - eine Zeile `Früher: <n> (…)` kommt in `vorhaben.md`,
  - alte Commits behalten ihre Nummer.
- `vorhaben.md` hat keine `Nummer:`-Zeile, denn der Ordnername reicht.
- Der Branch heißt `<n>-<kurzname>` und wird mit `git switch -c` angelegt.
  Der Commit-Betreff endet mit `(#<n>)`. Der Trailer `Assisted-by: AI`
  bleibt.
- Es entfallen:
  - das Anlegen von Issues, das Label `AIassisted`, `--assignee`,
    `gh auth`, `gh issue develop`, `gh issue view` und `gh issue close`,
  - Pull Requests und `Closes #n`,
  - die Regel zum Squash-Merge,
  - der Start aus einem GitHub-Issue in `vorhaben-starten`: es gibt nur
    noch den Start aus einer Idee,
  - Abschnitt A von `setup-project`.
- Speichern ohne Rückfrage (Probelauf, Aufgabe 18): Jeder Skill, der
  Dateien ändert, speichert sie selbst als commit, nur die Dateien, die er
  geändert hat. `vorhaben-starten` legt den branch `<n>-<kurzname>` selbst
  an. Steht der Skill auf einem branch ohne `<n>-`-Präfix, wechselt er
  selbst auf den branch seines Vorhabens und legt ihn an, wenn er fehlt.
  Kein Skill fragt nach branch oder commit; `ohne-commit` bleibt als
  Argument, das das Kind selbst angeben kann. Push nur auf Bitte des
  Kindes.

### Gestrichene Verweise (Clarification G2)

- Verweise auf `deliver`, `wayfinder`, `domain-modeling`,
  `codebase-design`, `github-pr-review`, die `grill-*`-Varianten und
  `improve-codebase-architecture` fallen ersatzlos weg.
- Damit fallen auch weg: der Aufruf durch einen anderen Skill, der nur
  `Next:` druckt, `by=auto`-Urteile und alles über das Glossar.
- ADRs fallen nicht ganz weg (Probelauf, Aufgabe 20): `plan-pruefen`
  schreibt wichtige Entscheidungen als Merkzettel nach
  `docs/entscheidungen/NNNN-<kurzname>.md`. `domain-modeling` bleibt
  gestrichen; die drei Bedingungen und das Format stehen in `plan-pruefen`
  selbst.
- Die `auto`-Varianten von `plan-pruefen`, `code-pruefen` und den beiden
  `*-hinweise-klaeren`-Skills bleiben. Sie heißen `allein`, zum Beispiel
  `/plan-pruefen allein`.
- Die Triage-Labels schrumpfen auf `Wer: agent` und `Wer: mensch`.

### `werkstatt-einrichten` entscheidet selbst

- Es fragt nur nach dem Namen des Agenten. Alles andere entscheidet es
  selbst und sagt danach in einer Nachricht ohne Frage, was es angelegt
  hat.
- Seine eigenen Entscheidungen:
  - `git init -b main`, wenn noch kein Repo da ist,
  - `.gitignore` mit Basisblock und Blöcken für die erkannten Sprachen.
    Diese Blöcke liegen als Text im Skill selbst; es wird nichts
    heruntergeladen, anders als `setup-project` mit `github/gitignore`
    (SECURITY_RULES rule 6, „ohne GitHub“). Für eine Sprache ohne
    mitgelieferten Block bleibt es beim Basisblock,
  - `AGENTS.md` mit Identität, Sprachregeln und Skill-Abschnitt,
  - die Regeldateien,
  - Gerüste für `CODE_REGELN.md`, `SICHERHEITS_REGELN.md` und
    `scripts/pruefen`.
- Deutsch ist die führende Sprache. `AGENTS.md` schreibt vor, dass alles,
  was Agenten im Repo schreiben, deutsch ist: Dateien, Prüf-Dateien,
  Hinweise, Aufgaben, Logs und Commit-Betreffe.
- Bestehende Dateien überschreibt es nicht. Liegt eine Regeldatei schon
  vor, ergänzt es nur, was fehlt, wie das englische Vorbild.

### Herkunft und Lizenz (Clarification G5)

- Ein Herkunfts-Vermerk neben den Skills nennt `how_we_work` Commit
  `f6dad8d` als Quelle und je Skill sein englisches Vorbild. Später
  Änderungen nachzuziehen, ist eine eigene Story.
- `grilling`, `prototype`, `research`, `to-tickets`, `to-spec`, `tdd` und
  `implement-story` sowie die Hilfsdateien `MATERIALITY.md` und
  `MINIMAL-CHANGE.md` aus `codebase-design` stammen von Matt Pococks Skills
  (MIT). Ihre deutschen
  Fassungen sind Bearbeitungen. Die MIT-Lizenz mit ihrem Copyright-Vermerk
  kommt mit ins Ziel-Repo, der Herkunfts-Vermerk verweist darauf.

### Sicherheit

- Die Skills, das Prüf-Skript und der Probelauf enthalten keine Werte, die
  die Person oder den Rechner erkennen lassen (SECURITY_RULES rule 5).
- Die Notizen zum Probelauf werden vor dem Commit darauf geprüft
  (rule 3).
- Es wird kein Geheimnis committet (rule 1).

## Testing Decisions

- **Zwei Prüfstellen**, wie vom User gewählt:
  1. **Prüf-Skript `scripts/pruefen` in `kinder-werkstatt/`, später im Ziel-Repo.** `scripts/pruefen` ist
     in jedem Repo der eine Prüfbefehl. Im Ziel-Repo ist er dieses Prüf-Skript
     für die Skills. In einem neuen Repo eines Kindes legt
     `werkstatt-einrichten` ein leeres Gerüst unter demselben Namen an, und
     nur dort: Ein vorhandenes `scripts/pruefen` (wie im Ziel-Repo) bleibt
     unverändert. Das Skript ist der eine
     Prüfbefehl, läuft offline und schnell, zeigt bei Erfolg nichts und
     bei einem Fehler nur, was falsch ist (CODING_STANDARDS 2, 3, 5). Es
     prüft die Skill-Dateien von außen:
     - jeder Skill-Ordner hat eine `SKILL.md` mit `name:` gleich dem
       Ordnernamen,
     - Namen, Ordner und Dateinamen sind ASCII,
     - kein `gh `, kein „GitHub“, kein `gh issue` (außer im
       Herkunfts-Vermerk),
     - kein Verweis auf einen Skill außerhalb der festen Liste der 17
       deutschen Namen dieses Bauplans (das Skript führt die Liste selbst;
       ein Verweis auf einen Skill der Liste, dessen Ordner noch fehlt, ist
       erlaubt, damit jede Aufgabe ihren Nachfolger schon nennen darf),
     - keine englischen Formeln (`(recommended)`, „Reply with the number“,
       „Shall we continue“),
     - jede Nachricht an das Kind in den Beispieltexten hat höchstens eine
       nummerierte Liste und höchstens ein Fragezeichen.
  2. **Probelauf als Abnahme.** Die Skills kommen in ein frisches, leeres
     Repo. Dort läuft eine kleine Beispiel-Idee die ganze Kette durch, von
     `/werkstatt-einrichten` bis zum Abschluss des Vorhabens:
     - ohne englischen Text in Nachrichten und erzeugten Dateien,
     - ohne GitHub,
     - mit genau einer Frage pro Nachricht.

     Die Notizen dazu stehen in dieser Story unter `artifacts/`. Ob die
     Sprache wirklich einfach ist, entscheidet dabei der User.
- Gute Tests prüfen von außen: das Prüf-Skript liest nur die fertigen
  Dateien, und der Probelauf prüft nur, was das Kind sieht und was im
  Vorhaben-Ordner landet. Wie ein Skill innen formuliert ist, wird nicht
  getestet.
- Vorbilder: `check-skeleton.sh` aus `setup-project` für die Form des
  Skripts, und der Abschnitt Checks und Tests in `CODING_STANDARDS.md`.

## Out of Scope

- README, Film und Erklär-Seiten im Ziel-Repo (nächster Schritt).
- `deliver`, `wayfinder`, `domain-modeling`, `codebase-design`,
  `github-pr-review`, `grill-me`, `grill-with-docs`,
  `improve-codebase-architecture` und `deploy-on-aws`.
- Änderungen an den englischen Skills in `how_we_work`.
- Ein Werkzeug, das beide Fassungen synchron hält.
- Eine Übersetzung der Git-Befehle selbst.
- Tests mit Copilot oder Cursor. Die ASCII-Namen halten sie nach deren Doku
  möglich, ein Test ist nicht verlangt.

## Further Notes

- Frame impacts aus den Tickets:
  - **Ticket 03** (`issues/done/03-nummerierung-ohne-github-skizze.md`):
    Drin bekommt „Ein Punkt nach dem anderen: jeder Schritt zeigt dem Kind
    nur das Nötige und endet mit genau einer klaren Frage; keine gemischten
    Informationsblöcke“ und „Auch feste Formeln wie `(recommended)` werden
    übersetzt“.
  - **Ticket 02** (`issues/done/02-namen-und-ton-mockup.md`): Die Abläufe
    bleiben nicht ganz gleich. `nachbohren` und `idee-beschreiben` fragen
    einzeln statt in Runden, Abschlussberichte werden auf mehrere
    Nachrichten verteilt. `werkstatt-einrichten` entscheidet Standards
    selbst und fragt nur, wo es nicht anders geht.
- Der Nachtrag zur Identität des Haupt-Agenten steht in `story.md`
  („Nach de-risk“).
- Bei einigen Punkten habe ich als Standard selbst entschieden, weil der
  User Standardfragen nicht vorgelegt haben will. Er kann sie im
  `plan-pruefen` dieser Story noch kippen:
  - `## Idee` als Abschnittsname,
  - `allein` statt `auto`,
  - Helfer-Agenten sprechen nicht direkt mit dem Kind,
  - die Probelauf-Notizen liegen unter `artifacts/`,
  - die Lizenz kommt mit.
- Die Namensliste nennt noch `rahmen-festlegen`. Es gilt dieser Bauplan.
