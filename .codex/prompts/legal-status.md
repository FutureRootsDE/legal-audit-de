---
description: Zeigt den Gesundheits-Status des legal-audit-de-Workspaces (KB-Alter, Platzhalter, Audit-Historie, Hook-Config).
argument-hint: [--verbose | --json]
allowed-tools: shell.exec, file.read, file.glob, search.grep
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-status.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-status

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Diagnose des gesamten Workspace-Zustands. Nutze diesen Command:
- Regelmaessig (alle 4 Wochen) fuer routinemaessige Wartung
- Nach groesseren Audit-Runs, um zu sehen, was aktualisiert werden sollte
- Beim Onboarding einer neuen Session, um zu wissen wo man steht

## Ablauf

1. **Rufe das Status-Script auf:**
   ```bash
   python "${CODEX_PLUGIN_ROOT}/scripts/legal-status.py"
   ```

2. **Bei `--verbose`:** Zusaetzlich pro-Datei-Details anzeigen (alle Stale-Dateien, alle Platzhalter-Zeilen).

3. **Bei `--json`:** Nur JSON-Output (fuer Weiterverarbeitung in Skripten).

## Ausgabe

Gib die Ausgabe des Skripts unveraendert wieder. Sie enthaelt die Abschnitte Knowledge Base,
Platzhalter, Audit-Historie, Hook-Status, Pro-Mode und Empfohlene Aktionen.

## Follow-up

Nach dem Status-Report: schlage dem User konkrete naechste Schritte vor, basierend auf den Findings:
- Wenn Platzhalter > 10: `/legal-update --fix-pending` empfehlen
- Wenn "Veraltet insgesamt" > 0 (`verifiziert-am` aelter als 90 Tage, fehlend oder ungueltig): `/legal-update --stale-only` empfehlen
- Wenn teilverifizierte Dateien > 0: `/legal-update <slug>` fuer die vollstaendige Verifikation empfehlen (`--stale-only` erfasst davon nur die veralteten)
- Wenn abweichende Platzhalter-Formen gemeldet werden: `python "${CODEX_PLUGIN_ROOT}/scripts/find-placeholders.py"` zeigt Datei und Zeile
- Wenn kein Audit > 30 Tage: routinemaessiger Re-Audit des letzten Projekts
- Wenn ein Hook nicht `OK` ist: `FEHLT` oder `LEER` heisst Skript in `.claude/hooks/` pruefen, `NICHT REGISTRIERT` heisst Eintrag in `.claude-plugin/plugin.json` oder `.claude/settings.json` pruefen. Der Check fuehrt die Hooks nicht aus.
- Wenn `pro_mode.variants_complete: false`: Plugin neu installieren; nur im Repo selbst `python "${CODEX_PLUGIN_ROOT}/scripts/sync-pro-variants.py" --apply` empfehlen
- Wenn Pro-Mode ungewollt aktiv ist: `python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" disable` zur Rueckkehr zu den Default-Agents
