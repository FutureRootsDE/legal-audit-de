---
description: Aktualisiert einen KB-Artikel oder die gesamte Knowledge Base (Primaerquellen-Recherche, YAML-Frontmatter-Update).
argument-hint: [thema-slug | --all | --stale-only | --fix-pending]
allowed-tools: shell.exec, file.read, file.write, file.edit, file.glob, search.grep, http.get, spawn_agent
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-update.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-update

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Aktualisiere Rechts-KB-Inhalte gegen Primaerquellen.

## Schreibziel pruefen (vor der ersten Aenderung)

Enthaelt der Plugin-Ordner `${CODEX_PLUGIN_ROOT}` den Pfadteil `plugins/cache` (unter Windows `plugins\cache`), laeuft das installierte Plugin. Gib dann vor der ersten Aenderung diesen Hinweis aus und frage, ob du trotzdem fortfahren sollst:

> Aenderungen an der Knowledge Base landen im Plugin-Cache und gehen beim naechsten Plugin-Update verloren. Fuer dauerhafte KB-Pflege klone das Repo `FutureRootsDE/legal-audit-de`, fuehre `/legal-update` dort aus und reiche die Aenderung als Pull Request ein.

In einem Klon des Repos entfaellt der Hinweis.

## Pro-Mode-Awareness (vor jedem Subagent-Dispatch beachten)

Wenn der SessionStart-Hook einen "PRO-MODE AKTIV"-Block eingespielt hat oder
`python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" status --json` `any_enabled: true` zeigt, dann
**dispatche `legal-researcher-pro` statt `legal-researcher`**.

## Modi

### `/legal-update <slug>`
Aktualisiere genau eine KB-Datei (z.B. `/legal-update tdddg`).

### `/legal-update --stale-only`
Finde alle Dateien, deren `verifiziert-am:` aelter als 90 Tage ist, fehlt oder ungueltig ist, und aktualisiere alle. Massgeblich ist allein die vollstaendige Verifikation: weder `aktualisiert:` (letzte Bearbeitung) noch `teilverifiziert-am:` (Teilpruefung) ersetzen sie. Teilverifizierte Dateien mit aktuellem `verifiziert-am:` werden nicht erfasst; vervollstaendige sie einzeln per `/legal-update <slug>`.

Die Liste liefert `kb.stale_files` aus:
```bash
python "${CODEX_PLUGIN_ROOT}/scripts/legal-status.py" --json --verbose
```

### `/legal-update --all`
Aktualisiere alle KB-Dateien (nur bewusst nutzen — toolintensiv).

### `/legal-update --fix-pending` (empfohlen fuer Routine-Wartung)
Scant die KB nach `<<VERIFIKATION AUSSTEHEND>>`- und `<<UNVERIFIZIERT>>`-Platzhaltern und dispatcht den `legal-researcher`-Agent gezielt auf jeden Fund. Loest damit die beim initialen KB-Befuellen markierten Recherche-Luecken auf.

**Ablauf:**
1. Liste aller Platzhalter ermitteln:
   ```bash
   python "${CODEX_PLUGIN_ROOT}/scripts/find-placeholders.py" --json
   ```
2. Dispatch `legal-researcher`-Agent (bei aktivem Pro-Mode: `legal-researcher-pro`) mit der Platzhalter-Liste als Input.
3. Agent recherchiert jeden Platzhalter gegen Tier-1-Primaerquelle und ersetzt ihn durch das verifizierte Zitat (oder bestaetigt Ausstehend-Status mit Begruendung).
4. Frontmatter-Updates pro Datei, Log-Eintrag in `.claude/logs/kb-updates.log`.

**User-Bestaetigung:** Vor jedem Edit zeigt der Agent den konkreten Diff und bittet um OK. Das schuetzt vor versehentlichen Massenaenderungen.

**Optionaler Vorab-Schritt:** `python "${CODEX_PLUGIN_ROOT}/scripts/verify-citations.py" --only-pending` prueft die Bundesgerichts-Aktenzeichen mit Marker vorab gegen die Rechtsinformations-API des Bundes (optional, Testphase, nur sieben Bundesgerichte). Treffer liefern ECLI und Datum als Primaerbeleg; "kein Treffer" ist kein Gegenbeweis, und ein API-Ausfall ersetzt nie die Tier-1-Kaskade.

## Ablauf pro Datei

1. **Dispatch `legal-researcher`-Agent** (bei aktivem Pro-Mode: `legal-researcher-pro`) mit:
   - Zielthema / Gesetzestext / Urteil
   - Aktuelle YAML-Frontmatter-Felder (quelle-primaer, verifiziert-am)
   - Auftrag: "Pruefe die unten stehende Datei gegen die Primaerquelle. Liste alle Abweichungen (Paragraphen-Aenderungen, neue Urteile, Aufhebungen, Behoerden-Beschluesse)."

2. **Quellen-Kaskade** (immer in dieser Reihenfolge):
   1. `eur-lex.europa.eu` fuer EU-Recht (konsolidierte Fassung)
   2. `gesetze-im-internet.de` fuer DE-Recht
   3. `datenschutzkonferenz-online.de` + `edpb.europa.eu` fuer Behoerden-Leitlinien
   4. `curia.europa.eu` + `rechtsprechung-im-internet.de` fuer Rechtsprechung
   5. Sekundaere (Schwenke, Haerting, e-recht24) nur zur Einordnung, nicht als Primaerquelle

3. **Diff-Report erstellen:**
   ```
   AENDERUNGEN <slug>.md (Stand: <alt> → <neu>):
   - <Norm>: <was sich geaendert hat> (<Tier-1-URL>)
   - Neues Urteil: <Gericht> <Az.> vom <Datum> (<Tier-1-URL>)
   - ...
   ```

4. **Edit-Anwendung** mit expliziter User-Bestaetigung (wenn CRIT-relevante Aenderung). Bei rein additiven Aenderungen (neue Urteile, neue Leitlinien) ohne Rueckfrage anwenden.

5. **YAML-Frontmatter aktualisieren:**
   ```yaml
   aktualisiert: <heute>
   verifiziert-am: <heute>
   quelle-primaer: <URL falls veraendert>
   ```

6. **Log-Eintrag** in `.claude/logs/kb-updates.log`:
   ```
   <ISO-Zeitstempel> update <slug>: <Aenderungen in Kurzform>
   ```

## Zitat-Verifikation

Alle in der geupdateten Datei zitierten Paragraphen / Aktenzeichen muessen vom `legal-researcher` (Pro-Mode: `legal-researcher-pro`) gegen eine Primaerquelle aufloesbar sein (HTTP 200 + Text-Match). Halluzinierte Zitate werden geloescht.

## Agent-Marker (Default-Modus vs. Pro-Mode)

| Default | Pro-Mode (kontextsparend) |
|---|---|
| `legal-researcher`  | `legal-researcher-pro`  |

Pro-Mode aktivieren: `python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" enable`. Bei sehr
grosser Platzhalter-Liste arbeite sie in mehreren Dispatches je Datei ab.
