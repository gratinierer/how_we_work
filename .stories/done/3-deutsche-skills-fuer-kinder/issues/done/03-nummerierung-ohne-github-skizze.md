# 03 — Nummerierung ohne GitHub: Datenmodell-Skizze

Label: ready-for-human
Type: prototype
Claimed: yes

## Question

Ohne GitHub-Issues fehlt die Quelle der Story-Nummer, die in `how_we_work`
Ordner (`<n>-<slug>`), Branch und Commit-Betreff (`(#<n>)`) verbindet. Zu
skizzieren:

- Woher bekommt eine neue Geschichte ihre Nummer (zum Beispiel die nächste
  freie Nummer unter den Geschichten-Ordnern, `done/` eingeschlossen, oder
  ein Zähler in einer Datei)?
- Was passiert, wenn auf zwei Rechnern oder zwei Branches gleichzeitig eine
  Geschichte mit derselben Nummer entsteht, und wie bemerkt und behebt man
  das?
- Wie sehen Branch-Name und Commit-Betreff aus, und welche Regeln aus
  `commit-policy.md` und `github.md` fallen weg oder ändern sich (Issue
  anlegen, `AIassisted`-Label, `gh issue develop`, `Closes #n`)?
- Was steht in `story.md` statt der Zeile „GitHub issue“?

Ordner- und Dateinamen sind hier Platzhalter, bis 02 sie festlegt.

Artifact: eine Datenmodell-Skizze (Ordnerbaum, Beispiel-Branch und
Beispiel-Commit, Ablauf bei einem Nummernkonflikt) unter
`artifacts/03-nummerierung/`. Wird mit dem Urteil des Users entschieden.

Context: `story.md` (Frame: In, „Kein GitHub“; Clarifications Q4).

## Answer

Urteil des Users am 2026-12-06: Option 1, die Empfehlung.

- **Vergabe:** Option A, die nächste freie Nummer. Gesucht wird die höchste
  `<n>` in allen Geschichten-Ordnern (`fertig/` eingeschlossen) und in den
  lokalen Branch-Namen `<n>-*`, dann plus 1. Es gibt keine Zähler-Datei.
- **Commit-Betreff:** bleibt `(#<n>)`.
- **Doppelte Nummern:** Die Prüfung auf einen doppelten `<n>-`-Präfix läuft
  beim Start einer Geschichte und beim Abschluss. Bei einem Fund wird die
  noch nicht gemergte Geschichte umnummeriert (`git mv` für den Ordner, der
  Branch wird umbenannt). Alte Commits behalten ihre Nummer.
- **Keine `Nummer:`-Zeile** in der Geschichten-Datei, der Ordnername reicht.
  Nur nach einer Umnummerierung kommt eine Zeile `Früher: <n> (…)` hinzu.
- Was wegfällt und was sich ändert (GitHub-Issues, Label, `gh`, PRs,
  `github.md`, Abschnitt A von setup-project), steht in der Tabelle der
  Skizze.

Artifact: [artifacts/03-nummerierung/skizze.md](../artifacts/03-nummerierung/skizze.md)

Weitere Vorgaben, die der User zusammen mit dem Urteil gemacht hat (sie
gelten für das ganze künftige Skillset):

- Auch die festen Formeln der Skills werden übersetzt, zum Beispiel
  `(recommended)` und „Reply with the number of your choice.“ in
  `decision-form`.
- Die Abläufe müssen klarer werden: immer ein Punkt nach dem anderen, mit
  genau einer klaren Frage an das Kind. Heute mischen die Skills zu viele
  Informationen. Das muss stringenter gehen, Schritt für Schritt.

Frame impact: In bekommt „Ein Punkt nach dem anderen: jeder Schritt zeigt
dem Kind nur das Nötige und endet mit genau einer klaren Frage; keine
gemischten Informationsblöcke“ und „Auch feste Formeln wie `(recommended)`
werden übersetzt“.
