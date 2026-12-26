---
name: legal-audit-codebase
description: Fuehrt einen systematischen Rechts-Audit einer Codebase durch (DE/EU-Scope). Nutze diese Skill wenn /legal-audit aufgerufen wird ODER wenn der User eine Codebase auf DSGVO/UWG/AGB/DDG/AI-Act/BFSG/UrhG/NIS2-Probleme untersuchen lassen will.
---

# Legal Audit einer Codebase

> **Pfade:** `knowledge/`, `templates/` und `scripts/` liegen im Plugin-Ordner `${CLAUDE_PLUGIN_ROOT}`, nicht im Projekt des Users. Steht hier statt eines echten Pfads noch ein Platzhalter mit Dollarzeichen, ist das Repo selbst als Projekt geoeffnet: setze dann ueberall die Repo-Wurzel ein. Skriptaufrufe nutzen `python`; falls nicht vorhanden, `python3`.

Diese Skill orchestriert den vollstaendigen Audit-Workflow, wenn Claude mit einer fremden Codebase konfrontiert wird.

## Wann nutzen

- Expliziter Aufruf: `/legal-audit <pfad>`
- User fragt: "Pruefe diese Codebase rechtlich", "Ist meine App DSGVO-konform?", "Legal-Check fuer \<projekt\>"
- Proaktiv nach grossen Refactorings in Auth-/Tracking-/Consent-Code

## Ablauf

```
1. Codebase-Typ klassifizieren (package.json / Dateistruktur)
2. Passende Checkliste aus knowledge/checklisten/ laden
3. Dispatch legal-auditor-Agent — erstellt Finding-Liste
4. Pro Finding:
   a. Dispatch legal-text-writer-Agent → docs/legal-audit/clean/F-NNN-*.md
   b. Bei unklarer Rechtslage: Zwischenfrage an legal-researcher
5. Zitat-Verifikation via legal-researcher (Tier-1-Primaerquellen)
6. LegalAudit.md + SUMMARY.md zusammenstellen
7. Schatten-Kopie nach <archiv>/<projektname>-<JJJJMMTT-HHMMSS>/
   (<archiv> = Ausgabe von: python "${CLAUDE_PLUGIN_ROOT}/scripts/audit-compare.py" --print-archive-dir)
   Bei --compare danach: python "${CLAUDE_PLUGIN_ROOT}/scripts/audit-compare.py" --auto <pfad> --exclude <archivordner>
   (<archivordner> = die eben angelegte Schatten-Kopie)
8. Dem User: Top-3-CRIT/HIGH + Anwalts-/Tool-Empfehlung
```

## Checkliste-Auswahl

| Codebase-Typ | Checkliste |
|--------------|------------|
| Mobile App (`react-native`/`expo`, `pubspec.yaml`, `AndroidManifest.xml`, `*.xcodeproj`), vor Next.js pruefen | `checklisten/audit-mobile-app.md` |
| Next.js/React SaaS | `checklisten/audit-saas.md` |
| Marketing-Landingpage | `checklisten/audit-landingpage.md` |
| n8n-Workflows | `checklisten/audit-n8n.md` |
| E-Commerce | `checklisten/audit-ecommerce.md` |
| Content/Blog | `checklisten/audit-content-blog.md` |
| API/Backend ohne Frontend (`openapi.yaml`/`swagger.json`, Express, Fastify, NestJS, FastAPI) | `checklisten/audit-api.md` |
| Generisch/unklar | `checklisten/general-pre-launch.md` |

## Wichtige Regeln

- **Disclaimer-Pflicht:** Jede Output-Datei beginnt mit dem Block aus `templates/disclaimer-block.md`. Der `PostToolUse`-Hook prueft nur Dateien unter `docs/legal-audit/` (dazu `knowledge/`, `templates/` und `audits/` in legal-audit-de-Arbeitsumgebungen) und warnt dort bei fehlendem Disclaimer nur (nicht blockierend): pruefe vor dem Schreiben selbst, dass die Datei mit dem Disclaimer-Block beginnt.
- **Kein Halluzinieren:** Zitate, Aktenzeichen, Paragraphen werden vom `legal-researcher` verifiziert. Im Zweifel Zitat weglassen.
- **Scope-Grenze:** Strafrecht, Arbeitsrecht, Steuerrecht, nicht-EU-Jurisdiktionen werden im Audit-Report explizit als "nicht geprueft" ausgewiesen — nie implizit mit abfrtigen.
- **Severity im Zweifel nach oben:** Lieber CRIT als HIGH, der User kann runtergraden. Grund: Abmahnkosten sind asymmetrisch.
