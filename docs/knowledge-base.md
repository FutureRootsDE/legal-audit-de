---
title: Knowledge Base
layout: default
nav_order: 4
description: "Aufbau der Knowledge Base, abgedeckte Gesetze, Urteile, Themen und Checklisten"
---

# Knowledge Base
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

{: .warning }
> **Disclaimer.** Saemtliche KB-Inhalte sind technische Vorarbeit fuer eine anwaltliche Pruefung. Keine Rechtsberatung im Sinne des Paragraph 2 RDG. Stand und Verifikationsdatum stehen im YAML-Frontmatter jeder Datei.

## Warum eine KB statt blossem LLM-Wissen

Sprachmodelle haben einen Trainings-Cutoff. Rechtsvorschriften aendern sich danach, und Trainingsdaten enthalten Fach-Einordnungen, die oft mit Primaerquellen kollidieren. Beispiel aus der eigenen Geschichte: die initiale KB des Plugins hatte sechs schwere Aktenzeichen-Fehler ("Inbox-Werbung II = I ZR 186/17" war falsch, korrekt ist I ZR 25/19) und einen erfundenen Paragraph 7 Absatz 4 UWG. Lehre: jede KI-generierte Rechts-KB muss gegen Tier-1-Primaerquellen re-verifiziert werden, bevor sie produktiv eingesetzt wird.

Die KB liegt deshalb als Markdown-Vault im Repo. Jede Datei hat YAML-Frontmatter mit Quelle, Aktualisierungsdatum und Verifikationsdatum. Der `legal-researcher`-Agent re-verifiziert auf Anforderung gegen Primaerquellen.

## Quellen-Hierarchie

Verbindlich fuer jede Zitat-Verifikation.

### Tier 1 — Primaerquellen

| Domain | Zustaendig fuer |
|--------|-----------------|
| `eur-lex.europa.eu` | EU-Primaerrecht, CELEX, konsolidierte Fassungen |
| `gesetze-im-internet.de` | DE-Gesetze, BMJ-offiziell |
| `rechtsprechung-im-internet.de` | DE-Rechtsprechung |
| `curia.europa.eu` | EuGH |
| `bundesanzeiger.de` | Verordnungen |

### Tier 2 — Amtliche Sekundaerquellen

`bfdi.bund.de`, `datenschutzkonferenz-online.de`, `edpb.europa.eu`, Landesdatenschutz-Behoerden, `bsi.bund.de`.

### Tier 3 — Fach-Einordnungen (nie als Zitat-Grundlage)

`dr-schwenke.de`, `haerting.de`, `datenschutz-notizen.de`, `e-recht24.de`, `it-recht-kanzlei.de`. Diese Quellen liefern Kontext und Diskussion, aber jede Aussage muss ueber Tier 1 belegbar sein, bevor sie in einen Audit-Output uebernommen wird.

## Aufbau

```text
knowledge/
├── INDEX.md                # einzige immer-geladene Datei
├── gesetze/                # 17 Dateien, Vollabdeckung des Scope
├── themen/                 # 28 Dateien, quer-laufende Compliance-Themen
├── urteile/                # 9 Dateien, Schluessel-Rechtsprechung
├── behoerden/              # 4 Dateien, Aufsichts-Leitlinien
├── checklisten/            # 8 Dateien, Audit-Checklisten pro Codebase-Typ
├── anwaelte-tools/         # 7 Dateien, Verifikations-Empfehlungen
└── en/                     # 1 Datei, englische Kurzuebersicht
```

Zusammen 74 Dateien plus `INDEX.md` (75 Dateien insgesamt).

## Abgedeckte Gesetze

| Gesetz | Slug | Geltungsbereich |
|--------|------|-----------------|
| DSGVO | `gesetze/dsgvo` | EU |
| BDSG | `gesetze/bdsg` | DE |
| TDDDG | `gesetze/tdddg` | DE |
| UWG | `gesetze/uwg` | DE |
| PAngV | `gesetze/pangv` | DE |
| BGB/AGB | `gesetze/bgb-agb` | DE |
| DDG | `gesetze/ddg` | DE |
| DSA | `gesetze/dsa` | EU |
| DMA | `gesetze/dma` | EU |
| AI Act | `gesetze/ai-act` | EU |
| BFSG | `gesetze/bfsg` | DE |
| UrhG | `gesetze/urhg` | DE |
| MarkenG | `gesetze/markeng` | DE |
| NIS2-BSIG | `gesetze/nis2-bsig` | DE/EU |
| CRA (Cyber Resilience Act) | `gesetze/cra` | DE/EU |
| Produkthaftung (ProdHaftG) | `gesetze/produkthaftung` | DE/EU |
| P2B-VO | `gesetze/p2b-vo` | EU |

