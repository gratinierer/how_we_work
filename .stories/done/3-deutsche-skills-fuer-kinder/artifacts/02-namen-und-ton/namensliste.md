# Namensliste

Antwort-Entwurf zu Ticket 02. Schreibweise nach Urteil 01: Namen von Skills,
Ordnern und Dateien in ASCII (`ue`, `oe`, `ae`, `ss`), klein, mit
Bindestrichen; im Fließtext normale Umlaute. Der Skill-Name ist zugleich der
Ordnername unter `.claude/skills/` und der `name:` im Frontmatter.

## Gewählte Bildwelt: die Werkstatt

Das Repo ist eine **Werkstatt**. Darin entstehen **Vorhaben**: Man steckt den
Rahmen ab, probiert Unklares aus, schreibt einen Bauplan, teilt ihn in
Aufgaben, lässt den Plan prüfen, baut und lässt das Gebaute prüfen.

Warum die Werkstatt:

- Jeder Schritt der Kette hat dort ein Gegenstück, das ein Kind kennt
  (Bauplan, Probestück, Aufgabe, Bautagebuch, Prüfer).
- „Bauen“ passt zu Code, ohne dass man Code verstehen muss.
- Sie lässt Platz für andere Bilder. Bei den Fragen an das Kind (siehe
  `bilder.md`) passt oft ein Bild aus Schule, Küche oder Spiel besser; die
  Werkstatt wird nicht erzwungen, sie liefert nur die **Namen**.

Verworfen: Baumhaus (zu eng: man baut nicht immer etwas Großes), Reise oder
Abenteuer (passt zu `landkarte.md`, aber nicht zu Bauplan und Prüfung),
„Geschichte“ als Wort für Story (ein Kind denkt an ein Märchen, nicht an
etwas, das man baut).

## Skills der Kette

| Englisch | Deutscher Name (= Ordner) | Für ein Kind erklärt | Alternative |
|---|---|---|---|
| `start-story` | `vorhaben-starten` | Du hast eine Idee, und wir machen daraus ein neues Vorhaben mit eigener Nummer. | `neue-idee` |
| `frame` | `rahmen-festlegen` | Wir legen zuerst fest, was zum Vorhaben gehört und was nicht, wie beim Puzzle zuerst der Rand. | `worum-gehts` |
| `grilling` | `nachbohren` | Ich stelle dir Fragen, bis wir beide sicher sind, dass wir nichts vergessen haben. | `loechern` |
| `de-risk` | `unklares-klaeren` | Was noch unklar ist, probieren wir im Kleinen aus, bevor wir den Bauplan schreiben. | `ausprobieren` |
| `prototype` | `probestueck-bauen` | Ich baue ein kleines Probestück zum Wegwerfen, damit du es anschauen und ausprobieren kannst. | `probemodell` |
| `research` | `nachschlagen` | Ich lese in guten Quellen nach und schreibe auf, was ich herausgefunden habe. | `herausfinden` |
| `decision-form` | `auswahl-frage` | Wenn du etwas entscheiden musst, bekommst du nummerierte Antworten und schreibst nur die Nummer. | `nummern-frage` |
| `to-spec` | `bauplan-schreiben` | Aus allem, was wir besprochen haben, schreibe ich einen Bauplan. | `plan-schreiben` |
| `to-tickets` | `in-aufgaben-teilen` | Ich teile den Bauplan in kleine Aufgaben, die man nacheinander erledigen kann. | `aufgaben-schreiben` |
| `review-story` | `plan-pruefen` | Ein anderes Modell liest den Bauplan und sucht Fehler, bevor gebaut wird. | `bauplan-pruefen` |
| `address-story-review-findings` | `plan-hinweise-klaeren` | Wir gehen die Hinweise zum Bauplan einzeln durch, und du entscheidest bei jedem. | `plan-hinweise-durchgehen` |
| `implement-story` | `bauen` | Ich baue das Vorhaben Aufgabe für Aufgabe nach dem Bauplan. | `vorhaben-bauen` |
| `tdd` | `erst-testen` | Bevor ich etwas baue, schreibe ich einen Test, der prüft, ob es richtig funktioniert. | `test-zuerst` |
| `review-code` | `code-pruefen` | Drei Prüfer schauen sich gleichzeitig an, was gebaut wurde, jeder auf etwas anderes. | `gebautes-pruefen` |
| `address-code-review-findings` | `code-hinweise-klaeren` | Wir gehen die Hinweise der drei Prüfer einzeln durch, und du entscheidest bei jedem. | `code-hinweise-durchgehen` |
| `whats-next` | `wie-gehts-weiter` | Ich schaue nach, wo dein Vorhaben gerade steht, und sage dir den nächsten Schritt. | `was-jetzt` |
| `setup-project` | `werkstatt-einrichten` | Ich richte einmal am Anfang alles ein, was wir für die Arbeit brauchen. | `einrichten` |

