---
description: Aktiviert oder deaktiviert den Pro-Mode (kontextsparende Agent-Varianten). Sinnvoll bei kleinerem Kontextfenster oder knappem Nutzungskontingent, etwa im Claude-Pro-Abo.
argument-hint: enable | disable | status
allowed-tools: shell.exec, file.read
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-pro-mode.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-pro-mode

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Schaltet die `legal-*`-Subagents zwischen Default und Pro-Mode
(kontextsparende `-pro`-Agent-Varianten) um.

## Wozu

Alle Agents (`legal-auditor`, `legal-researcher`, `legal-text-writer` und ihre `-pro`-Varianten)
nutzen den Modell-Alias `opus`. Die `-pro`-Varianten haben denselben Prompt plus ein Protokoll, das
den Kontext klein haelt: nur passende KB-Chunks laden, kurze Zitate, Teil-Laeufe bei grossen Codebases.

Der Pro-Mode aendert nicht das Kontextfenster des Modells. Aktuelle Opus-Modelle laufen laut
[model-config](https://code.claude.com/docs/en/model-config#extended-context) von Haus aus mit 1M.
Wer hart auf 200K begrenzen will, setzt zusaetzlich `CLAUDE_CODE_DISABLE_1M_CONTEXT=1`.

## Subcommands

### `/legal-pro-mode enable`
Aktiviert Pro-Mode. Schreibt einen atomaren Marker:
- Claude Code: `~/.claude/legal-audit-de-pro-mode.json` (ausserhalb des Plugins, ueberlebt Updates)
- Wenn vorhanden: zusaetzlich `~/.codex/legal-audit-de-pro-mode.json` und
  `~/.copilot/legal-audit-de-pro-mode.json`

Bitte den User danach, die CLI-Session neu zu starten, damit der SessionStart-Hook den Marker
sieht und kuenftige Subagent-Dispatches auf `-pro` umlenkt.

### `/legal-pro-mode disable`
Entfernt den Marker auf allen erkannten Plattformen. Dispatches schalten beim naechsten
Session-Start zurueck auf die Default-Agents.

### `/legal-pro-mode status`
Reportet den aktuellen Marker-Zustand pro Plattform (siehe `--json` fuer maschinenlesbar).

## Ablauf

Rufe das Script mit dem entsprechenden Subcommand auf:

```bash
python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" $ARGUMENTS
```

Wenn `$ARGUMENTS` leer ist, gib eine Hilfemeldung mit den drei Subcommands aus und fordere
zu einer Auswahl auf.

Bei `enable`/`disable`: zeige dem User die geschriebenen/entfernten Pfade.

Bei `status`: bei inkonsistentem State (Marker existiert auf einer Plattform, fehlt auf
anderer) den User informieren und `enable` oder `disable` zum Resynchronisieren empfehlen.

## Hinweise

- Pro-Mode laesst die `.claude/agents/*.md`-Dateien **unangetastet**. Es werden ausschliesslich
  Marker im user-scope Persistenz-Verzeichnis gesetzt.
- Der Marker ueberlebt `/plugin install` und Plugin-Updates, weil er im Benutzerordner liegt.
- Die `-pro`-Varianten der Agents werden via `scripts/sync-pro-variants.py` aus den
  Default-Varianten generiert und mit dem Plugin ausgeliefert; der Toggle erzeugt keine Agents. CI prueft die Konsistenz im `validate.yml`.
- Wer eine grosse Codebase im Pro-Mode auditieren will, startet `/legal-audit` je
  Teilverzeichnis.
