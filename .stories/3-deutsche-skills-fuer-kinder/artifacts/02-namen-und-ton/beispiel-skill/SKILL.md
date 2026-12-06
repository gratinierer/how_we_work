---
name: unklares-klaeren
description: "Klärt die unklaren Punkte im Rahmen eines Vorhabens mit Probestücken (Skizze, Daten-Skizze, Probebau, Nachschlagen), bevor der Bauplan geschrieben wird. Nur benutzen, wenn der Mensch darum bittet, die unklaren Punkte eines Vorhabens zu klären, oder `unklares-klaeren` aufruft; nie ungefragt starten, etwa wenn offene Fragen nur nebenbei erwähnt werden."
---

# Unklares klären

Abgeleitet von `how_we_work`, Skill `de-risk`, Commit `f6dad8d`.

Dieser Skill hat zwei Teile:

- **Für den Agenten**: die genauen Regeln. Sie dürfen technisch sein.
- **Was das Kind sieht**: die Nachrichten, wörtlich als Beispiel. Halte dich
  an ihren Ton und ihre Länge.

---

## Für den Agenten

### Worum es geht

Jeder Punkt unter **Unklar:** im Rahmen in `vorhaben.md` ist schon ein
Aufgabenzettel unter `.vorhaben/<vorhaben>/aufgaben/`, mit einer Kopfzeile
`Art:` und dem Probestück, das er braucht (siehe `rahmen-festlegen`). Dieser
Skill baut die Probestücke und holt die Entscheidung des Menschen dazu. So
wird der Bauplan aus Antworten geschrieben, nicht aus Vermutungen. Vor diesem
Skill steht keine Prüfung: Rahmen und Probestücke sind billig. Geprüft wird
der Bauplan.

Argument: das Vorhaben (Nummer, Ordnername oder Pfad). Passt es auf kein
Vorhaben oder auf mehrere, frag mit Nachricht K0b nach. Rate nie.

### Regeln für jede Nachricht an das Kind

1. **Ein Punkt pro Nachricht.** Ein Aufgabenzettel, und davon eine offene
   Wahl. Nie zwei Zettel in einer Nachricht. Kein Überblick vorweg außer K1.
2. **Genau eine Frage am Ende**, wenn du auf das Kind wartest. Kein „oder“ in
   der Frage. Bei Auswahl gilt `auswahl-frage`: die Formel „Welche Nummer
   nimmst du?“ ist die Frage. Wartest du nicht, steht keine Frage da.
3. **Kurz.** „du“, Sätze mit höchstens etwa 12 Wörtern, ein Gedanke pro Satz.
   Höchstens etwa 8 Zeilen Text, dazu das Probestück selbst.
4. **Ein Bild beim ersten Mal.** Das Bild vom Probe-Muffin steht in K1. In
   späteren Nachrichten nicht wiederholen.
5. **Keine Technik im Kind-Text.** Kein sha, kein Worktree, kein Subagent,
   kein `Art:`, kein `In Arbeit:`, keine Dateipfade außer dem einen in K6.
   Git-Wörter nur mit ihrer Erklärung aus der Namensliste, einmal.
6. **Wörter aus der Namensliste**: Vorhaben, Rahmen, Probestück, Skizze,
   Bauplan, Aufgabe, Entscheidung.

### 1. Bauen

1. Nimm jeden offenen Aufgabenzettel an der Front: eine Datei in `aufgaben/`
   (nicht in `fertig/`) mit einer Kopfzeile `Art:`, die auf nichts mehr
   wartet (`Wartet auf:` erledigt) und nicht in Arbeit ist (kein
   `In Arbeit: ja`). Genaues steht in `docs/regeln/vorhaben-ablage.md`,
   Abschnitt „Unklares bearbeiten“.
   Gibt es keinen, schick K0 und hör auf.
2. Schick K1. Dann setz bei jedem Zettel `In Arbeit: ja` in die Kopfzeilen
   und speichere, bevor du arbeitest. Starte für jeden Zettel **einen
   Subagenten** mit dem Auftrag aus der Rollen-Liste (unten), passend zum
   Probestück, das der Zettel nennt. Unabhängige Zettel laufen parallel.
3. Jeder Subagent schreibt sein Probestück nach
   `probestuecke/<NN>-<kurzname>/` im Vorhaben-Ordner (siehe „Ergebnisse“)
   und meldet, wo es liegt.

