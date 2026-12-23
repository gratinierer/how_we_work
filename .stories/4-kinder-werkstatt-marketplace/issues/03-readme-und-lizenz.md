Label: ready-for-agent
Blocked by: 01

# 03: README und Lizenz

## What to build

Wer das Repo auf GitHub öffnet, liest auf Deutsch und in einfacher Sprache,
was die Werkstatt ist, wie man sie in seinem Programm installiert und was der
erste Schritt ist. Die Lizenz ist klar. Siehe `spec.md`, „README und Lizenz“
und „Sicherheit“.

## Acceptance criteria

- [ ] Die README in `kinder-werkstatt/` hat für Claude Code, Codex CLI und
      Copilot CLI je die zwei Befehle und den ersten Schritt.
- [ ] Für Codex steht da, dass man statt `/` am Anfang eines Befehls `$`
      schreibt.
- [ ] Für Claude Code gelten beide Befehle nur für das eine Projekt; bei
      Codex und Copilot CLI steht, dass es für den ganzen Rechner gilt.
- [ ] Für jedes Programm steht da, wie man die neueste Fassung holt.
- [ ] Ein Satz nennt `npx skills add` für andere Agenten, als nicht getestet.
- [ ] Jeder Befehl passt zur Hilfe des installierten Programms (`--help`).
- [ ] Eine `LICENSE` (MIT) mit Jahr und Name wie in `how_we_work`; die README
      nennt sie und den Vermerk zu Matt Pocock.
- [ ] `SECURITY_RULES.md` rule 3 hat die enge Ausnahme aus `spec.md`;
      `Last reviewed` ist unverändert.
- [ ] `HERKUNFT.md` enthält keine Internet-Adresse mit einem fremden
      Besitzer-Namen mehr; Name des Skills, Autor und Lizenz stehen noch da.