## Themen-Cluster

Quer-laufende Compliance-Themen, die mehrere Gesetze beruehren:

- Cookie-Consent und Tracking (`tracking-analytics`)
- Datenschutzerklaerung, Impressum, AGB-Muster
- Widerrufsbelehrung, Button-Loesung
- E-Mail-Marketing (Newsletter, Inbox-Werbung)
- Drittland-Transfer, AVV-Muster, Verarbeitungsverzeichnis, TOM
- DSFA, KI-Transparenz, KI-Content-Kennzeichnung
- Barrierefreiheit (BFSG), Werbekennzeichnung, Preisangaben
- Urheberrecht und Stockfotos, Fotos Dritter (KUG)
- Meldepflicht bei Datenpannen, Social-Media-Datenschutz
- Auskunftsanspruch (Artikel 15 DSGVO), automatisierte Entscheidung und Scoring, Beschaeftigtendatenschutz
- Siegel-Werbung, Zitatrecht, Tool-Katalog (80+ Tools)

## Schluessel-Urteile

Neun Dateien unter `knowledge/urteile/`:

EuGH:

- **Schrems II** (C-311/18) — Drittland-Transfer ohne Angemessenheits-Beschluss
- **Planet49** (C-673/17) — wirksame Cookie-Einwilligung
- **Meta gegen Bundeskartellamt** (C-252/21) — kartellrechtliche Datenschutz-Pruefung
- **C-654/25** (anhaengig): Vorlage des BGH (VI ZR 258/24) zu Google Fonts

EuG:

- **Latombe** (T-553/23): Angemessenheitsbeschluss zum Datenschutzrahmen EU-USA (Rechtsmittel C-703/25 P anhaengig)

BGH:

- **Cookie-Einwilligung II** (I ZR 7/16, Folgeurteil zu Planet49)
- **Inbox-Werbung II** (I ZR 25/19)
- **Kontrollverlust** (VI ZR 10/24): immaterieller Schaden nach Artikel 82 DSGVO

LG Muenchen I:

- **Google Fonts** (3 O 17493/20)

Fashion ID (C-40/17) und IAB Europe (C-604/22) werden in Themen- und Checklisten-Dateien behandelt, haben aber keine eigene Urteilsdatei.

## Behoerden-Material

- **DSK** (Datenschutzkonferenz) — Beschluesse und Kurzpapiere
- **EDSA** (European Data Protection Board) — Guidelines, Recommendations
- **BfDI** — Bundes-Aufsicht
- Landes-Datenschutzbeauftragte (Bayern, NRW, Berlin u. a.)

Vier Dateien unter `knowledge/behoerden/`.

## Anwalts- und Tool-Empfehlungen

Sieben Dateien unter `knowledge/anwaelte-tools/`: Fachanwaelte IT-Recht, Datenschutzbeauftragte, spezialisierte Kanzleien, Generatoren, Consent-Management, Scanner und Aufsichtsbehoerden.

## Checklisten pro Codebase-Typ

| Marker im Projekt | Checkliste |
|-------------------|------------|
| `react-native`/`expo`, `pubspec.yaml`, `AndroidManifest.xml`, `*.xcodeproj` (vor Next.js pruefen) | `checklisten/audit-mobile-app` |
| `package.json` mit `next` | `checklisten/audit-saas` |
| `package.json` mit `astro`, reines HTML | `checklisten/audit-landingpage` |
| `*.workflow.json`, n8n-Export | `checklisten/audit-n8n` |
| `woocommerce`, `shopify`, Stripe-Checkout | `checklisten/audit-ecommerce` |
| ueberwiegend `.md` mit `content/` | `checklisten/audit-content-blog` |
| `openapi.yaml`/`swagger.json`, Express/Fastify/NestJS/FastAPI ohne Frontend | `checklisten/audit-api` |
| unklar | `checklisten/general-pre-launch` |

Der `legal-auditor`-Agent erkennt den Codebase-Typ ueber die Marker und laedt die passende Checkliste.

## Frontmatter-Konvention

Jede KB-Datei beginnt mit YAML-Frontmatter:

