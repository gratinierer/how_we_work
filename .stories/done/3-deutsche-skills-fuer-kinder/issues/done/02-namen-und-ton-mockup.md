# 02 — Namen und Ton: Namensliste und ein Beispiel-Skill

Label: ready-for-human
Type: prototype
Claimed: yes
Blocked by: 01

## Question

Wie heißen die deutschen Skills, Ordner und Dateien, und wie klingt ein
kindgerechter Skill? Zur Beurteilung durch den User:

- **Namensliste:** je ein deutscher Bezeichner für jeden Skill der Kette
  (`start-story`, `frame`, `grilling`, `de-risk`, `prototype`, `research`,
  `decision-form`, `to-spec`, `to-tickets`, `review-story`,
  `address-story-review-findings`, `implement-story`, `tdd`, `review-code`,
  `address-code-review-findings`, `whats-next`, `setup-project`), dazu die
  Namen der erzeugten Ordner und Dateien (`.stories/`, `story.md`,
  `spec.md`, `review.md`, `code-review.md`, `implementation.md`, `map.md`,
  `issues/`, `artifacts/`) und der festen Begriffe (Frame, Spec, Ticket,
  Befund, Status- und Label-Werte). Wo sinnvoll mit einer Alternative.
- **Bildersammlung:** pro Stelle, an der ein Skill vom Menschen etwas
  braucht (Rahmen korrigieren, Grill-Frage beantworten, Mockup beurteilen,
  Befund entscheiden, „weiter?“), ein Alltagsbild, das ein 11-jähriges Kind
  versteht.
- **Beispiel-Skill:** ein Skill der Kette komplett umgeschrieben
  (Vorschlag: `de-risk`, weil sein Name der Auslöser war), mit „du“, kurzen
  Sätzen, Bildern und dem Agenten-Teil getrennt vom Text, den der Mensch
  sieht.

- **Schritt für Schritt:** Der Beispiel-Skill zeigt, wie ein Ablauf immer
  nur einen Punkt nach dem anderen bringt und mit genau einer klaren Frage an
  das Kind endet (Vorgabe des Users beim Urteil zu 03). Die festen Formeln
  aus `decision-form` (`(recommended)`, „Reply with the number of your
  choice.“) stehen mit auf der Namensliste.

Die Schreibweise (Umlaute oder nicht) kommt aus 01.

Artifact: Namensliste, Bildersammlung und Beispiel-Skill unter
`artifacts/02-namen-und-ton/`. Wird mit dem Urteil des Users entschieden;
das Urteil gilt als Vorlage für alle anderen Skills.

Context: `story.md` (Frame: Reading, In; Clarifications Q1, Q3, Q6, G3).

## Answer

Urteil des Users am 2026-12-06, Schritt für Schritt:

- **Bild und Namensliste:** Die Werkstatt wird übernommen, ebenso die
  Namensliste in `namensliste.md`. Story heißt jetzt Vorhaben, Spec heißt
  Bauplan, Ticket heißt Aufgabe, Artefakt heißt Probestück und Befund heißt
  Hinweis. Die Ordner und Dateien heißen `.vorhaben/`, `vorhaben.md`,
  `bauplan.md`, `aufgaben/`, `probestuecke/`, `fertig/` und
  `bautagebuch.md`. Aus `(recommended)` wird `(mein Vorschlag)`, aus „Reply
  with the number of your choice.“ wird „Welche Nummer nimmst du?“.
  - **Eine Ausnahme:** `frame` heißt nicht `rahmen-festlegen` („zu
    abstrakt“), sondern **`idee-beschreiben`**.
- **Schritt für Schritt überall:** Auch `nachbohren` (grilling) und
  `idee-beschreiben` (frame) stellen nur eine Frage pro Nachricht. Den
  Entwurf zeigen sie Teil für Teil. Die Reihenfolge der Fragen bleibt
  gleich.
- **Wer eine Aufgabe erledigt:** Es gibt nur zwei Etiketten, `Wer: agent`
  und `Wer: mensch`. Der User sagte: „das ist Standard, nicht nachfragen.
  `werkstatt-einrichten` muss so viel wie möglich selbst entscheiden.“
- **Umlaute in Kopfzeilen und Statuswerten:** Auch hier gilt ASCII, also
  Wörter ohne Umlaut, wo es geht (`ersetzt` statt `überholt`). Diese Frage
  wurde nicht mehr gestellt, weil der User Standardfragen nicht vorgelegt
  haben will. Sie folgt aus der Entscheidung in Ticket 01.
- **Rahmen-Abschnitt in `vorhaben.md`:** Der Name richtet sich nach
  `idee-beschreiben`. Er wird im Bauplan festgelegt.

Artifact: [artifacts/02-namen-und-ton/](../artifacts/02-namen-und-ton/)
(`README.md`, `namensliste.md`, `bilder.md`, `beispiel-skill/SKILL.md`). In
der Namensliste steht noch `rahmen-festlegen`; es gilt aber dieses Answer.

Frame impact: Die Abläufe bleiben nicht ganz gleich. `nachbohren` und
`idee-beschreiben` fragen einzeln statt in Runden, Abschlussberichte werden
auf mehrere Nachrichten verteilt. `werkstatt-einrichten` entscheidet
Standards selbst und fragt nur, wo es nicht anders geht.
