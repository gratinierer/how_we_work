# 02 — Namen und Ton: Mockup

Antwort-Entwurf zu Ticket 02. Text-Mockup des „Bildschirms“, den ein Kind
sieht: das Gespräch mit den Skills.

## Was hier liegt

- [`namensliste.md`](namensliste.md): deutsche Namen für alle 17 Skills, die
  erzeugten Ordner und Dateien, Kopfzeilen, Status-Werte und die festen
  Formeln aus `decision-form`. Je mit Kind-Erklärung und Alternative.
- [`bilder.md`](bilder.md): pro Stelle, an der ein Skill etwas vom Menschen
  braucht, ein Alltagsbild und die eine Frage am Ende der Nachricht.
- [`beispiel-skill/SKILL.md`](beispiel-skill/SKILL.md): `de-risk` komplett
  neu als `unklares-klaeren`. Oben die Regeln für den Agenten, unten die
  Nachrichten, die das Kind sieht (K0 bis K8), wörtlich.

## Die wichtigsten Entscheidungen im Entwurf

- **Bildwelt Werkstatt**: Repo = Werkstatt, Story = Vorhaben, Spec =
  Bauplan, Ticket = Aufgabe, Artifact = Probestück, Finding = Hinweis. Sie
  liefert die Namen; bei den Fragen an das Kind darf ein anderes Alltagsbild
  (Schule, Küche, Spiel) stehen, wenn es besser passt.
- **Schritt für Schritt** als feste Regeln im Agenten-Teil: ein Punkt pro
  Nachricht, genau eine Frage am Ende, kein „oder“ in der Frage, Bild nur
  beim ersten Mal, Nachrichten ohne Entscheidung ohne Frage.
- **Auswahl-Frage endet mit „Welche Nummer nimmst du?“**: Die feste Formel
  ist selbst die eine Frage. `(recommended)` wird `(mein Vorschlag)`.
- **Probestücke mit mehreren offenen Wahlen** werden Wahl für Wahl gefragt,
  nicht als Block. Das Probestück erscheint nur in der ersten Nachricht.
- **Der englische Bericht** (Tabelle, Folgen, Funde, Pfad, Angebot in einer
  Nachricht) wird in Rückblick, je eine Nachricht pro Fund, und „weiter?“
  zerlegt.
- **Weggefallen** im Beispiel-Skill: `by=auto`, der Aufruf durch `deliver`
  und alles zu GitHub, weil `deliver` und GitHub draußen sind.

## Offene Entscheidungen für dich

1. **Wort für Story: `Vorhaben`, `Geschichte` oder `Projekt`?**
   Empfehlung: `Vorhaben`. „Geschichte“ klingt nach Märchen. „Projekt“
   beißt sich mit der Werkstatt selbst (`werkstatt-einrichten` richtet das
   ganze Projekt ein).
2. **Name für `de-risk`: `unklares-klaeren` oder `ausprobieren`?**
   Empfehlung: `unklares-klaeren`. Es sagt, wozu der Skill da ist; zum
   Klären gehört auch Nachschlagen, nicht nur Ausprobieren.
3. **Gilt „eine Frage pro Nachricht“ auch für `nachbohren` und
   `rahmen-festlegen`?** Heute stellt `grilling` eine ganze Runde
   nummerierter Fragen auf einmal, und `frame` zeigt den ganzen Rahmen. Das
   widerspricht der neuen Vorgabe, ändert aber einen Ablauf, der laut Rahmen
   gleich bleiben sollte. Empfehlung: ja, eine Frage pro Nachricht und den
   Rahmen Teil für Teil zeigen; die Reihenfolge der Fragen (Front des
   Entscheidungsbaums) bleibt.
4. **Triage-Labels: nur `Wer: agent` und `Wer: mensch`?** `needs-triage`,
   `needs-info` und `wontfix` als Label braucht keiner der mitgenommenen
   Skills. Empfehlung: ja, nur diese zwei; die Einrichtung fragt nicht mehr
   danach.
5. **Kopfzeilen und Status-Werte ohne Umlaute?** Urteil 01 gilt für Namen
   von Skills, Dateien und Ordnern. Kopfzeilen (`Folge fuer den Rahmen:`,
   `Probestueck:`) und Status-Werte (`erledigt`, `bleibt-so`, `ersetzt`)
   sind Wörter, die der Agent sucht. Empfehlung: auch ASCII, und wo es geht
   Wörter ohne Umlaut wählen (`ersetzt` statt `überholt`), damit es kaum
   auffällt.

Urteil: übernommen, mit `idee-beschreiben` statt `rahmen-festlegen`; siehe Answer in Ticket 02 (2026-12-06).