```yaml
---
aktualisiert: 2026-05-08
quelle-primaer: https://eur-lex.europa.eu/eli/reg/2016/679/oj
quellen-sekundaer:
  - https://www.edpb.europa.eu/...
verifiziert-am: 2026-05-08
geltungsbereich: [DE, EU]
# Optional, bevorzugt wenn verfuegbar — stabile Identifier nach
# ELI (European Legislation Identifier) und ECLI (European Case Law Identifier):
eli: http://data.europa.eu/eli/reg/2016/679/oj
ecli: ECLI:EU:C:2020:559
---
```

Die optionalen `eli`- und `ecli`-Felder ueberleben URL-Reshuffles der Portale und sind die bevorzugte Referenz, wenn der [MCP-Server](mcp-integration) `rechtsinformationen` aktiv ist.

## Kontext-Management

Die 74 KB-Dateien (plus `INDEX.md`) werden **nicht** in jede Claude-Session geladen. Stattdessen:

- `SessionStart`-Hook laedt nur `knowledge/INDEX.md` (hoechstens 9.500 Zeichen, sonst kontrolliert gekuerzt)
- `UserPromptSubmit`-Hook matcht den User-Prompt gegen Regex-Trigger in `.claude/hooks/triggers.json` (65 Muster) und gibt als `additionalContext` hoechstens 9.000 Zeichen aus: zu bis zu 4 Dateien Pfad, Pruefstand und Auszug aus dem Kurz-Ueberblick, weitere Treffer als Pfadliste. Den Volltext laedt Claude per Read oder `/legal-kb`
- Knowledge Base und Trigger kommen immer aus dem Plugin-Ordner, nie aus dem Nutzerprojekt
- Codex und Copilot haben keine Hooks, dort uebernehmen die Skills das Routing per Auto-Routing-Block

Trigger-Beispiele:

| Schlagwort | genannte Dateien |
|------------|-----------------|
| `cookie`, `consent` | `themen/cookie-consent`, `urteile/bgh-cookie-einwilligung` |
| `drittland`, `schrems` | `themen/drittland-transfer`, `urteile/eugh-schrems-ii` |
| `ai act`, `ki-vo` | `themen/ki-transparenz`, `gesetze/ai-act` |
| `impressum`, `§ 5 DDG` | `themen/impressum`, `gesetze/ddg` |

Vollstaendiger Trigger-Katalog: `.claude/hooks/triggers.json`.

## KB-Wartung

Alle 90 Tage `/legal-update --stale-only` in einem Klon des Repos ausfuehren (im installierten Plugin landen Aenderungen im Plugin-Cache und gehen beim Update verloren). Der Workflow `kb-freshness.yml` meldet faellige Dateien woechentlich als Issue. Halbjaehrlich `/legal-update anwaelte-tools`, weil sich Fachanwalts-Profile und Tool-Landschaft langsamer aendern.

`/legal-status` beurteilt die Aktualitaet allein nach `verifiziert-am`: aelter als 90 Tage gilt als stale, ab 180 Tagen als "sehr stale"; ein fehlendes, ungueltiges oder in der Zukunft liegendes Datum macht die Datei ebenfalls veraltet. `aktualisiert` (letzte Bearbeitung) und `teilverifiziert-am` (Teilpruefung) ersetzen die Verifikation nicht; Teilverifikationen weist der Report zusaetzlich aus. `INDEX.md` und `en/SUMMARY.md` sind Navigation ohne eigene Rechtsaussagen und gelten nie als veraltet. Anfuehrungszeichen um das Datum werden toleriert.

### Verifikationsstand (Stand 2026-12-26)

Laut `python scripts/legal-status.py --json`: 75 Dateien (74 plus `INDEX.md`), davon 70 aktuell (Verifikation hoechstens 90 Tage alt), 1 sehr stale (`themen/tool-katalog.md`), 3 ohne `verifiziert-am` (`themen/beschaeftigtendatenschutz.md`, `checklisten/audit-mobile-app.md`, `en/SUMMARY.md`) und 1 ohne Frontmatter (`INDEX.md`); veraltet insgesamt 3 (Navigationsdateien zaehlen nicht mit). 48 Dateien sind zusaetzlich teilverifiziert. `python scripts/find-placeholders.py` meldet 55 offene Marker `<<VERIFIKATION AUSSTEHEND>>` in 38 Dateien und keinen Marker `<<UNVERIFIZIERT>>`; abweichende oder defekte Marker gibt es derzeit nicht.