Hinweis zu `nachbohren`: „nachbohren“ und „löchern“ kennen Kinder als „so
lange fragen, bis man es genau weiß“. Das trifft `grilling` besser als
„fragen“.

## Erzeugte Ordner und Dateien

| Englisch | Deutsch | Für ein Kind erklärt | Alternative |
|---|---|---|---|
| `.stories/` | `.vorhaben/` | Die Kiste, in der alle Vorhaben liegen. | `.ideen/` |
| `.stories/<n>-<slug>/` | `.vorhaben/<n>-<kurzname>/` | Ein Vorhaben mit Nummer und Kurzname, etwa `4-taschengeld-rechner`. | – |
| `story.md` | `vorhaben.md` | Die erste Seite: worum es geht und was wir dazu besprochen haben. | `idee.md` |
| `spec.md` | `bauplan.md` | Der Bauplan: genau, was gebaut wird. | `plan.md` |
| `review.md` | `plan-pruefung.md` | Was der Prüfer zum Bauplan gefunden hat. | `pruefung.md` |
| `code-review.md` | `code-pruefung.md` | Was die drei Prüfer am Gebauten gefunden haben. | `bau-pruefung.md` |
| `implementation.md` | `bautagebuch.md` | Das Tagebuch vom Bauen: was wann gemacht wurde. | `bau-log.md` |
| `map.md` | `landkarte.md` | Überblick: was schon entschieden ist und was noch im Nebel liegt. | `ueberblick.md` |
| `issues/` | `aufgaben/` | Die Aufgabenzettel, einer pro Datei. | `zettel/` |
| `issues/NN-<slug>.md` | `aufgaben/NN-<kurzname>.md` | Ein Aufgabenzettel, etwa `02-namen-und-ton.md`. | – |
| `artifacts/` | `probestuecke/` | Skizzen und Probestücke, mit denen wir Unklares geklärt haben. | `entwuerfe/` |
| `done/` | `fertig/` | Hier landet, was erledigt ist. Gilt für Vorhaben und für Aufgaben. | `erledigt/` |

Regel-Dateien, die `werkstatt-einrichten` anlegt (nicht im Ticket verlangt,
aber die Skills verweisen darauf, daher hier als Vorschlag):

| Englisch | Deutsch |
|---|---|
| `docs/agents/` | `docs/regeln/` |
| `docs/agents/issue-tracker.md` | `docs/regeln/vorhaben-ablage.md` |
| `docs/agents/commit-policy.md` | `docs/regeln/commit-regeln.md` |
| `docs/agents/github.md` | fällt weg (Urteil 03) |
| `docs/agents/triage-labels.md`, `domain.md` | fallen weg (G2: Verweise auf nicht mitgenommene Skills) |
| `CODING_STANDARDS.md` | `CODE_REGELN.md` |
| `SECURITY_RULES.md` | `SICHERHEITS_REGELN.md` |
| `AGENTS.md` | bleibt `AGENTS.md` (Werkzeuge suchen diesen Namen) |

## Feste Begriffe

| Englisch | Deutsch | Für ein Kind erklärt |
|---|---|---|
| Story | Vorhaben | Etwas, das du bauen willst, von der Idee bis es fertig ist. |
| Frame | Rahmen | Was dazugehört und was nicht. |
| Reading / Touches / In / Out | Worum es geht / Was es berührt / Drin / Nicht drin | Die vier Teile des Rahmens. |
| Uncertainties | Unklar | Was wir noch nicht wissen und ausprobieren müssen. |
| Spec | Bauplan | Genau, was gebaut wird. |
| Ticket / Issue | Aufgabe (Aufgabenzettel) | Ein kleiner Teil des Bauplans, den man allein erledigen kann. |
| Finding | Hinweis | Etwas, das ein Prüfer angestrichen hat. |
| Artifact | Probestück | Eine Skizze oder ein Probebau, um Unklares zu klären. |
| mockup / datamodel sketch / spike / freeform | Skizze / Daten-Skizze / Probebau / Sonderstück | Die vier Arten von Probestücken. |
| verdict | Entscheidung | Was du zu einem Probestück sagst. |
| Frame impact | Folge für den Rahmen | Wenn eine Entscheidung den Rahmen ändert. |
| Commit | Commit (bleibt, Q6) | Wie ein Speicherpunkt im Spiel. |
| Branch | Branch (bleibt, Q6) | Wie ein zweiter Spielstand: Du probierst etwas aus, ohne den ersten zu verlieren. |
| Worktree | Worktree (nur im Agenten-Teil) | – |