Zettel mit `Art: nachschlagen` werden hier erledigt: schreib die `## Antwort`
mit Verweis auf das Probestück und leg den Zettel ab (siehe „Ergebnisse“).
Das Kind wird dazu nichts gefragt. Zettel mit `Art: ausprobieren` bleiben in
Arbeit, mit verlinktem Probestück, bis Schritt 2.

### 2. Entscheiden lassen

Zeig dem Kind jeden Zettel mit `Art: ausprobieren` einzeln, in der
Reihenfolge der Nummern.

1. Lies aus dem Probestück die **offenen Wahlen** (die Liste „Offene
   Entscheidungen“ des Probestücks). Jede Wahl ist eine eigene Nachricht.
2. Die erste Nachricht zu einem Zettel ist K2: was unklar war, in einem Satz,
   wie man das Probestück anschaut, und die erste Wahl. So schaut man es an:
   - Skizze oder Diagramm: im Chat zeigen (Text oder mermaid);
   - Probebau mit Logik: eine HTML-Datei zum Doppelklicken, Pfad nennen;
   - Probebau mit Bildschirm: ein Startbefehl im Worktree des Probebaus, etwa
     `pnpm proto-<n>-<NN>`.
3. Jede weitere Wahl desselben Zettels ist K3: nur die Wahl, ohne das
   Probestück noch einmal.
4. Hat das Probestück keine offenen Wahlen, frag mit K2b, ob es so passt.
5. Jede Wahl fragst du mit dem Skill `auswahl-frage` (lade ihn mit dem
   Skill-Tool). Dein Vorschlag steht als Nummer 1 mit `(mein Vorschlag)`.
6. Antwortet das Kind nicht mit einer Nummer, schreib in einer Zeile, wie du
   es verstehst (K4), und mach damit weiter, solange das Kind nicht
   widerspricht.
7. Nach der letzten Wahl eines Zettels: schreib die `## Antwort` (alle
   Entscheidungen und den Link zum Probestück), leg den Zettel ab und schick
   K5. K5 hat keine Frage; die nächste Nachricht ist K2 zum nächsten Zettel.

Eine Entscheidung zählt nur, wenn das Kind sie getroffen hat. Es gibt hier
keine Entscheidung durch den Agenten allein (`by=auto` aus dem englischen
Skill gehört zu `deliver` und fällt weg). Ein Zettel ohne Entscheidung bleibt
in `aufgaben/` und in Arbeit.

### Rollen-Liste

Die Aufträge sind fest und stehen hier. Passt keine Rolle, gilt der freie
Auftrag. Die Probestücke selbst schreiben die Subagenten **in einfacher
Sprache** für das Kind, mit einer kurzen Liste „Offene Entscheidungen“, jede
mit Vorschlag.

- **Skizze** (`mockup`): Du bist UI-Designer. Beantworte die Frage des
  Zettels mit einer einfachen Skizze des Bildschirms oder Ablaufs: Aufbau,
  was darauf zu sehen ist, die wichtigen Zustände (leer, Fehler, voll).
  Schreib sie als Text, ASCII-Skizze oder mermaid-Quelltext, dazu eine
  kurze Liste der offenen Entscheidungen. Nimm nur, was im Zettel und in
  `vorhaben.md` steht; erfinde keine Anforderungen.
- **Daten-Skizze** (`datamodel sketch`): Du skizzierst Daten. Beantworte die
  Frage des Zettels mit den Dingen, ihren wichtigsten Feldern und wie sie
  zusammenhängen (wie viele zu wie vielen), und was jede Wahl kostet. Schreib
  es als Text: mermaid-ER-Diagramm plus eine kurze Tabelle der Vor- und
  Nachteile. Lies zuerst, was es schon gibt, und erweitere es; bau nicht um,
  was das Vorhaben nicht anfasst.
- **Probebau** (`spike`): Gib ab an den Skill `probestueck-bauen`. Dort steht,
  was ein Probebau ist, mit Worktree, Branch `proto/<n>-<NN>`, Ablage und
  Push-Regel. Probebauten laufen einzeln nacheinander, weil jeder baut; nur
  Skizze und Daten-Skizze dürfen parallel laufen.
- **frei** (`freeform`): Der Zettel nennt ein Probestück, das keine der drei
  Rollen liefert. Bau genau das, als Text, innerhalb der Frage des Zettels.

