---
description: Laedt gezielt einen Knowledge-Base-Chunk (Gesetz/Thema/Urteil/Checkliste/Behoerde/Anwalts-Empfehlung) in den aktuellen Kontext.
argument-hint: <thema-slug | gesetz-slug | urteil-slug>
allowed-tools: shell.exec, file.read, file.glob
---
<!--
  AUTO-GENERATED — DO NOT EDIT DIRECTLY.
  Source: .claude/commands/legal-kb.md
  Regenerate via: python scripts/sync-platforms.py --apply
-->
# /legal-kb

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CODEX_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Laedt explizit eine oder mehrere KB-Dateien zum Thema `$ARGUMENTS` und zeigt sie an.

## Ablauf

1. **Slug-Normalisierung:** `$ARGUMENTS` → lowercase, Bindestriche statt Spaces.

2. **Suche in dieser Prioritaet:**
   1. `${CODEX_PLUGIN_ROOT}/knowledge/themen/<slug>.md`
   2. `${CODEX_PLUGIN_ROOT}/knowledge/gesetze/<slug>.md`
   3. `${CODEX_PLUGIN_ROOT}/knowledge/urteile/<slug>.md`
   4. `${CODEX_PLUGIN_ROOT}/knowledge/checklisten/<slug>.md`
   5. `${CODEX_PLUGIN_ROOT}/knowledge/behoerden/<slug>.md`
   6. `${CODEX_PLUGIN_ROOT}/knowledge/anwaelte-tools/<slug>.md`

3. **Fuzzy-Match** (wenn exakter Treffer fehlt): `Glob("${CODEX_PLUGIN_ROOT}/knowledge/**/*<slug>*.md")`, zeige Treffer + bitte User um Auswahl.

4. **Ausgabe:**
   - Dateipfad
   - YAML-Frontmatter (aktualisiert-Datum, Quellen)
   - Vollstaendiger Inhalt
   - Cross-Refs (Siehe-auch-Links) als anklickbare Liste

5. **Wenn kein Treffer:** Schlage vor:
   - Aehnliche verfuegbare Slugs (aus `${CODEX_PLUGIN_ROOT}/knowledge/INDEX.md`)
   - `/legal-update <slug>` zur Erstellung des fehlenden Artikels

## Output-Limit

Ein `/legal-kb`-Call laedt max. 3 Dateien in den Kontext, um das Kontextfenster zu schonen. Bei mehr Treffern: Liste anzeigen und User nach gezielter Wahl fragen.