Kopfzeilen und Abschnitte in Aufgabenzetteln. Die Schlüssel sind Wörter, die
der Agent sucht, daher ohne Umlaut, wo es geht:

| Englisch | Deutsch | Beispiel |
|---|---|---|
| `Label:` | `Wer:` | `Wer: agent` / `Wer: mensch` |
| `Type:` | `Art:` | `Art: ausprobieren` / `Art: nachschlagen` |
| `Type: prototype` | `Art: ausprobieren` | du entscheidest danach |
| `Type: research` | `Art: nachschlagen` | wird ohne dich erledigt |
| `Claimed: yes` | `In Arbeit: ja` | – |
| `Blocked by: 01, 2-identity-api#13` | `Wartet auf: 01, 2-hund#13` | – |
| `## Question` | `## Frage` | – |
| `## Answer` | `## Antwort` | – |
| `Artifact:` | `Probestueck:` | – |
| `Context:` | `Hintergrund:` | – |
| `Frame impact:` | `Folge fuer den Rahmen:` | – |
| `Authored:` | `Geschrieben:` | – |
| `GitHub issue:` | fällt weg (Urteil 03) | – |
| map: Notes / Decisions-so-far / Fog | Notizen / Bisher entschieden / Im Nebel | – |

Status-Werte in `plan-pruefung.md` und `code-pruefung.md` (ASCII, weil der
Agent danach sucht):

| Englisch | Deutsch | Für ein Kind erklärt |
|---|---|---|
| `open` | `offen` | Noch nicht entschieden. |
| `resolved` | `erledigt` | Repariert oder als Aufgabe aufgeschrieben. |
| `wontfix` | `bleibt-so` | Du hast entschieden, es so zu lassen, und gesagt, warum. |
| `superseded` | `ersetzt` | Eine spätere Entscheidung hat den Hinweis überflüssig gemacht. |
| `advisory` | `tipp` | Nur ein Tipp, nichts, was erledigt werden muss. |

Triage-Labels: Von den fünf englischen bleiben nur zwei Werte, weil `bauen`
und `unklares-klaeren` sie lesen: `ready-for-agent` → `Wer: agent`,
`ready-for-human` → `Wer: mensch`. `needs-triage`, `needs-info` und `wontfix`
als Label fallen weg (siehe README, offene Wahl 4).

Ergebnisse eines Hinweises (Ausgänge in `plan-hinweise-klaeren` und
`code-hinweise-klaeren`):

| Englisch | Deutsch |
|---|---|
| Fix now | Jetzt reparieren |
| File it | Als Aufgabe aufschreiben |
| Already fixed | Ist schon repariert |
| Superseded | Hat sich erledigt |
| Waive | So lassen |
| Leave open | Später entscheiden |

## Feste Formeln

| Englisch | Deutsch |
|---|---|
| `(recommended)` | `(mein Vorschlag)` |
| `Reply with the number of your choice.` | `Welche Nummer nimmst du?` |
| `What is your reason?` | `Warum möchtest du es so lassen?` |
| `Reading this as: …` | `Ich verstehe das so: …` |
| `**<skill> is done.** Next would be …` | `**Fertig mit <skill>.** Als Nächstes käme …` |
| `Shall we continue with it now?` | `Sollen wir gleich weitermachen?` |
| `Which one, or none?` | `Welche Nummer nimmst du? Oder keine?` → besser als Auswahl-Frage mit Option „Keine, jetzt Pause“ |
| `what's wrong or missing here?` | `Was möchtest du hier ändern?` (ohne „oder“, siehe Regel in `bilder.md`) |
| `R3 of 5` / `C2 of 4` | `Hinweis 3 von 5` |
| Report-Status ✅ / ⏳ / 🚧 | `geklärt` / `wartet auf dich` / `wartet auf etwas anderes` |

Die Formel „Welche Nummer nimmst du?“ ist selbst die eine Frage am Ende der
Nachricht. Damit erfüllt jede Auswahl-Frage die Regel „genau eine Frage“.
