---
description: Startet einen vollstaendigen Rechts-Audit auf einer Codebase (DE/EU-Scope). Erzeugt LegalAudit.md + clean/*.md im Zielprojekt.
argument-hint: <pfad> [--compare] [--pdf]
allowed-tools: shell.exec, file.read, search.grep, file.glob, file.write, file.edit, http.get, spawn_agent
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-audit.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-audit

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Fuehre einen strukturierten Rechts-Audit auf der unter `$ARGUMENTS` uebergebenen Codebase durch.

## Flags

### `/legal-audit <pfad>` (Standard)
Vollstaendiger Audit wie unten beschrieben.

### `/legal-audit <pfad> --compare`
Nach dem Audit: vergleicht mit dem vorherigen Audit desselben Projekts aus dem Schatten-Archiv (die Kopie des laufenden Audits wird uebersprungen). Liefert Diff-Report (neue/behobene/geaenderte Findings).
Implementierung:
```bash
python "${CODEX_PLUGIN_ROOT}/scripts/audit-compare.py" --auto <pfad> --exclude <archivordner>
```
`<archivordner>` ist die in diesem Lauf angelegte Schatten-Kopie (Ordnername `<projektname>-<JJJJMMTT-HHMMSS>` oder
Pfad, siehe Output-Verifikation). So bleibt sie auch dann aussen vor, wenn `LegalAudit.md` danach noch bearbeitet
wurde. Gibt es noch keine Kopie, lass `--exclude` weg.

### `/legal-audit <pfad> --pdf`
Nach dem Audit: generiert `anwalts-briefing.html` (+ PDF falls pandoc installiert) aus allen Output-Dateien fuer Anwalts-Uebergabe.
Implementierung:
```bash
python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pdf.py" <pfad>/docs/legal-audit
```

Beide Flags kombinierbar.

## Pro-Mode-Awareness (vor jedem Subagent-Dispatch beachten)

Wenn der SessionStart-Hook einen "PRO-MODE AKTIV"-Block eingespielt hat oder
`python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" status --json` `any_enabled: true` zeigt, dann
**ersetze beim Dispatch jeden Agent-Namen durch die `-pro`-Variante** (siehe
Marker-Liste am Ende dieser Datei). Ohne Pro-Mode gelten die Default-Namen.

## Pflichtablauf

1. **Validiere den Pfad.** Pruefe, dass `$ARGUMENTS` ein existierendes Verzeichnis ist. Wenn nicht, frage nach.

2. **Erstelle Output-Struktur** im Zielprojekt:
   ```
   <zielprojekt>/docs/legal-audit/
   ├── LegalAudit.md
   ├── SUMMARY.md
   ├── clean/
   └── evidence/
   ```

3. **Dispatch `legal-auditor`-Agent** (bei Pro-Mode siehe SessionStart-Reminder: `legal-auditor-pro`) mit der Codebase:
   - Der Agent scannt systematisch nach rechtlich relevanten Artefakten
   - Klassifiziert Findings nach Severity-Matrix (CRIT/HIGH/MED/LOW)
   - Nutzt Checklisten aus `knowledge/checklisten/audit-<codebase-typ>.md`

4. **Pro Finding dispatch `legal-text-writer`-Agent** (bei Pro-Mode: `legal-text-writer-pro`) zur Erstellung der Clean-Version unter `docs/legal-audit/clean/F-NNN-<slug>.md`.

5. **Zitat-Verifikation:** Jeder im Audit zitierte Paragraph / jedes Aktenzeichen muss der `legal-researcher`-Agent (Pro-Mode: `legal-researcher-pro`) gegen die Primaerquelle verifizieren (eur-lex / gesetze-im-internet / rechtsprechung-im-internet). Das Log landet in `.claude/logs/zitate-verifikation-<timestamp>.log`.

6. **SUMMARY.md erzeugen:** Management-Zusammenfassung mit Top-5-CRIT/HIGH, Gesamt-Severity-Count und empfohlenen Sofortmassnahmen.

7. **Disclaimer-Injection:** Jede Output-Datei wird vom `legal-text-writer` mit dem Disclaimer-Block aus `templates/disclaimer-block.md` eingeleitet. Der `PostToolUse`-Hook warnt bei fehlendem Disclaimer nur (nicht blockierend); pruefe vor dem Schreiben selbst.

## Codebase-Typ-Erkennung

Klassifiziere die Codebase anhand von Markern:
- `package.json` mit `react-native` oder `expo`, `pubspec.yaml`, `AndroidManifest.xml` oder `*.xcodeproj` → Mobile App → `checklisten/audit-mobile-app.md` (vor Next.js pruefen)
- `package.json` mit `next` → Next.js SaaS → `checklisten/audit-saas.md`
- `package.json` mit `astro` / `wordpress`-Marker / nur HTML → Landingpage → `checklisten/audit-landingpage.md`
- `*.workflow.json` / n8n-Export → `checklisten/audit-n8n.md`
- `package.json` mit `woocommerce` / `shopify` / Stripe + Checkout → E-Commerce → `checklisten/audit-ecommerce.md`
- vorwiegend `.md` + `content/` + Blog-Frontmatter → Content → `checklisten/audit-content-blog.md`
- `openapi.yaml`/`swagger.json` oder Express, Fastify, NestJS, FastAPI ohne Frontend → API/Backend → `checklisten/audit-api.md`

Wenn unklar: frage den User.

## Rechtsgebiete-Scope

DSGVO · BDSG · TDDDG · UWG · PAngV · BGB/AGB · DDG · DSA · DMA · AI Act · BFSG · UrhG · MarkenG · NIS2-BSIG · CRA · ProdHaftG · P2B-VO.

**Nicht im Scope:** Strafrecht, Arbeitsrecht, Steuerrecht (ausser HGB §§ 257 Retention), Gesellschaftsrecht, Rechtsordnungen ausserhalb DE/EU. Das Audit deklariert diese Bereiche explizit als **nicht geprueft**.

## Output-Verifikation

Am Ende muss jede Anforderung erfuellt sein:
- [ ] `docs/legal-audit/LegalAudit.md` mit Disclaimer + Finding-Tabelle existiert
- [ ] Pro Finding eine `clean/F-NNN-*.md`-Datei
- [ ] `SUMMARY.md` existiert
- [ ] Zitat-Verifikations-Log unter `.claude/logs/`
- [ ] Parallel-Kopie im Schatten-Archiv unter `<archiv>/<projektname>-<JJJJMMTT-HHMMSS>/`

Den Ordner `<archiv>` liefert:
```bash
python "${CODEX_PLUGIN_ROOT}/scripts/audit-compare.py" --print-archive-dir
```
Lege ihn an, falls er fehlt. `<projektname>` ist exakt der Ordnername des Zielprojekts; `--compare` findet
die Kopie nur unter diesem Namensschema. Kopiere den kompletten Ordner `docs/legal-audit/`, erst nachdem
alle Dateien fertig sind. Merke dir den angelegten Ordner: `--compare` uebergibt ihn als `--exclude <archivordner>`.

## Nach Abschluss

Gib dem User eine Zusammenfassung:
- Anzahl Findings pro Severity
- Top-3 CRIT/HIGH mit 1-Zeilen-Beschreibung
- Geschaetzter Korrekturaufwand
- Empfohlene naechste Schritte (insb. Anwalts-Pruefung fuer CRIT-Findings)

## Agent-Marker (Default-Modus vs. Pro-Mode)

| Default | Pro-Mode (kontextsparend) |
|---|---|
| `legal-auditor`     | `legal-auditor-pro`     |
| `legal-text-writer` | `legal-text-writer-pro` |
| `legal-researcher`  | `legal-researcher-pro`  |

Pro-Mode wird via `python "${CODEX_PLUGIN_ROOT}/scripts/legal-audit-pro-mode.py" enable` aktiviert und
ueberlebt Plugin-Updates (der Marker liegt im Benutzerordner, nicht im Plugin).
