---
description: Aktualisiert das legal-audit-de Plugin selbst (neue Plugin-Version vom Marketplace ziehen) UND refreshed die KB gegen Primärquellen. All-in-One-Update.
argument-hint: [--plugin-only | --kb-only | --dry-run]
allowed-tools: shell.exec, file.read, file.write, http.get, spawn_agent
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-audit-de-update.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-audit-de-update

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geöffnet: setze dann überall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Kombinierter Update-Befehl, der zwei Dinge parallel erledigt:

1. **Plugin-Update** — holt die neueste Version von `legal-audit-de` aus dem Marketplace (neue Commands, Agents, Skills, Hooks, KB-Struktur)
2. **KB-Update** — aktualisiert die Wissensdatenbank gegen Primärquellen (Gesetze, Urteile, Behörden-Leitlinien)

Damit gehst du sicher, dass dein lokales Plugin sowohl funktional als auch inhaltlich auf dem aktuellen Stand ist.

## Wichtig

> Dieses Plugin ist **keine Rechtsberatung** im Sinne des § 2 RDG. Auch nach einem Update gilt: jede Ausgabe muss vor produktivem Einsatz durch einen zugelassenen Rechtsanwalt geprüft werden. Updates schließen nicht aus, dass neue Gesetzesänderungen oder Urteile noch nicht in die KB eingepflegt sind — prüfe `/legal-status --verbose` nach dem Update.

## Flags

### `/legal-audit-de-update` (Standard)
Führt beide Schritte in Reihenfolge aus: Plugin-Update zuerst, dann KB-Update.

### `/legal-audit-de-update --plugin-only`
Nur Plugin-Code aktualisieren (Commands, Agents, Hooks). KB bleibt unverändert.

### `/legal-audit-de-update --kb-only`
Nur Knowledge-Base-Dateien aktualisieren. Plugin-Code bleibt unverändert.

### `/legal-audit-de-update --dry-run`
Zeigt nur an, was aktualisiert würde, ohne tatsächlich etwas zu ändern. Hilfreich vor produktiven Systemen.

## Pro-Mode-Awareness (vor Subagent-Dispatches beachten)

Wenn der SessionStart-Hook einen "PRO-MODE AKTIV"-Block eingespielt hat oder
`python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" status --json` `any_enabled: true` zeigt, dann
**dispatche `legal-researcher-pro` statt `legal-researcher`**.

## Pflichtablauf

### Schritt 1 — Vor-Status festhalten

Aktueller Stand als Baseline für den Diff-Report:

```bash
python "${CODEX_PLUGIN_ROOT}/scripts/legal-status.py" --json > /tmp/legal-status-pre.json
```

### Schritt 2 — Plugin-Update (falls nicht `--kb-only`)

**Claude führt folgendes an den User zurück — Plugin-Updates müssen via Claude-Code-CLI laufen, nicht via Plugin-intern:**

```
/plugin marketplace update futureroots-legal
```

Dieser eingebaute Command refreshed das Marketplace-Clone lokal. Nach dem Refresh:

```
/plugin install legal-audit-de@futureroots-legal
```

reinstalliert das Plugin in die aktuelle Version (Claude Code erkennt die Version aus `plugin.json` und ersetzt den Cache nur bei Änderung).

**Alternative** falls das Plugin direkt über einen Git-Clone installiert wurde: manuelles `git pull` im Verzeichnis des Clones.

### Schritt 3 — KB-Update (falls nicht `--plugin-only`)

Dispatch den `legal-researcher`-Agent (bei aktivem Pro-Mode: `legal-researcher-pro`) im "Stale-Only"-Modus:

- Agent prüft jede KB-Datei mit `verifiziert-am` älter als 90 Tage, fehlend oder ungültig gegen Tier-1-Primärquellen
- Aktualisiert Frontmatter-Felder `aktualisiert:` und `verifiziert-am:`
- Markiert nicht verifizierbare Stellen mit `<<VERIFIKATION AUSSTEHEND>>`
- Schreibt ein Log nach `.claude/logs/kb-update-<timestamp>.log`

Äquivalent zu:

```
/legal-update --stale-only
```

Bei `--dry-run`: Agent läuft nur im Check-Modus, schreibt keine Änderungen.

### Schritt 4 — Post-Status und Diff

Nach beiden Updates:

```bash
python "${CODEX_PLUGIN_ROOT}/scripts/legal-status.py" --json > /tmp/legal-status-post.json
```

Diff-Report ausgeben:

- Plugin-Version alt vs. neu
- Anzahl KB-Dateien aktualisiert
- Neu eingeführte `<<VERIFIKATION AUSSTEHEND>>`-Stellen
- Geänderte Rechtsgrundlagen (wenn Agent Gesetzes-Updates erkannt hat, z. B. eine neue Verordnung)

## Output

```
=== legal-audit-de Update Report ===
Datum:        <YYYY-MM-DD HH:MM>
Plugin:       <alt> → <neu>  (oder: bereits aktuell)
KB:           <n> Dateien geprüft
              <n> aktualisiert, <n> neue VERIFIKATION-AUSSTEHEND-Stellen
              <n> Dateien älter als 180 Tage — empfohlen: manuelle Review

Wichtige Änderungen:
  • [<Severity>] <verifizierte Änderung mit Quelle> — <kb-datei> aktualisiert
  (nur Änderungen aufführen, die der Lauf tatsächlich gefunden und belegt hat)

Nächste Schritte:
  1. Review der <n> alten Dateien: `/legal-kb <slug>` + manuelle Verifikation
  2. Pending-Stellen auflösen: `/legal-update --fix-pending`
  3. Nach wesentlichen Rechts-Änderungen: bestehende Audits mit `/legal-audit <pfad> --compare` neu prüfen
```

## Nach Abschluss

- Das Update-Log liegt unter `.claude/logs/plugin-update-<timestamp>.log`
- Bestehende Audit-Outputs in `docs/legal-audit/` sind **nicht** automatisch aktualisiert. Bei wesentlichen Rechts-Änderungen bitte `/legal-audit <projekt> --compare` ausführen, um einen Diff-Report zu erhalten.
- Bei kritischen Updates (z. B. neues BGH-Urteil mit Unterlassungs-Implikation): aktive Kunden-Projekte prüfen.

## Haftungsausschluss

Das automatische Plugin- und KB-Update ersetzt **nicht** die manuelle Prüfung wichtiger Rechts-Änderungen durch einen Fachanwalt. Die KB wird bestmöglich aktualisiert, aber:

- Neue Gesetze werden erst nach Aufnahme in die KB wirksam
- Nicht verifizierbare Änderungen bleiben als Platzhalter und müssen manuell aufgelöst werden
- Die Primärquellen-Verfügbarkeit ist nicht garantiert (Server-Ausfälle, Struktur-Änderungen)

**Bei Zweifel: /legal-verify zu Fachanwalt + manuelle Pflege.**

## Siehe auch

- `/legal-status [--verbose]` — Plugin-Gesundheit prüfen vor/nach Update
- `/legal-update [slug|--stale-only|--all|--fix-pending]` — granulares KB-Update
- `/plugin marketplace update futureroots-legal` — reiner Marketplace-Refresh
