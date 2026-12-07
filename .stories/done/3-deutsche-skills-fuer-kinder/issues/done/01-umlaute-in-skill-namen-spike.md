# 01 — Umlaute in Skill-Namen: `prüfen` oder `pruefen`?

Label: ready-for-human
Type: prototype
Claimed: yes

## Question

Dürfen deutsche Skill-Bezeichner Umlaute und ß enthalten (`plan-prüfen`,
`geschichte-schließen`) oder müssen sie ASCII bleiben (`plan-pruefen`)?
Zu prüfen, mit einem Wegwerf-Skill in einem Scratch-Repo:

- Claude Code: Wird ein Ordner `.claude/skills/plan-prüfen/` mit
  `name: plan-prüfen` gefunden, als `/plan-prüfen` aufrufbar und vom Modell
  per Skill-Tool geladen? Was sagt die Doku zu erlaubten Zeichen im `name`?
- Andere Agenten, die `AGENTS.md` und `.claude/skills/` lesen (GitHub
  Copilot, Cursor): Was steht in ihrer Doku dazu?
- Tippen: Wie gut lässt sich `ü` auf gängigen Tastaturen und in der
  Autovervollständigung eingeben?

Gilt auch für Datei- und Ordnernamen, die die Skills erzeugen
(`prüfung.md`, `.geschichten/`).

Artifact: ein kurzer Spike-Bericht mit dem Ergebnis pro Agent und einer
Empfehlung, unter `artifacts/01-umlaute-spike/`. Wird mit dem Urteil des
Users entschieden.

Context: `story.md` (Frame: In, „Alle Skill-Bezeichner auf Deutsch“).

## Answer

Urteil des Users am 2026-12-06: Option 1, Namen ohne Umlaute.

- Die Namen von Skills, Dateien und Ordnern schreiben Umlaute und ß als
  ASCII: `ue`, `oe`, `ae`, `ss`. Beispiele: `plan-pruefen`,
  `geschichte-schliessen`, `pruefung.md`.
- Im Text selbst bleiben die Umlaute normal.
- Begründung: Claude Code kann Umlaute in Namen, im Test getippt und auch auf
  Nachfrage in normalen Worten. Die Doku von Copilot und Cursor erlaubt aber
  vermutlich nur a–z. Dazu kommen das Tippen auf Tastaturen, die nicht
  deutsch sind, und die Git-Anzeige
  `"pr\303\274fung.md"`. ASCII gilt dagegen überall sicher.

Artifact: [artifacts/01-umlaute-spike/README.md](../artifacts/01-umlaute-spike/README.md),
der Spike liegt auf dem lokalen Branch `proto/3-01-umlaute-spike` (Commit
`2c49968`, nicht gepusht).
