# 3-deutsche-skills-fuer-kinder

Authored: 2026-12-06 by claude-opus-5-5

GitHub issue: [#3](https://github.com/gratinierer/how_we_work/issues/3)

**Goal:** eine deutsche, kindgerechte Fassung der Skills dieses Repos im neuen
Repo `/workspaces/agentisch_arbeiten_fuer_11jaehrige`, damit auch Laien Zugang
zur Arbeitsweise finden.

## Frame

**Reading:** Viele finden keinen Zugang zu den Skills und der Arbeitsweise in
`how_we_work`: die Begriffe sind abstrakt und englisch (`de-risk`, `to-spec`,
`frame`). Diese Story baut im neuen Repo `agentisch_arbeiten_fuer_11jaehrige`
eine deutsche Fassung der Skills für Kinder ab etwa 11 Jahren, damit sie auch
Erwachsene ohne Technik-Wissen verstehen. Die Skills sprechen mit „du“,
benutzen kurze Sätze und Alltagsbilder, vor allem dort, wo sie vom Menschen
etwas brauchen. Die Abläufe bleiben gleich, aber GitHub fällt ganz weg.

**Touches:** FE: none. BE: none. Infra: none, abgesehen vom neuen Repo selbst.
Data: none. Security: none. Es entstehen nur Markdown-Dateien in
`.claude/skills/` des Ziel-Repos, dazu die Vorlagen des Einrichtungs-Skills.

**In:**
- Deutsche Fassungen aller Skills, die die Kette Idee → Abschluss braucht:
  `start-story`, `frame`, `grilling`, `de-risk`, `prototype`, `research`,
  `decision-form`, `to-spec`, `to-tickets`, `review-story`,
  `address-story-review-findings`, `implement-story`, `tdd`, `review-code`,
  `address-code-review-findings`, `whats-next`
- Eine deutsche Fassung von `setup-project`: Sie legt Deutsch als führende
  Sprache fest und bringt alle Regel-Vorlagen (`issue-tracker.md`,
  `commit-policy.md` usw.) auf Deutsch mit.
- Alles, was die Skills erzeugen, ist deutsch: Rahmen, Prüf-Dateien, Befunde,
  Aufgaben und Logs, Datei- und Ordnernamen eingeschlossen.
- Alle Skill-Bezeichner auf Deutsch, laientauglich (nicht abstrakt wie `de-risk`)
- Kein GitHub: lokale Nummerierung der Geschichten, kein `gh`, keine Issues;
  Commits verweisen auf die lokale Nummer.
- Einfache Sprache, „du“, ein Alltagsbild bei jeder Entscheidung des Menschen
- Git-Begriffe (`commit`, `branch`) bleiben englisch und werden einmal
  kindgerecht erklärt („wie ein Speicherpunkt im Spiel“).
- Technische Feinheiten (sha-Test, Worktrees) bleiben im Agenten-Teil, nicht
  im Text, den der Mensch sieht.
- Zwei Prüfmechanismen bleiben und werden mit Bildern erklärt: ein anderes
  Modell prüft den Plan, drei Prüfer prüfen den Code.
- Verweise auf nicht mitgenommene Skills werden gestrichen; `setup-project`
  legt nur an, was die mitgenommenen Skills brauchen.
- Der Haupt-Agent bekommt eine Identität: `werkstatt-einrichten` lässt das
  Kind ihm am Anfang einen Namen geben (Vorschlag: Pettersson). Er spricht
  immer von sich als „ich“.
- `werkstatt-einrichten` schreibt den Namen und die Sprachregel (einfache,
  möglichst abstraktionsfreie Sprache, „du“, ein Punkt pro Nachricht) in die
  Regeln des Ziel-Repos, damit sie für jeden Skill gelten.
- Herkunfts-Vermerk: abgeleitet von `how_we_work` Commit `f6dad8d`.
- Abnahme: ein Probelauf der deutschen Kette im Ziel-Repo mit einer kleinen
  Beispiel-Idee, von der Einrichtung bis zum Abschluss, ohne englischen Text und
  ohne GitHub, dokumentiert in dieser Story.

**Out:**
- README, Film und Erklär-Seiten im Ziel-Repo (nächster Schritt)
- `deliver`, `wayfinder`, `domain-modeling`, `codebase-design`,
  `github-pr-review`, die `grill-*`-Varianten,
  `improve-codebase-architecture`, `deploy-on-aws`
- Änderungen an den englischen Skills in `how_we_work`
- Ein Werkzeug zum Synchronhalten beider Fassungen; Nachziehen ist eine
  spätere Story

**Uncertainties:**
- Namen und Ton → mockup: Namensliste für Skills, Ordner und Dateien (etwa
  `.geschichten/`, `geschichte.md`, `plan.md`, `pruefung.md`) plus ein
  komplett umgeschriebener Beispiel-Skill; das Urteil darüber gilt für alle
  anderen
- Skill-Namen mit oder ohne Umlaute → spike: laufen `prüfen` und `pruefen` in
  Claude Code und in anderen Agenten?
- Nummerierung ohne GitHub → datamodel sketch: wie eine Geschichte ihre
  Nummer bekommt, was bei zwei Rechnern oder zwei Branches gleichzeitig passiert,
  wie Branch-Name und Commit-Betreff aussehen

## Clarifications

Ursprüngliche Anfrage (2026-12-06): „ich habe bemerkt, dass viele den zugang zu
den skills und der Arbeitsweise, wie sie in diesem Repo gelebt wird nicht
finden. ich möchte deshalb eine neue version der skills in
/workspaces/agentisch_arbeiten_fuer_11jaehrige erstellen, dabei gelten
folgende Regeln: alles auf deutsch, auch die skill-bezeichner; es soll
möglichst einfach zu verstehen sein, auch für nicht-techniker. z.B. de-risk
als skill name ist viel zu abstrakt. die skills sollen stärker auf ein
laienpublikum gezielt sein, und auch mit einfachen analogien arbeiten, wenn
die vom Menschen etwas haben wollen. im ersten schritt erstellen wir nur die
skills“

Split notice: alle 27 Skills wären mehrere Storys; diese Story nimmt nur die
Kette plus Einrichtung.

### Korrekturen

- `setup-project` gehört dazu, sonst ist das Ganze nicht portabel. Außerdem
  liefert es die Regel-Vorlagen, womit die frühere Unklarheit „woher die
  Skills ihre Regeln nehmen“ entfällt.
- **Q1 Zielgruppe:** Ordner sagt „11-Jährige“, Anfrage sagt „Laien“. → Kinder
  als Zielgruppe, das verstehen auch Erwachsene.
- **Q2 Umfang:** nur die Kern-Kette, mit den direkt gebrauchten Hilfs-Skills
  (`frame`, `grilling`). → ja
- **Q3 Abläufe:** gleich lassen, technische Feinheiten aus dem Menschen-Text
  heraushalten. → ja; wichtig: auch Prüf-Dateien usw. komplett deutsch, damit
  der Mensch sie in seiner Sprache lesen kann; `setup-project` setzt Deutsch
  als führende Sprache.
- **Q4 GitHub-Pflicht:** behalten und erklären? → nein, GitHub ganz entfernen.
- **Q5 Diese Story selbst:** hier in `how_we_work` wie gewohnt mit
  GitHub-Issue, „ohne GitHub“ betrifft nur das Ziel-Repo? → ja
- **Q6 Git-Begriffe:** englisch lassen und einmal kindgerecht erklären, nicht
  eindeutschen? → ja

### Grill-Runde

- **G1 Widerspruch In/Out:** Die Kette ruft `prototype`, `research` (aus
  `de-risk`), `tdd` (aus `implement-story`) und `decision-form` (aus den
  `address-*`-Skills) auf, die unter Out standen. → ja, alle, die die Kette
  braucht, kommen hinein.
- **G2 Verweise auf weggelassene Skills** (`deliver`, `domain-modeling`,
  Triage-Labels in `setup-project`): streichen? → streichen
- **G3 Prüfmechanismen** (anderes Modell prüft den Plan, drei parallele
  Code-Prüfer): erhalten und mit Bildern erklären? → ja
- **G4 Abnahme:** ein dokumentierter Probelauf der deutschen Kette im Ziel-Repo
  ohne englischen Text und ohne GitHub? → ja
- **G5 Synchronhalten:** Abzug zu einem Zeitpunkt mit Herkunfts-Vermerk
  (`f6dad8d`), Nachziehen ist eine spätere Story? → ja

### Nach de-risk (2026-12-06)

- **Identität des Haupt-Agenten** (Idee des Users): Die Kinder dürfen dem
  Haupt-Agenten am Anfang einen Namen geben, Vorschlag „Pettersson“. Er
  spricht immer von „ich“. Immer auf einfache, möglichst abstraktionsfreie
  Sprache achten, „das muss ins setup rein“. → Aufgenommen in In. Wo genau
  `werkstatt-einrichten` Namen und Sprachregel ablegt (die Regeldatei, die
  jeder Agent liest, etwa `AGENTS.md`), legt der Bauplan fest. Das wird als
  Standard entschieden, ohne Nachfrage.
