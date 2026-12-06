# 3-deutsche-skills-fuer-kinder: review

Review record for this story. The journal lists every pass over it — reviews
and walkthroughs, distinguished by `Kind`; the
findings table lists what each pass found and what became of it. Rows are
never deleted — a fixed finding flips to `resolved`, it does not disappear.

Statuses: `open` / `resolved` / `wontfix` / `superseded` / `advisory`.
Axes: `factual` / `consistency` / `completeness` / `convention` / `staleness` / `rules`.
Conventions: `docs/agents/issue-tracker.md`, section "Review file".

## Review journal

| Date | Kind | Reviewed | By | Findings | Notes |
|---|---|---|---|---|---|
| 2026-12-06T13:30 | review | 6dbcdbed48 | claude-sonnet-5-5 (dispatched; story authored by claude-opus-5-5, orchestrator claude-opus-5-5) | 14 new (5 advisory), 9 open | full: first review; auto round 1; same-family reviewer, weaker independence (no other vendor available); no ADRs; SECURITY_RULES passes |

## Findings

| # | Status | Axis | Affects | Description | Comments |
|---|---|---|---|---|---|
| R1 | resolved | completeness | spec.md (Ort und Umfang, Out of Scope); 07, 09, 10, 11 | `codebase-design` is Out, yet the translated skills read its `MATERIALITY.md` (review-story, address-*, review-code) and `MINIMAL-CHANGE.md` (review-code, implement-story), tdd calls the skill; also unmapped: `review-story/rules-axis.md`, `next.md`, `review-code/smell-baseline.md`, `tdd/mocking.md`, `tdd/tests.md`, `agents/openai.yaml`; no ticket carries them and the Pocock licence list would grow. | 2026-12-06 auto: fixed: spec "Ort und Umfang" maps every helper file to its German skill and ticket (MATERIALITY/MINIMAL-CHANGE ship as helper files of plan-pruefen/code-pruefen, the skill codebase-design stays out), licence list extended; ACs added to 07, 09, 10, 11 |
| R2 | resolved | consistency | 04, 05, 06, 07, 08, 09, 10; spec.md (Testing Decisions) | The `scripts/pruefen` check "kein Verweis auf einen Skill, den es nicht gibt" fails each ticket's own AC "läuft ohne Fehler", because every skill offers its successor built in a later ticket; also unspecified whether the valid set is a fixed list of 17 or the folders present. | 2026-12-06 auto: fixed: the reference check validates against the fixed list of the 17 German names kept in the script, not the folders present, so a skill may name a successor a later ticket builds; spec Testing Decisions and 04 updated |
| R3 | resolved | completeness | 05; spec.md (werkstatt-einrichten entscheidet selbst) | 05's AC names only the ticket-03 rules for `vorhaben-ablage.md`, but the skills defer to it for everything the 372-line `issue-tracker.md` holds (workflow, conventions, review/code-review file, implementation gate and sha test, closing, worktrees, wayfinding) and the AGENTS.md gates (before implementing, before closing, start-of-task); 05 is under-specified and likely too big. | 2026-12-06 auto: fixed: filed the rule-template translation (every needed issue-tracker.md section, commit-policy.md without GitHub) as new ticket 14, blocked by 04; 05 now waits on 14 and its AC names the AGENTS.md gates |
| R4 | resolved | completeness | spec.md (Namen und Schreibweise); namensliste.md; 09, 10, 11 | Parsed fixed names are undecided: journal `Kind` values (`review`, `code-review`, `walkthrough`, `check`), finding axes and `R`/`C` prefixes, the `Last reviewed:` header key review-code greps (40-day rule), the commit-body conventions (`Issue NN of story <n>`, `Seams:`, model `Co-Authored-By`), and arguments like `nocommit`, `check=force`. | 2026-12-06 auto: fixed: spec "Namen und Schreibweise" gains a table of the parsed names (journal kinds, axes, P/C prefixes, Zuletzt geprueft:, commit-body texts, arguments; trailers stay English), decided as standard per the user's rule; 09 and 10 ACs point at it |
| R5 | open | completeness | spec.md (Ort und Umfang); 04–13 | Not decided how the English `implement-story`/`review-code` run these tickets when the story lives here and the code in the empty target repo: its step 0 needs filled `CODING_STANDARDS.md`/`SECURITY_RULES.md` there, worktrees/`impl/3-NN` branches/`(#3)` commits have no home, and 04 cites this repo's rule numbers and `scripts/pruefen` instead of `scripts/check`. | 2026-12-06 auto: needs the user (8b59267): where the build runs (English implement-story/review-code here vs. in the target repo, which needs filled rule files, scripts/check and a branch) is a product/process decision the story does not record |
| R6 | open | rules | 05; spec.md (werkstatt-einrichten entscheidet selbst); 04 | `.gitignore` "mit erkannten Sprachen" implies setup-project step 4's fetch of `github/gitignore` templates from GitHub: an unpinned download (SECURITY_RULES rule 6), contrary to "kein GitHub/offline", and flagged by 04's no-GitHub check; the replacement is undecided. | |
| R7 | open | consistency | 07, 08; spec.md (Namen und Schreibweise) | The spec says "Rahmen" becomes "Idee", but 08's AC and the example skill still use the key `Folge fuer den Rahmen:`; one fixed key is needed. | |
| R8 | open | consistency | 04, 05; spec.md (Testing Decisions) | `scripts/pruefen` means two things: the target repo's skill linter (04) and the kid-project check skeleton `werkstatt-einrichten` scaffolds (05); with "never overwrite" the skeleton never lands in the target repo, and 05's AC "läuft im Ziel-Repo ohne Fehler" is ambiguous. | |
| R9 | open | completeness | 11; spec.md (Aufbau jedes Skills) | 11's AC drops the closing gate (close only once a `code-review` row reaches the last commit with no open finding) and the split final report is assigned only to `unklares-klaeren`, though `bauen`, `plan-pruefen`, `code-pruefen` also end in long reports. | |
| R10 | advisory | completeness | 08 | 08 waits only on 06 though its `Art:` gate is resolved by 07's skill; weakly testable. failed test: dependency not wrong, 13 closes the loop. | |
| R11 | advisory | consistency | 06 | 06's AC puts the `Art:` tickets and `landkarte.md` in `vorhaben-starten`'s end state, while start-story hard-stops before filing them unless the offer is accepted. failed test: reads as "after the whole step", cheap to settle in the build. | |
| R12 | advisory | staleness | story.md (In); map.md (Fog) | story.md In lacks the frame impacts of tickets 02/03, and map.md Fog still lists two questions the spec answered. failed test: spec carries both; frame churn does not stale a review. | |
| R13 | advisory | convention | issues/done/01–03 | Closed tickets keep `Label: ready-for-human`. failed test: existing practice in story 2, trivial cost. | |
| R14 | advisory | consistency | 13; spec.md | "No English text" exempts only `commit`/`branch`, but trailers `Assisted-by: AI` / `Co-Authored-By` are English. failed test: machine-parsed trailers, one sentence settles it. | |
