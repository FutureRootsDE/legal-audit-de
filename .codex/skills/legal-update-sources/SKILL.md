---
name: legal-update-sources
description: Aktualisiert KB-Artikel gegen Primaerquellen. Nutze diese Skill wenn /legal-update aufgerufen wird ODER wenn die Verifikation eines im aktuellen Arbeitskontext verwendeten KB-Artikels aelter als 90 Tage ist (dann zuerst nur den User warnen und /legal-update empfehlen).
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/skills/legal-update-sources/SKILL.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# Knowledge-Base Aktualitaets-Workflow

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Haelt die Rechts-KB aktuell gegen Primaerquellen.

## Trigger

- Expliziter Aufruf: `/legal-update <slug>` oder `/legal-update --stale-only`
- Stale-Hinweis: wenn das `verifiziert-am:` einer verwendeten KB-Datei aelter als 90 Tage ist oder fehlt, warnt Claude den User mit dem tatsaechlichen Alter und empfiehlt `/legal-update <slug>`. Der Hook prueft das Alter nicht — lies es aus dem Frontmatter. Das Update selbst startet erst auf Wunsch des Users.

## Delegation

Die Recherche- und Verifikations-Arbeit uebernimmt der `legal-researcher`-Agent. Diese Skill ist der Orchestrator:

```
1. Ermittle Zieldatei(en) aus Argument oder --stale-only-Scan
2. Pro Datei: dispatch legal-researcher mit:
   - aktuelle YAML-Frontmatter-Felder
   - Aktueller Datei-Inhalt
   - Auftrag: "Pruefe gegen Primaerquelle, liefere Diff"
3. User-Review bei CRIT-relevanten Diffs
4. Edit anwenden, Frontmatter updaten (aktualisiert:, verifiziert-am:)
5. Log in .claude/logs/kb-updates.log
```

## Optionaler Vorab-Schritt: API-Sammelpruefung

`python "${CODEX_PLUGIN_ROOT}/scripts/verify-citations.py" [--only-pending]` fragt Bundesgerichts-Aktenzeichen der KB gegen die Rechtsinformations-API des Bundes ab (optional, Testphase, nur sieben Bundesgerichte, gecacht und gedrosselt). Treffer mit ECLI und Datum gelten als Primaerbeleg; NOT_IN_DATASET und NOT_COVERED sind kein Gegenbeweis und fuehren zurueck auf die Tier-1-Kaskade. Das Skript schreibt nie in die KB (ausser explizit mit `--write-ecli`) und entfernt keine Marker.

## Stale-Detection

Ein KB-Artikel gilt als "stale", wenn `verifiziert-am:` aelter als 90 Tage ist, fehlt oder ungueltig ist. `aktualisiert:` (letzte Bearbeitung) ersetzt die Verifikation nicht. `scripts/legal-status.py` weist 91 bis 179 Tage als "stale" und ab 180 Tagen als "sehr stale" aus.

`teilverifiziert-am:` aendert daran nichts: auch eine teilverifizierte Datei ist veraltet, wenn ihr `verifiziert-am:` es ist. Der Status-Report weist Teilverifikationen zusaetzlich aus; vervollstaendige sie einzeln per `/legal-update <slug>`.

Unabhaengig davon kann ein manueller Trigger (ein verlinktes Urteil oder Gesetz hat sich zwischenzeitlich geaendert) eine Pruefung anstossen; das aendert nicht die Stale-Definition.

## Zitat-Preservation

Beim Update:
- **Niemals** Primaer-Paragraphen-Zitate aendern, ohne Primaerquelle zu re-fetchen
- Sekundaer-Einordnungen (Dr. Schwenke etc.) duerfen aktualisiert werden
- Geloeschte Zitate werden ins Log geschrieben mit Grund

## Output

Dem User nach Abschluss:
- Anzahl geprueft / aktualisiert / unveraendert
- Liste CRIT-Aenderungen (z.B. neue Paragraphen, aufgehobene Urteile)
- Verweis auf Log-Datei

## Auto-Routing (Plattform-Fallback fuer Hookless-CLIs)

Diese Plattform (Codex/Copilot) hat keine SessionStart-/UserPromptSubmit-Hooks. Das Skill uebernimmt das KB-Routing daher selbst:

1. **Lies `knowledge/INDEX.md`** zu Beginn jeder Session, falls noch nicht geladen.
2. **Matche Task-Schlagwoerter** (cookie, drittland, ai-act, newsletter, barrierefreiheit, ...) gegen die KB-Kategorien aus dem INDEX.
3. **Lies bis zu 3 passende Chunks** via Read/view aus `knowledge/themen/`, `knowledge/urteile/`, `knowledge/gesetze/`, `knowledge/checklisten/`.
4. **Merke geladene Slugs**, um Doppel-Reads zu vermeiden.

Triggers: siehe `.claude/hooks/triggers.json` (gleiche Schlagwort-Map gilt fuer Codex/Copilot).

## Pro-Mode-Erkennung (Hookless-CLI-Fallback)

Da Codex und Copilot keinen SessionStart-Hook haben, der den Pro-Mode-Marker liest,
muss das Skill den Marker vor dem Dispatch eines `legal-*`-Subagents selbst pruefen:

1. **Pruefe** in dieser Reihenfolge auf `enabled: true`:
   - `~/.codex/legal-audit-de-pro-mode.json` (auf Codex)
   - `~/.copilot/legal-audit-de-pro-mode.json` (auf Copilot)
   - Fallback `~/.claude/legal-audit-de-pro-mode.json`
2. **Wenn aktiv,** dispatche die `-pro`-Variante:
   - `legal-auditor-pro`     statt `legal-auditor`
   - `legal-researcher-pro`  statt `legal-researcher`
   - `legal-text-writer-pro` statt `legal-text-writer`
3. **Sonst** dispatche die Default-Variante. Beide Varianten nutzen dasselbe Modell, `-pro` ergaenzt nur das Sparprotokoll.

Aktivieren via: `python scripts/legal-audit-pro-mode.py enable`.
