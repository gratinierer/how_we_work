# Skizze: Nummerierung ohne GitHub

Antwort-Entwurf zu Ticket 03. Alle Ordner- und Dateinamen (`.geschichten/`,
`fertig/`, `geschichte.md`, `aufgaben/`) sind **Platzhalter**, bis Ticket 02
sie festlegt. Erweitert das Modell aus `docs/agents/issue-tracker.md`; nur die
Quelle der Nummer ändert sich (GitHub-Issue → lokal vergeben).

## Wie die Teile zusammenhängen

```mermaid
erDiagram
    GESCHICHTE ||--|| NUMMER : "bekommt bei start-story"
    NUMMER ||--|| ORDNER : "Präfix <n>- in .geschichten/<n>-<slug>/"
    NUMMER ||--o{ BRANCH : "Präfix <n>- (Geschichte, impl/<n>-NN, proto/<n>-NN)"
    NUMMER ||--o{ COMMIT : "Betreff endet mit (#<n>)"
    ORDNER ||--|| GESCHICHTE_MD : "enthält geschichte.md mit Zeile Nummer"
    BRANCH ||--o{ COMMIT : "trägt"
```

Wie heute ist der Präfix `<n>-` der Schlüssel, auf den alles passt (Ordner,
Branch, Worktree-Pfad `../<repo>-<n>`, `Blocked by: <story>#<NN>`). Nur wer
die Zahl vergibt, ist neu.

## Optionen für die Vergabe

| | A: Nächste freie Nummer (Scan) | B: Zähler-Datei | C: Datum oder Zufalls-ID |
|---|---|---|---|
| Regel | größte `<n>` unter `.geschichten/*` und `.geschichten/fertig/*` **plus lokale Branch-Namen** `<n>-*`, dann +1 | `.geschichten/naechste-nummer` enthält `5`; start-story liest, erhöht, committet | `<n>` = `20261206` bzw. `20261206-2`, oder `k7f2` |
| Zusatzaufwand | keiner, kein neues Artefakt | eine Datei mehr, ein Extra-Commit, die Datei muss auf `main` stimmen | keiner |
| Für Kinder | „Geschichte 4“ – einfach | „Geschichte 4“ – einfach, aber eine unsichtbare Regel mehr | lange oder sinnlose Zahl, schlecht zu merken |
| Zwei Rechner / zwei Branches | beide nehmen `4`; **Git merkt es nicht** (`4-hund/` und `4-katze/` sind verschiedene Ordner) | beide ändern dieselbe Zeile → **Merge-Konflikt**, laut und sicher | praktisch keine Kollision (Datum: nur am selben Tag; Zufall: nie) |
| Wie bemerkt | Doppel-Präfix-Prüfung: start-story und Abschluss/Merge prüfen, ob es `<n>-` zweimal gibt | Git meldet den Konflikt in `naechste-nummer` | entfällt |
| Wie behoben | die noch nicht gemergte Geschichte bekommt die nächste freie Nummer: Ordner `git mv`, Branch umbenennen, neue Commits mit neuer Nummer; alte Commits behalten `(#4)`, ein Satz in `geschichte.md` vermerkt das | Konflikt lösen (höhere Zahl nehmen), dann wie A umnummerieren | entfällt |

## Empfehlung

**Option A**, nächste freie Nummer, wobei der Scan Ordner (auch `fertig/`) und
lokale Branches einschließt. Sie braucht kein neues Artefakt und hält „Geschichte 4“
kurz und kindgerecht. Der typische Fall (ein Kind, ein Rechner) kann so nicht
kollidieren. Den seltenen Fall mit zwei Rechnern fängt eine Doppel-Präfix-Prüfung
beim Zusammenführen ab, die umnummeriert, solange die Geschichte noch nicht gemergt ist.
B lohnt erst, wenn mehrere Leute regelmäßig parallel Geschichten starten. C
opfert die Lesbarkeit für einen Fall, der hier kaum vorkommt.

## Beispiel

