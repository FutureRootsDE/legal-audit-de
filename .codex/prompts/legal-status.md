---
description: Zeigt den Gesundheits-Status des legal-audit-de-Workspaces (KB-Alter, Platzhalter, Audit-Historie, Hook-Config).
argument-hint: [--verbose | --json]
allowed-tools: shell.exec, file.read, file.glob, search.grep
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-status.md
  Regenerate via: python3 scripts/sync-platforms.py --apply
-->
# /legal-status

Diagnose des gesamten Workspace-Zustands. Nutze diesen Command:
- Regelmaessig (alle 4 Wochen) fuer routinemaessige Wartung
- Nach groesseren Audit-Runs, um zu sehen, was aktualisiert werden sollte
- Beim Onboarding einer neuen Session, um zu wissen wo man steht

## Ablauf

1. **Rufe das Status-Script auf:**
   ```bash
   python "${CODEX_PROJECT_DIR}/scripts/legal-status.py"
   ```

2. **Bei `--verbose`:** Zusaetzlich pro-Datei-Details anzeigen (alle Stale-Dateien, alle Platzhalter-Zeilen).

3. **Bei `--json`:** Nur JSON-Output (fuer Weiterverarbeitung in Skripten).

## Ausgabe

Gib die Ausgabe des Skripts unveraendert wieder. Sie enthaelt die Abschnitte Knowledge Base,
Platzhalter, Audit-Historie, Hook-Status, Pro-Mode und Empfohlene Aktionen.

## Follow-up

Nach dem Status-Report: schlage dem User konkrete naechste Schritte vor, basierend auf den Findings:
- Wenn Platzhalter > 10: `/legal-update --fix-pending` empfehlen
- Wenn Stale-Dateien > 0 (`verifiziert-am` 90 Tage oder aelter, ersatzweise `aktualisiert`): `/legal-update --stale-only` empfehlen
- Wenn teilverifizierte Dateien > 0: `/legal-update <slug>` fuer die vollstaendige Verifikation empfehlen (`--stale-only` erfasst sie nicht)
- Wenn abweichende Platzhalter-Formen gemeldet werden: `python scripts/find-placeholders.py` zeigt Datei und Zeile
- Wenn kein Audit > 30 Tage: routinemaessiger Re-Audit des letzten Projekts
- Wenn Hook-Probleme: auf Hook-Scripts in `.claude/hooks/` hinweisen
- Wenn `pro_mode.variants_complete: false`: `python3 scripts/sync-pro-variants.py --apply` empfehlen
- Wenn Pro-Mode aktiv aber `legal-status` zeigt ungewollte Modell-Fehler: `python3 scripts/legal-audit-pro-mode.py disable` zur Rueckkehr in 1M-Default
