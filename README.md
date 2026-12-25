# legal-audit-de

> Multi-Platform-Toolkit für **deutsche und EU-Rechts-Audits** von Codebases, Live-URLs und Rechtsdokumenten — verfügbar für **Claude Code**, **OpenAI Codex CLI** und **GitHub Copilot CLI**.
>
> **⚠️ This is NOT legal advice.** See [Disclaimer](#disclaimer) below.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Language](https://img.shields.io/badge/language-German-informational)](#sprache)
[![Scope](https://img.shields.io/badge/scope-DE%20%2F%20EU-blue)](#rechtsgebiete-scope)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Plugin-orange)](#installation)
[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-supported-black)](#codex-cli)
[![Copilot CLI](https://img.shields.io/badge/GitHub%20Copilot%20CLI-supported-181717)](#github-copilot-cli)

🇬🇧 [English README](README.en.md) · 📖 [Doku-Site](https://futurerootsde.github.io/legal-audit-de/)

---

## Was ist `legal-audit-de`?

Ein Claude-Code-Plugin, das wie ein IT-/Datenschutz-Fachaudit agiert. Es analysiert Codebases, Live-Websites und einzelne Rechtsdokumente auf Verstöße gegen deutsches und EU-Recht und liefert:

- **`LegalAudit.md`** mit Findings klassifiziert nach Severity (CRIT / HIGH / MED / LOW)
- **Clean-Versionen** der beanstandeten Stellen — 1:1 übernehmbar in das Zielprojekt
- **Live-Browser-Checks** via `chrome-devtools-mcp` (Cookie-Banner-Blocking, Google-Fonts-Leaks, Pre-/Post-Consent-Verhalten)
- **Einzel-Dokument-Prüfungen** (AGB, DSE, Impressum, Widerrufsbelehrung, Cookie-Richtlinie)

## Features

### 🔎 Commands

| Command | Zweck |
|---------|-------|
| `/legal-audit <pfad>` | Vollständiger Rechts-Audit einer Codebase |
| `/legal-audit-live <url>` | Live-Browser-Check einer öffentlichen URL |
| `/legal-client-test <url>` | Website-CheckUp für Agenturen: Report als HTML und PDF mit eigenem Briefkopf |
| `/legal-doc-check <datei>` | Einzel-Dokument-Prüfung (AGB/DSE/Impressum/Widerruf/Cookie) |
| `/legal-kb <slug>` | KB-Artikel gezielt in den Kontext laden |
| `/legal-verify <thema>` | Fachanwalts- und Tool-Empfehlungen |
| `/legal-update [--stale-only]` | KB gegen Primärquellen aktualisieren |
| `/legal-audit-de-update` | Plugin + KB gemeinsam aktualisieren (Marketplace-Refresh + Primärquellen-Verifikation) |
| `/legal-status` | Plugin-Gesundheit (KB-Alter, Platzhalter, Hook-Status, Pro-Mode-Status) |
| `/legal-pro-mode enable\|disable\|status` | Pro-Mode-Toggle (kontextsparende Agent-Varianten, gleiches Modell) |

### 🤖 Agenten

Drei Custom-Agents, alle mit dem Modell-Alias `opus` (Claude Code löst ihn auf das aktuelle Opus-Modell auf):

- `legal-auditor` — scannt Codebase, klassifiziert Findings
- `legal-researcher` — verifiziert jedes Zitat gegen Primärquellen (Tier-1-Kaskade)
- `legal-text-writer` — erstellt Clean-Versionen inkl. Disclaimer-Injection

**Pro-Mode** für kleine Kontextfenster oder knappes Nutzungskontingent: drei `-pro`-Varianten der
Agents mit demselben Modell und demselben Prompt, ergänzt um ein Sparprotokoll (nur passende
KB-Chunks, kurze Zitate, Teilläufe bei großen Codebases). Aktivieren via `/legal-pro-mode enable`
oder `python scripts/legal-audit-pro-mode.py enable`. Der Marker liegt unter
`~/.claude/legal-audit-de-pro-mode.json` und überlebt Plugin-Updates. Das Kontextfenster des
Modells ändert der Pro-Mode nicht.

### 📚 Knowledge Base

74 kuratierte KB-Dateien mit Primärquellen-Links (plus `knowledge/INDEX.md`, insgesamt 75 Dateien):

- **Gesetze (17)**: DSGVO, BDSG, TDDDG, UWG, PAngV, BGB/AGB, DDG, DSA, DMA, AI Act, BFSG, UrhG, MarkenG, NIS2-BSIG, CRA (VO (EU) 2024/2847), ProdHaftG, P2B-VO (VO (EU) 2019/1150)
- **Themen (28)**: AGB-Muster, Auskunftsanspruch, automatisierte Entscheidung und Scoring, AVV-Muster, Barrierefreiheit, Beschäftigtendatenschutz, Button-Lösung, Cookie-Consent, Datenschutzerklärung, Drittland-Transfer, DSFA, E-Mail-Marketing, Fotos Dritter (KUG), Impressum, KI-Content, KI-Transparenz, Meldepflicht bei Datenpannen, Preisangaben, Siegel-Werbung, Social-Media-Datenschutz, TOM, Tool-Katalog (80+ Tools), Tracking und Analytics, Urheberrecht und Stockfotos, Verarbeitungsverzeichnis, Werbekennzeichnung, Widerrufsbelehrung, Zitatrecht
- **Urteile (9)**: EuGH Schrems II, Planet49, Meta/Bundeskartellamt, C-654/25 (Google Fonts, Vorlage des BGH); EuG T-553/23 (Latombe, Datenschutzrahmen EU-USA); BGH Cookie-Einwilligung, Inbox-Werbung, VI ZR 10/24 (Kontrollverlust); LG München I „Google Fonts"
- **Behörden (4)**: DSK, EDSA, BfDI, Landesbeauftragte
- **Checklisten (8)** für SaaS, Landingpage, E-Commerce, n8n, Content/Blog, Mobile App, API/Backend, Pre-Launch
- **Anwalts- und Tool-Empfehlungen (7)**: Fachanwälte IT-Recht, Datenschutzbeauftragte, spezialisierte Kanzleien, Generatoren, Consent-Management, Scanner, Aufsichtsbehörden
- **Englische Kurzübersicht (1)**: [`knowledge/en/SUMMARY.md`](knowledge/en/SUMMARY.md)

**Verifikationsstand (Stand 2026-12-26):** Im Frontmatter jeder KB-Datei hält `verifiziert-am` das Datum der letzten vollständigen Verifikation gegen Primärquellen fest. Veraltet ist eine Datei, wenn dieses Datum älter als 90 Tage ist, fehlt oder unbrauchbar ist; `aktualisiert` (letzte Bearbeitung) und `teilverifiziert-am` (Teilprüfung) ersetzen es nicht. `python scripts/legal-status.py` meldet aktuell 75 Dateien: 70 aktuell (Verifikation höchstens 90 Tage alt), 3 veraltet (`themen/tool-katalog.md` über 180 Tage, `themen/beschaeftigtendatenschutz.md` und `checklisten/audit-mobile-app.md` ohne `verifiziert-am`), dazu die Navigationsdateien `INDEX.md` und `en/SUMMARY.md`. 48 Dateien tragen zusätzlich `teilverifiziert-am`. `python scripts/find-placeholders.py` meldet 57 offene Marker `<<VERIFIKATION AUSSTEHEND>>` in 38 Dateien und keinen Marker `<<UNVERIFIZIERT>>`.

### 🔌 Optionale MCP-Beschleunigung

Wer den MCP-Server [`rechtsinformationen-bund-de-mcp`](https://github.com/wolfgangihloff/rechtsinformationen-bund-de-mcp) lokal registriert, bekommt strukturierten Zugriff auf das offizielle Bundesportal `rechtsinformationen.bund.de` mit ELI- und ECLI-Identifiern. Der `legal-researcher` erkennt den Server automatisch und nutzt ihn statt HTML-Scraping; ohne den Server läuft das Plugin unverändert weiter. Setup: [`templates/mcp/README.md`](templates/mcp/README.md).

### ⚡ Hook-basiertes Context-Management

Der Clou: die 74 KB-Dateien werden **nicht** komplett in jede Session geladen. Stattdessen:

- **SessionStart-Hook** lädt nur `knowledge/INDEX.md` (höchstens 9.500 Zeichen; ist die Datei länger, entfallen zuerst Historie und Bearbeitungshinweise)
- **UserPromptSubmit-Hook** matcht den Prompt gegen Regex-Patterns in `.claude/hooks/triggers.json` und nennt zu bis zu 4 passenden KB-Dateien Pfad, Prüfstand und einen Auszug aus dem Kurz-Überblick (zusammen höchstens 9.000 Zeichen); weitere Treffer stehen als Pfadliste. Den Volltext lädt Claude per Read oder `/legal-kb`
- **PostToolUse-Hook** prüft nach dem Schreiben `.md`-Dateien unter `docs/legal-audit/` (in legal-audit-de-Arbeitsumgebungen auch `knowledge/`, `templates/` und `audits/`): fehlender Disclaimer ergibt eine Warnung, doppelte Finding-IDs blockieren

Knowledge Base und Trigger kommen immer aus dem Plugin-Ordner, nie aus deinem Projekt. Damit bleibt dein Kontext schlank und aktuelles Rechtswissen trotzdem parat.

## Installation

### Voraussetzungen

- Python ≥ 3.10 (für Hook-Skripte und Sync-Tool)
- Eine der folgenden CLIs:
  - [Claude Code](https://claude.com/claude-code) ≥ 2.0 (vollständige Feature-Unterstützung)
  - [OpenAI Codex CLI](https://github.com/openai/codex) (eingeschränkt — siehe Limitationen)
  - [GitHub Copilot CLI](https://docs.github.com/en/copilot/github-copilot-in-the-cli) (eingeschränkt — siehe Limitationen)
- Optional: [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) für `/legal-audit-live` und `/legal-client-test`
- Optional: [Obsidian](https://obsidian.md/) für visuelle KB-Navigation (Graph-View, Backlinks)

### Claude Code (empfohlen — vollständige Hook-Architektur)

#### Marketplace

```bash
# In Claude Code — Marketplace hinzufügen, dann Plugin installieren
/plugin marketplace add FutureRootsDE/legal-audit-de
/plugin install legal-audit-de@futureroots-legal
```

Updates später via:
```bash
/plugin marketplace update futureroots-legal
/legal-audit-de-update
```

#### Workspace-Clone

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
claude
```

Im Clone registriert `.claude/settings.json` dieselben Hooks wie das installierte Plugin (Claude Code fragt beim ersten Öffnen, ob du dem Ordner vertraust). Beim Start lädt der SessionStart-Hook automatisch `knowledge/INDEX.md`. Danach kannst du sofort loslegen:

```
/legal-audit /pfad/zu/deinem/projekt
```

### Codex CLI

Voraussetzung: [OpenAI Codex CLI](https://github.com/openai/codex) installiert.

#### Als Codex-Plugin / Marketplace

```bash
codex plugin marketplace add FutureRootsDE/legal-audit-de
```

Das Repo enthält dafür:

- `.codex-plugin/plugin.json` als natives Codex-Plugin-Manifest
- `.agents/plugins/marketplace.json` als Codex-Marketplace-Definition
- `.codex/skills/` mit den für Codex portierten Skills

#### Als Workspace-Clone

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
codex
```

Codex lädt im Workspace `AGENTS.md`. Die Codex-Adapter liegen unter `.codex/`; native Plugin-Metadaten liegen unter `.codex-plugin/`. Slash-Prompts liegen unter `.codex/prompts/`. Aufruf:

```
/legal-audit ./mein-projekt
```

**Wichtige Unterschiede zu Claude Code:**
- Keine SessionStart-/UserPromptSubmit-Hooks → die Skills laden `knowledge/INDEX.md` selbst und ziehen passende KB-Chunks bei Bedarf (Auto-Routing).
- Kein `WebSearch`-Tool → Tier-1-Verifikation nutzt nur `http.get` auf der Whitelist-Domain-Liste in `.codex/config.toml`.
- Modell-Auswahl: die Agents nennen den Claude-Alias `opus` (mit `model_note`); Codex-User wählen ein äquivalentes Modell mit großem Kontext (z.B. `gpt-5`).

### GitHub Copilot CLI

Voraussetzung: `gh` CLI mit Copilot-Subscription, oder GitHub Copilot CLI Standalone installiert.

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
gh copilot suggest "Führe legal-audit auf das aktuelle Verzeichnis aus"
```

Copilot lädt automatisch `.github/copilot-instructions.md`. Slash-Prompts liegen unter `.github/prompts/<name>/PROMPT.md`.

**Wichtige Unterschiede zu Claude Code:**
- Keine Hook-API → analoges Auto-Routing wie bei Codex.
- Permissions werden über GitHub-App-Scopes gesteuert, nicht über Plugin-Config. Die Whitelist in `.github/copilot-instructions.md` ist eine Konvention, kein Enforcement.
- `model:`-Felder in Agents werden ignoriert; Copilot nutzt seinen eigenen Default.

### Maintainer-Workflow (Cross-Platform-Sync)

Wer in `.claude/` arbeitet (Source of Truth), muss vor jedem Commit den Sync laufen lassen:

```bash
python scripts/sync-platforms.py --apply  # generiert .codex/, .codex-plugin/ und .github/prompts/
python scripts/sync-platforms.py --check  # CI-Modus: exit 1 bei Drift
```

Die GitHub-Action `validate.yml` blockiert PRs, wenn der Sync nicht durchgeführt wurde. Ihre Jobs: Platform-Adapter Sync-Check, Zitatprüfung Unit-Tests (ohne Netzwerk, Aufruf `python -m unittest discover -s tests`), Pro-Mode Agent-Variant Drift-Check, Pro-Mode Toggle Smoke-Test und Plugin im Fremdprojekt (Hooks), jeweils auf Ubuntu und Windows, dazu Disclaimer-Validation, Platzhalter-Scan (offene Marker sind informativ, eine unlesbare oder fehlende KB lässt den Job scheitern) und Markdown-Lint (relaxed). Umfang der Testsuite: 987 Tests. Actions sind per Commit-SHA gepinnt. `kb-freshness.yml` meldet wöchentlich fällige KB-Dateien in einem Issue; `release.yml` veröffentlicht erst, wenn Tests, Sync-Checks und der Abgleich von Tag und Version grün sind. Zusätzlich prüft `python scripts/sync-pro-variants.py --check` die `-pro`-Agentenvarianten auf Drift.

## Quick Start

### 1. Codebase-Audit

```
/legal-audit /path/to/your/nextjs-saas
```

Claude erkennt den Projekt-Typ (Mobile App / SaaS / Landingpage / E-Commerce / n8n / Content / API), wählt die passende Checkliste und dispatcht die drei Agenten für vollständige Analyse + Clean-Versionen + Zitat-Verifikation. Ergebnis landet unter `docs/legal-audit/` im Zielprojekt.

### 2. Live-Website-Check

```
/legal-audit-live https://your-website.com
```

Prüft per Browser-Automation, welche Drittanbieter-Requests VOR und NACH Cookie-Consent feuern. Deckt klassische Abmahngründe auf: Google Fonts Laufzeit-Leaks, Tracker vor Consent, Pixel ohne Einwilligung.

### 3. Dokument-Review

```
/legal-doc-check /path/to/your/agb.md
```

Einzelne Rechtstexte (AGB, DSE, Impressum, Widerrufsbelehrung, Cookie-Policy) werden gegen aktuelle Rechtslage geprüft. Liefert Finding-Tabelle + vollständige korrigierte Fassung.

### 4. Hilfsskripte (optional)

Falls `python` nicht vorhanden ist, `python3` verwenden.

```bash
python scripts/legal-status.py [--verbose] [--json]   # KB-Alter, Platzhalter, Hooks, Pro-Mode
python scripts/find-placeholders.py [--json] [--group-by-file]
python scripts/kb-freshness.py [--format markdown|json] [--max-age-days N] [--fail-on-stale]
python scripts/verify-citations.py [Optionen]         # Zitatprüfung, nur Standardbibliothek
```

`verify-citations.py` prüft Bundesgerichts-Aktenzeichen gegen die Rechtsinformations-API des Bundes und EuGH/EuG-Aktenzeichen gegen den Cellar des Amts für Veröffentlichungen der EU (Status `PENDING` für anhängige Verfahren; `--no-eu` schaltet die EU-Prüfung ab). Mit `--check-norms` (eigener Modus) werden Normzitate gegen gesetze-im-internet.de und BGBl.-Fundstellen gegen recht.bund.de geprüft (`--max-bgbl N`, Standard 0); mehrdeutige Zahlen in `§§`-Listen meldet das Skript als `NORM_AMBIGUOUS`, ohne sie nachzuschlagen (Hinweis, kein Fehler). Weitere Optionen: `--path`, `--json`, `--offline`, `--only-pending`, `--today YYYY-MM-DD`, `--strict` (Exit 1 bei `DATE_MISMATCH`, mit `--check-norms` bei `NORM_MISSING`, `ABSATZ_MISSING` oder `BGBL_MISSING`; Exit 4, wenn sonst kein Fehler vorliegt, aber Zitate nicht prüfbar waren), `--timeout`, `--rate`, `--eu-rate`, `--norm-rate`, `--no-cache`, `--cache-dir`, `--cache-ttl-days` und `--write-ecli` (mit `--dry-run` nur Vorschau). Treffer sind Primärbelege, ein fehlender Treffer ist nie ein Gegenbeweis.

`find-placeholders.py` endet mit Exit 1, wenn eine KB-Datei nicht lesbar ist, und mit Exit 2, wenn die KB fehlt oder leer ist; gefundene Marker allein ergeben Exit 0.

## Rechtsgebiete (Scope)

**Aktiviert:** DSGVO · BDSG · TDDDG · UWG · PAngV · BGB/AGB · DDG · DSA · DMA · AI Act · BFSG · UrhG · KUG · MarkenG · NIS2-BSIG · CRA · ProdHaftG · P2B-VO

**Nicht im Scope:** Strafrecht · Arbeitsrecht · Steuerrecht (außer HGB § 257 Retention) · Gesellschaftsrecht · Rechtsordnungen außerhalb DE/EU

## Sprache

Alle Outputs, Findings und KB-Artikel sind auf **Deutsch**. Code-Kommentare und Metadaten nutzen Englisch.

Wenn du Claude in Englisch bevorzugst, funktioniert das Plugin weiterhin — die juristischen Inhalte bleiben aber deutschsprachig, weil die Gesetzes-Zitate und Paragraphen-Formulierungen in der Originalsprache bindend sind.

Für englischsprachige Nutzer (die in Deutschland arbeiten oder DE/EU-Recht verstehen müssen): siehe [README.en.md](README.en.md) und das [englische Wiki](https://github.com/FutureRootsDE/legal-audit-de/wiki/Home-English).

## Quellen-Hierarchie

Der `legal-researcher`-Agent verifiziert jedes Zitat gegen:

**Tier 1** (verbindlich): `eur-lex.europa.eu`, `gesetze-im-internet.de`, `rechtsprechung-im-internet.de`, `curia.europa.eu`, `bundesanzeiger.de`

**Tier 2** (amtliche Sekundärquellen): `bfdi.bund.de`, `datenschutzkonferenz-online.de`, `edpb.europa.eu`, Landesbeauftragte, `bsi.bund.de`

**Tier 3** (nur zur Einordnung, nie als Zitatbeleg): Kanzlei-Blogs

Jede Zitat-Verifikation wird unter `.claude/logs/zitate-verifikation-<datum>.log` protokolliert.

## Architektur

Details in [CLAUDE.md](CLAUDE.md) (Claude-spezifisch) und [AGENTS.md](AGENTS.md) (plattform-übergreifend). Kurzfassung:

```
legal-audit-de/
├── AGENTS.md                       # Top-Level für Codex / generische Agent-CLIs
├── CLAUDE.md                       # Claude-Code-spezifische Anleitung
├── README.md / README.en.md        # User-Doku (DE / EN)
│
├── .claude-plugin/
│   ├── plugin.json                 # Claude-Code-Plugin-Manifest
│   └── marketplace.json            # Marketplace-Metadaten
│
├── .claude/                        # ★ SOURCE OF TRUTH ★
│   ├── commands/*.md               # 10 Slash-Commands
│   ├── agents/*.md                 # 6 Custom-Agents (3 plus 3 -pro-Varianten)
│   ├── skills/*/SKILL.md           # 4 Skills
│   ├── hooks/*.py                  # 3 Hooks (SessionStart / PromptSubmit / PostToolUse), registriert in .claude-plugin/plugin.json und (Clone) settings.json
│   ├── hooks/triggers.json         # 65 Trigger-Muster (Schlagwort zu KB-Datei)
│   └── settings.json               # Permissions, WebFetch-Whitelist, Hooks im Clone-Modus
│
├── .codex/                         # ⚙ generiert von scripts/sync-platforms.py
│   ├── config.toml                 # Codex-Konfiguration
│   ├── prompts/*.md                # 10 Prompts
│   ├── agents/*.md                 # 6 Agents
│   └── skills/*/SKILL.md           # 4 Skills (mit Auto-Routing)
│
├── .codex-plugin/
│   └── plugin.json                 # ⚙ natives Codex-Plugin-Manifest
│
├── .agents/plugins/
│   └── marketplace.json            # ⚙ Codex-Marketplace-Definition
│
├── .github/
│   ├── copilot-instructions.md     # Top-Level für Copilot CLI
│   ├── workflows/                  # GitHub Actions (validate.yml, release.yml, kb-freshness.yml)
│   ├── prompts/<name>/PROMPT.md    # ⚙ 10 Prompts (generiert)
│   ├── agents/*.md                 # ⚙ 6 Agents (generiert)
│   └── skills/*/SKILL.md           # ⚙ 4 Skills (generiert)
│
├── knowledge/                      # 74 KB-Dateien plus INDEX.md (Gesetze, Themen, Urteile, Behörden, Checklisten, Anwalts- und Tool-Empfehlungen, englische Übersicht)
│   └── INDEX.md                    # einzige immer-geladene Datei (Claude Code via Hook)
│
├── templates/                      # LegalAudit-, Clean-, Disclaimer-Templates, git-hooks/, mcp/, client-test/
├── docs/                           # Doku-Site (GitHub Pages)
├── tests/                          # Offline-Unit-Tests (Hooks, Skripte, Zitatprüfung, Workflows, Client-Report)
└── scripts/
    ├── sync-platforms.py           # Codex/Copilot-Adapter-Generator
    ├── sync-pro-variants.py        # -pro-Agentenvarianten aus den Default-Agents erzeugen
    ├── legal-audit-pro-mode.py     # Pro-Mode-Marker setzen, löschen, abfragen
    ├── legal-status.py             # Plugin-Health-Check
    ├── audit-compare.py            # Audit-Diff-Tool
    ├── find-placeholders.py        # Platzhalter-Scanner
    ├── kb-freshness.py             # meldet KB-Dateien mit fälliger Verifikation
    ├── legal_paths.py              # Pfade: Plugin-Ordner und Audit-Archiv
    ├── placeholder_check.py        # Modul der Platzhalter-Erkennung
    ├── verify-citations.py         # Zitatpruefung: Bundesgerichte, EU-Cellar, Normen (optional)
    ├── citation_check/             # Module der Zitatpruefung
    ├── client-test.py              # Einstieg fuer /legal-client-test (check, profile, tempfile, init, plan, render, pdf)
    ├── client_report/              # Bibliothek des Website-CheckUps (nur Standardbibliothek)
    └── legal-audit-pdf.py          # PDF-Bundling
```

Verzeichnisse mit ⚙ werden automatisch aus `.claude/` generiert. Direkte Edits dort werden vom Sync-Tool überschrieben.

## Roadmap

- [x] **v1.6.0** Hooks laden Knowledge Base und Trigger aus dem Plugin statt aus dem Nutzerprojekt und bleiben unter der Ausgabegrenze von Claude Code; neun neue KB-Dateien (CRA, Produkthaftung, P2B-VO, Auskunftsanspruch, automatisierte Entscheidung, Beschäftigtendatenschutz, Checklisten Mobile App und API, englische Kurzübersicht), 65 Trigger-Muster, Release-Gate und wöchentliche KB-Aktualitätsprüfung
- [x] **v1.5.1** Gültiges Frontmatter für Agents und Befehle, Textkorrekturen
- [x] **v1.5.0** `/legal-client-test`: Website-CheckUp mit Report als HTML und PDF
- [x] **v1.4.3** Komponentenpfade im Plugin-Manifest, Marketplace-Quelle per HTTPS
- [x] **v1.4.2** Runde 2 der doppelten unabhängigen Prüfung der Wissensdatenbank abgeschlossen (alle acht Gruppen, 65 KB-Dateien), neue BGH-Entscheidungen zur Kündigungsschaltfläche und Widerrufsbelehrung, falsch zugeordnete Aktenzeichen entfernt
- [x] **v1.4.1** Korrekturen in 65 KB-Dateien nach doppelter unabhängiger Prüfung (Runde 1, Platzhalter 53 auf 50), Zitatprüfung erweitert um EU-Rechtsprechung über den Cellar (Status `PENDING`) und Normprüfung `--check-norms`; lokale Dateipfade aus ausgelieferten Dateien entfernt
- [x] **v1.4.0** Zitatprüfung gegen die Rechtsinformations-API des Bundes (`scripts/verify-citations.py` mit Offline-Tests und CI-Job), optionale MCP-Integration (`rechtsinformationen`), Doku-Site unter `docs/`, großes KB-Update (65 KB-Dateien, KI-Omnibus VO (EU) 2026/1744, § 356a BGB n. F., drei neue Leiturteile) und 35 Trigger-Muster
- [x] **v1.3.2** Pro-Mode für Claude-Pro-Abonnenten (Standard-Kontext statt 1M): `/legal-pro-mode enable`, sechs permanente Agent-Varianten, `${CLAUDE_PLUGIN_DATA}`-Marker
- [x] **v1.3.1** Natives Codex-Plugin-Manifest + Frontmatter-Order-Fix ([@AllstarGER](https://github.com/AllstarGER))
- [x] **v1.3.0** Multi-Platform-Support: Codex CLI + GitHub Copilot CLI (zusätzlich zu Claude Code)
- [x] **v1.3.0** GitHub Actions: `validate.yml` (Sync-Check, Disclaimer-Check, Platzhalter-Scan) + `release.yml` (Bundle-Build und Auto-Release bei Tag)
- [x] **v1.2.0** Tier-1-KB-Update-Wave: 40+ Aktenzeichen-Korrekturen, Primärquellen-Verifikation
- [x] **v1.1.0** Marketplace-Struktur (`.claude-plugin/marketplace.json`) + `/legal-audit-de-update`
- [ ] Marketplace-Submission für die offizielle Claude-Code-Plugin-Registry
- [x] Englische KB-Kurzübersicht in `knowledge/en/SUMMARY.md` (v1.6.0)
- [x] Zusätzliche Checklisten: Mobile Apps (iOS/Android BFSG), API-only Services (v1.6.0)
- [ ] Integration mit `trivy`, `bandit`, anderen Security-Scannern für kombinierte Audits
- [x] CI-Integration: wöchentliche Prüfung, welche KB-Dateien zur Verifikation fällig sind (v1.6.0; der Abgleich gegen Tier-1-Quellen bleibt `/legal-update`)

## Contributing

Beiträge willkommen! Siehe [CONTRIBUTING.md](CONTRIBUTING.md) für Details:
- Neue Checklisten
- Weitere KB-Artikel zu Spezial-Themen
- Übersetzung englischer Kurzfassungen
- Verifikation veralteter Zitate
- Bug-Reports bei falschen/veralteten Rechts-Informationen

## Disclaimer

> **⚠️ Dieses Plugin erzeugt keine Rechtsberatung im Sinne des § 2 RDG.**
>
> Alle Ausgaben (LegalAudit.md, Clean-Versionen, KB-Artikel, Command-Outputs) dienen der **technischen Vorbereitung** einer anwaltlichen Prüfung. Eine abschließende Prüfung durch einen zugelassenen Rechtsanwalt (Fachanwalt für IT-Recht oder spezialisierter Datenschutz-Experte) ist **zwingend erforderlich**, bevor Inhalte produktiv gesetzt werden.
>
> Gesetze und Rechtsprechung ändern sich — Aktualität stets verifizieren.
>
> Die Nutzung dieses Plugins erfolgt auf eigene Verantwortung. Die Autoren und Mitwirkenden übernehmen keine Haftung für Schäden, die aus der Nutzung oder dem Vertrauen auf die Ausgaben entstehen. Siehe [LICENSE](LICENSE) für den vollständigen Haftungsausschluss.

## Ethik und Verantwortung

Dieses Plugin soll:
- die **Vorbereitungszeit** für rechtliche Prüfungen reduzieren
- Standards **demokratisieren** (auch Solo-Gründer sollen compliant launchen können)
- Entwickler **sensibilisieren** für wichtige Rechtsthemen im DE/EU-Kontext

Dieses Plugin soll **nicht**:
- Anwältinnen oder Datenschutzbeauftragte ersetzen
- Produktiv-Entscheidungen ohne menschliche Prüfung legitimieren
- Fehlerhafte oder veraltete Auskünfte abdecken (dafür gibt es aktive Issues und PRs)

Wenn du das Plugin in professionellem Kontext nutzt, gib bitte an, dass es eine **Vor-Prüfung** ist und hole eine anwaltliche Freigabe ein.

## Security

Siehe [SECURITY.md](SECURITY.md) für die Vulnerability-Disclosure-Policy.

## License

[MIT](LICENSE) — frei für jeden Einsatzzweck. Alle Rechte an zitierten Gesetzestexten und Urteilen bleiben bei den jeweiligen Rechteinhabern (EU, Bundesrepublik Deutschland, Gerichten).

## Credits

Aufgebaut auf [Claude Code](https://claude.com/claude-code) von Anthropic.

Inspiriert von der Erkenntnis, dass DSGVO-Compliance für technische Teams ohne Rechtsabteilung unnötig schwer ist — und dass gutes Vorbereitungswerkzeug den Fachanwalts-Zugang für Solo-Gründer bezahlbar macht.

### Contributors

Herzlichen Dank an alle, die zu diesem Plugin beigetragen haben:

- [@AllstarGER](https://github.com/AllstarGER) — natives Codex-Plugin-Manifest, Frontmatter-Order-Bug-Fix und Real-World-Test gegen die Codex CLI ([PR #1](https://github.com/FutureRootsDE/legal-audit-de/pull/1), v1.3.1).

PRs willkommen — siehe [CONTRIBUTING.md](CONTRIBUTING.md).

---

**Fragen? Issues? Beiträge?** → [GitHub Issues](https://github.com/FutureRootsDE/legal-audit-de/issues) · [Discussions](https://github.com/FutureRootsDE/legal-audit-de/discussions) · [Wiki](https://github.com/FutureRootsDE/legal-audit-de/wiki)