**Text bleibt Text.** Muss eine Skizze, Daten-Skizze oder ein freies
Probestück laufen oder Dateien mitbringen, ist es ein **Probebau**: gleicher
Zettel, der Probebau-Auftrag, ein Worktree, ein `proto/`-Branch und der
README-Verweis. Stell dann die Kopfzeile auf `Art: ausprobieren`, damit
Schritt 2 und die Ablage des Probebaus gelten, auch für einen umgestuften
`nachschlagen`-Zettel.

### Ergebnisse

- **Probestück**: `probestuecke/<NN>-<kurzname>/` im Vorhaben-Ordner, ein
  Unterordner pro Probestück, nie lose Dateien in `probestuecke/`. Auch eine
  reine Text-Skizze liegt dort als Datei.
- **Nur Text.** Committe unter `probestuecke/` nur Textdateien; nichts
  Binäres, nichts Erzeugtes. Ein Diagramm wird als Quelltext committet.
  Was nicht Text sein kann, ist ein Probebau: verweise auf seinen Branch.
- **Probebau**: Sein Code bleibt auf dem `proto/`-Branch und kommt nie nach
  `probestuecke/`. Sein Unterordner hat eine `README.md` mit Branch, Frage
  und Entscheidung.
- **Entscheidung**: die `## Antwort` im Zettel, mit Link zum Probestück.
- **Folge für den Rahmen**: Ändert eine Antwort, was zum Vorhaben gehört
  (Was es berührt, Drin, Nicht drin), bekommt die `## Antwort` eine Zeile
  `Folge fuer den Rahmen: <was sich ändert>`. Dieser Skill ändert
  `vorhaben.md` nie; `bauplan-schreiben` übernimmt die Zeile.
- **Ablegen**: nach der `## Antwort` den Zettel nach `aufgaben/fertig/`
  verschieben, sonst nimmt Schritt 1 ihn wieder und `Wartet auf:` zählt ihn
  noch. Dann in `landkarte.md` unter „Bisher entschieden“ eine Zeile mit dem
  Kern und dem Link anhängen (die Landkarte legt `rahmen-festlegen` an).

### Fertig, wenn

- jeder Zettel an der Front in Arbeit ist und einen Subagenten bekam;
- jeder `nachschlagen`-Zettel beantwortet und in `aufgaben/fertig/` ist;
- jeder `ausprobieren`-Zettel entweder eine Entscheidung des Kindes in der
  `## Antwort` hat und in `aufgaben/fertig/` liegt, oder noch in Arbeit ist,
  mit verlinktem Probestück;
- `probestuecke/` nur Textdateien enthält, ein Unterordner pro Probestück;
- kein Worktree übrig ist und nichts gepusht wurde, außer das Kind hat
  darum gebeten.

Commits dieses Skills folgen `docs/regeln/commit-regeln.md`: Betreff endet
mit `(#<n>)`, die lokale Nummer des Vorhabens; nur benannte Pfade stagen.

### Abschluss

Am Ende, ohne Bericht-Datei, in dieser Reihenfolge, jedes als eigene
Nachricht:

1. **K6, der Rückblick**: eine Zeile pro Zettel, den dieser Lauf angefasst
   hat: Nummer, die Frage in Kurzform, die Antwort in Kurzform, Stand
   (`geklärt`, `wartet auf dich`, `wartet auf etwas anderes`). Keine Tabelle,
   keine Markdown-Links. Danach jede `Folge fuer den Rahmen` in einem Satz.
   Zum Schluss der Pfad von `landkarte.md` als Code. K6 hat keine Frage,
   wenn danach K7 oder K8 kommt.
2. **K7, Funde für woanders**: pro Fund eine eigene Nachricht mit einer
   Frage: aufschreiben als Aufgabe im passenden Vorhaben?
3. **K8 „weiter?“**: Ist kein unklarer Punkt mehr offen, biete
   `bauplan-schreiben` an. Ein Ja startet ihn in dieser Sitzung als Aufruf
   des Kindes; alles andere beendet den Lauf. Ist noch etwas offen, schick
   K8b ohne Frage und hör auf.

Braucht: die unklaren Zettel, angelegt von `rahmen-festlegen`. Danach:
`bauplan-schreiben`, sobald kein unklarer Zettel mehr offen ist.

---

## Was das Kind sieht