```
.geschichten/
├── 4-taschengeld-rechner/
│   ├── geschichte.md        # Nummer: 4  (statt „GitHub issue: …“)
│   ├── pruefung.md
│   ├── aufgaben/
│   │   ├── 01-…md
│   │   └── fertig/
│   └── artefakte/
└── fertig/
    ├── 1-erste-idee/
    ├── 2-…/
    └── 3-…/                 # Scan: max(1,2,3,4) = 4 → nächste ist 5
```

- Branch: `4-taschengeld-rechner` (angelegt mit `git switch -c`, ohne `gh issue develop`)
- Commit-Betreff: `Zinsen pro Woche ausrechnen (#4)`
- Kopfzeile in `geschichte.md`: `Nummer: 4` (statt `GitHub issue: [#4](…)`);
  nach einer Umnummerierung zusätzlich `Früher: 4 (umnummeriert am <Datum>, Konflikt mit 4-hund)`.

## Was wegfällt oder sich ändert

| Quelle | Regel | Im Ziel-Repo |
|---|---|---|
| commit-policy.md | „Whenever a new GitHub issue is created“ (gh issue create, `AIassisted`-Label, `--assignee @me`, gh auth) | **fällt weg** |
| commit-policy.md | Issue references: Branch via `gh issue develop` | ändert sich: `git switch -c <n>-<slug>` |
| commit-policy.md | Commit-Betreff `(#<n>)` | bleibt (Nummer ist lokal) |
| commit-policy.md | Squash-Merge-Hinweis `(#42) (#57)`, PR `Closes #<n>` | **fällt weg** (keine PRs) |
| commit-policy.md | Branch ohne Nummer: (a) Issue-Nummer, (b) Issue anlegen | ändert sich: (a) Nummer einer bestehenden Geschichte, (b) neue Geschichte mit start-story starten |
| commit-policy.md | „Which number a commit carries“, Trailer `Assisted-by: AI` | bleibt |
| commit-policy.md | Ausnahme „skills that commit“ | bleibt, ohne `/deliver` und ohne `gh issue develop` |
| github.md | ganze Datei | **fällt weg**; die Nummer-Regel (Option A, Doppel-Präfix-Prüfung) zieht in issue-tracker.md, Abschnitt Konventionen |
| issue-tracker.md | Conventions: `<n>` = GitHub-Issue-Nummer, Issue anlegen | ändert sich: `<n>` = nächste freie Nummer (Option A) |
| issue-tracker.md | „Starting work from a bare GitHub issue“ (Repo-Abgleich, `gh issue view`) | **fällt weg**; bleibt: Start aus einer Idee, Prüfung auf bestehenden Ordner, Slug bestätigen |
| issue-tracker.md | Abschluss: `gh issue close <n>` anbieten | **fällt weg** |
| issue-tracker.md | Worktrees, `Blocked by: <story>#<NN>`, Ordner = Zustand | bleibt (hängt nur am Präfix) |
| story.md | Zeile `GitHub issue: [#n](…)` | ersetzt durch `Nummer: <n>` |
| setup-project | Abschnitt A (GitHub-Repo, `gh auth status`, `gh label create AIassisted`, Vorlage github.md) und AGENTS.md-Absätze zu GitHub-Issues | **fällt weg** |

## Offene Entscheidungen für dich

1. Option A, B oder C? (Empfehlung: A)
2. Commit-Betreff `(#4)` behalten oder kindgerechter, z. B. `(Geschichte 4)`?
   `#` ist kurz und Agenten-Regeln passen darauf; ohne GitHub verlinkt es aber nichts mehr.
3. Zählen auch lokale Branches beim Scan mit (fängt eine angefangene, noch nicht
   committete Geschichte auf demselben Rechner ab), oder nur Ordner?
4. Wo läuft die Doppel-Präfix-Prüfung: nur in start-story, oder auch beim Abschluss
   bzw. vor dem Merge?
5. Braucht `geschichte.md` die Zeile `Nummer:` überhaupt, oder genügt der Ordnername?
