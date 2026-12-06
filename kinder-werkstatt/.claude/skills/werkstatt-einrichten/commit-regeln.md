# Commit-Regeln

Wie Agenten in diesem Repo committen. Diese Datei geht jeder allgemeinen
Commit-Regel vor, die eine Sitzung sonst noch lädt.

Diese Datei ist für Agenten. In einer Nachricht an den Menschen gelten die
Sprachregeln aus `AGENTS.md`: `commit` und `branch` werden beim ersten Mal
mit ihrem Bild erklärt, und Technik wie ein sha kommt nicht vor.

Führ nie `git commit`, `git push` oder einen anderen Befehl aus, der in die
Git-Geschichte schreibt, wenn der Mensch dich nicht ausdrücklich bittet, zu
committen oder zu pushen. Dateien zu ändern ist in Ordnung; ob committet
wird, entscheidet der Mensch.

**Ausnahme, Skills, die selbst committen:** Einen Skill zu starten, zu
dessen Ablauf Commits gehören, ist die ausdrückliche Bitte um die eigenen
Commits dieses Skills, und darum, die kurzlebigen branches und Worktrees
anzulegen und zu löschen, die sein Ablauf beschreibt. Das gilt für:

- `/plan-pruefen`, `/code-pruefen`, `/plan-hinweise-klaeren` und
  `/code-hinweise-klaeren`: die Datei mit den Hinweisen nach einer Prüfung,
  und ein Commit pro behandeltem Hinweis;
- `/bauen`: sein `bautagebuch.md`, die branches pro Aufgabe, das
  Zusammenführen und das Verschieben nach `fertig/` beim Abschluss;
- `/vorhaben-starten`, `/idee-beschreiben` und `/unklares-klaeren`: die
  Dateien des Vorhabens und die Aufgaben, die sie schreiben;
- `/werkstatt-einrichten`: die Dateien, die es beim Einrichten anlegt oder
  ergänzt, in einem Commit mit dem Betreff `Werkstatt einrichten`. Das ist
  der eine Commit ohne `(#<n>)` im Betreff, weil es dann noch kein Vorhaben
  gibt. Der Trailer `Assisted-by: AI` gilt auch hier.

Sie stagen nur die Pfade, die sie geändert haben, einzeln mit Namen, nie
`git add -A`. Für die Nummer und die Trailer folgen sie dem Rest dieser
Regeln, und sie pushen nie. `ohne-commit` in den Argumenten eines
Prüf-Skills oder eines `*-hinweise-klaeren` schaltet das ab.

## Nummern im Repo

Jedes Vorhaben hat eine Nummer, die die Werkstatt selbst vergibt (siehe
„Nummer eines Vorhabens“ in `docs/regeln/vorhaben-ablage.md`). Es gibt kein
Konto und keinen Dienst im Netz dafür.

- **branch**: `<n>-<kurzname>`, angelegt mit `git switch -c <n>-<kurzname>`,
  etwa `4-taschengeld-rechner`.
- **Commit-Betreff**: endet mit `(#<n>)`, etwa
  `Zinsen pro Woche ausrechnen (#4)`. Das `#<n>` ist nur die Nummer des
  Vorhabens; es verlinkt nichts.

## Welche Nummer ein Commit trägt

Ein Commit trägt die Nummer des Vorhabens, dem er dient. Normal ist das die
Nummer des branches. Hat der Mensch entschieden, dass die Arbeit an einem
Vorhaben auf dem branch eines anderen Vorhabens läuft, tragen ihre Commits
dort trotzdem ihre eigene Nummer. Zum Beispiel enden die Commits von
Vorhaben 7 auf `3-hund` mit `(#7)`, die von Vorhaben 3 mit `(#3)`.

## Commit-Text einer Aufgabe

Diese Formen liest `/code-pruefen` (und auch `/bauen` und
`/wie-gehts-weiter`), um die Commits einer Aufgabe zu finden. Halt dich
genau daran:

- **Zeile `Aufgabe NN von Vorhaben <n>`** im Text des Commits (nicht im
  Betreff), etwa `Aufgabe 05 von Vorhaben 3`. Sie markiert einen **Commit
  einer Aufgabe**. Commits für das Bautagebuch, für eine Prüfung oder für
  den Abschluss tragen sie nicht. Gefunden werden sie mit
  `git log --grep='^Aufgabe [0-9]* von Vorhaben <n>$'`, die Commits einer
  bestimmten Aufgabe mit `git log --grep='^Aufgabe <NN> von Vorhaben <n>$'`.
- **Zeile `Nahtstellen: …`** im Text des Commits einer Aufgabe: die
  Nahtstellen, an denen die Tests sitzen (siehe `/erst-testen`). Die Achse
  `bauplan` von `/code-pruefen` prüft sie gegen die Aufgabe.
- **Trailer** im letzten Absatz, siehe unten, dazu bei einem Commit einer
  Aufgabe eine Zeile `Co-Authored-By: <Modell> <noreply-Adresse>`, die das
  Modell nennt, das committet hat. Daraus liest `/code-pruefen`, welches
  Modell den Code geschrieben hat, damit ein anderes ihn prüft.

Beispiel:

```
Sparziel anzeigen (#4)

Aufgabe 02 von Vorhaben 4
Nahtstellen: die Ausgabe des Rechners

Assisted-by: AI
Co-Authored-By: <Modell> <noreply-Adresse>
```

## Wenn du committen sollst

1. Schau dir den aktuellen branch an. Passt er auf `^(\d+)-`, etwa
   `4-taschengeld-rechner`, und dient die Arbeit diesem Vorhaben, häng
   ` (#<n>)` an den Commit-Betreff und committe auf dem aktuellen branch.
   Leg keinen neuen branch an.
2. **Commit ohne Nummer im branch**: Fängt der branch nicht mit einer
   Nummer an, halt an und gib dem Menschen diese Auswahl, als eine Nachricht
   mit einer nummerierten Liste nach dem Skill `auswahl-frage`:
   1. **Ein bestehendes Vorhaben**: Die Arbeit gehört zu einem Vorhaben,
      das es schon gibt. Zeig die Vorhaben unter `.vorhaben/` mit Nummer und
      Kurzname, und der Mensch wählt eins.
   2. **Ein neues Vorhaben**: Gibt es kein passendes, bitte den Menschen,
      es mit `/vorhaben-starten "<idee>"` zu beginnen. Den Skill startet
      immer der Mensch selbst. Mit der neuen Nummer geht es weiter wie bei
      1.

   Mit einer Nummer in der Hand kommt eine zweite Auswahl:
   1. **Neuer branch** (mein Vorschlag): `git switch -c <n>-<kurzname>`,
      dann dort committen.
   2. **Auf diesem branch committen**: hier committen, mit ` (#<n>)` am
      Ende des Betreffs.

   Leg keinen branch an, nimm keine Nummer an und entscheide nicht zwischen
   neuem und aktuellem branch, ohne dass der Mensch es sagt.
3. Beende jede Commit-Nachricht mit einem Trailer, der sagt, dass eine KI
   beteiligt war, im letzten Absatz zusammen mit anderen Trailern wie
   `Co-Authored-By:`. Er nennt kein Werkzeug, darum liest er sich gleich,
   egal welcher Agent committet. Seine Form `Schlüssel: Wert` lässt Git den
   ganzen Absatz als Trailer lesen, darum bleibt er englisch:

   ```
   Assisted-by: AI
   Co-Authored-By: <das Modell, wenn das Werkzeug eins einträgt>
   ```

Push nie, außer der Mensch bittet ausdrücklich darum.
