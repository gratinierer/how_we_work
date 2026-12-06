---
name: nachbohren
description: "Ein Beispiel-Skill ohne Fehler."
---

# Nachbohren

## Für den Agenten

Lade den Skill `auswahl-frage`. Danach kommt `/bauplan-schreiben`, auch wenn
sein Ordner noch fehlt. Pfade wie `.vorhaben/<n>-<kurzname>/aufgaben/fertig/`
und `scripts/pruefen` sind keine Verweise.

```text
1. Eine Liste im Agenten-Teil
2. zählt nicht?

1. Eine zweite Liste?
```

## Was das Kind sieht

### K1: Eine Wahl

```text
Du entscheidest, wo der Knopf hinkommt.

- oben steht der Titel
- unten ist Platz

1. Unten (mein Vorschlag: Dort sucht man ihn.)
2. Oben

Welche Nummer nimmst du?
```

### K2: Keine Frage

```text
Danke! Ich habe es aufgeschrieben.
```
Am Satzende: /bauen. Und /bauplan-schreiben.