Beispiel: Vorhaben `4-taschengeld-rechner` mit zwei unklaren Punkten.
Zettel 01 ist eine Skizze (`ausprobieren`), Zettel 02 ist Nachschlagen.

### K0: Nichts ist unklar

```text
In deinem Vorhaben „Taschengeld-Rechner“ ist nichts mehr unklar.
Hier gibt es für mich nichts zu tun.
```

K0 hat keine Frage: Der englische Skill endet hier ohne Angebot, und das
bleibt so.

### K0b: Welches Vorhaben?

```text
Ich habe zwei Vorhaben gefunden, die passen könnten.

1. 4-taschengeld-rechner
2. 5-taschenlampe

Welche Nummer nimmst du?
```

### K1: Ich fange an (keine Frage)

```text
Im Vorhaben „Taschengeld-Rechner“ sind noch 2 Dinge unklar.
Für jedes baue ich ein kleines Probestück.
Das ist wie ein Probe-Muffin, bevor du den ganzen Kuchen backst.
Das dauert einen Moment.
```

### K2: Erstes Probestück, erste Wahl

```text
Punkt 1 von 1 zum Anschauen: Wie sieht der Rechner aus?

Hier ist meine Skizze:

  +-----------------------------+
  |  Taschengeld pro Woche:     |
  |  [   5 Euro   ]             |
  |                             |
  |  Nach 10 Wochen hast du:    |
  |  50 Euro                    |
  |                             |
  |        [ Ausrechnen ]       |
  +-----------------------------+

Eine Sache musst du entscheiden.
Wo soll der Knopf „Ausrechnen“ sein?

1. Unten (mein Vorschlag: Dort sucht man ihn, wenn man fertig getippt hat.)
2. Oben
3. Kein Knopf, der Rechner rechnet beim Tippen

Welche Nummer nimmst du?
```

### K2b: Probestück ohne offene Wahl

```text
Punkt 1 von 1 zum Anschauen: Wie sieht der Rechner aus?

Hier ist meine Skizze:
  ...

1. Passt so (mein Vorschlag)
2. Passt nicht, ich sage dir, was anders sein soll

Welche Nummer nimmst du?
```

### K3: Nächste Wahl zum selben Probestück

```text
Noch eine Sache zur Skizze, Frage 2 von 2.
Soll der Rechner auch Euro-Cent zeigen?

1. Nein, nur ganze Euro (mein Vorschlag: Das ist leichter zu lesen.)
2. Ja, mit Cent

Welche Nummer nimmst du?
```

### K4: Das Kind antwortet mit eigenen Worten

Das Kind schreibt: „unten, aber in grün“

```text
Ich verstehe das so: Der Knopf kommt nach unten und wird grün.
```

Danach geht es ohne Frage mit der nächsten Wahl (K3) weiter.

### K5: Ein Punkt ist fertig (keine Frage)

```text
Danke! Ich habe aufgeschrieben: Knopf unten und grün, nur ganze Euro.
```

### K6: Rückblick (keine Frage, K8 folgt)

```text
Das haben wir heute geklärt:

- 01 Wie sieht der Rechner aus? Knopf unten und grün, nur ganze Euro. Geklärt.
- 02 Wie viel Zinsen gibt eine Bank? Ich habe nachgeschlagen: etwa 1 bis 3 Prozent im Jahr. Geklärt.

Eine Sache ändert den Rahmen: Der Rechner zeigt jetzt auch Zinsen.

Alles steht in der Landkarte: `.vorhaben/4-taschengeld-rechner/landkarte.md`
```

### K7: Ein Fund gehört woanders hin

```text
Beim Nachschlagen habe ich etwas gefunden, das nicht hierher gehört:
Im Vorhaben „Taschenlampe“ fehlt noch, wie hell sie sein soll.
Soll ich das als Aufgabe für „Taschenlampe“ aufschreiben?
```

### K8: Weiter?

```text
Fertig mit „Unklares klären“. Nichts ist mehr unklar.
Als Nächstes käme der Bauplan.
Das ist wie die Anleitung bei einem Lego-Set: Darin steht genau, was gebaut wird.
Sollen wir gleich weitermachen?
```

### K8b: Es ist noch etwas offen (keine Frage)

```text
Punkt 01 wartet noch auf deine Entscheidung.
Wenn du so weit bist, schreib: /unklares-klaeren 4
```
