# legal-audit-de

> Multi-platform toolkit for systematic **German and EU legal audits** of codebases, live URLs, and legal documents — available for **Claude Code**, **OpenAI Codex CLI**, and **GitHub Copilot CLI**.
>
> **⚠️ This is NOT legal advice.** See [Disclaimer](#disclaimer) below.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Language](https://img.shields.io/badge/content%20language-German-informational)](#language)
[![Scope](https://img.shields.io/badge/scope-DE%20%2F%20EU-blue)](#legal-scope)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Plugin-orange)](#installation)
[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-supported-black)](#codex-cli)
[![Copilot CLI](https://img.shields.io/badge/GitHub%20Copilot%20CLI-supported-181717)](#github-copilot-cli)

🇩🇪 [Deutsche Version](README.md) · 📖 [Docs site](https://futurerootsde.github.io/legal-audit-de/)

---

## What is `legal-audit-de`?

A Claude Code plugin that acts like an IT / privacy legal audit workflow. It analyzes codebases, live websites, and individual legal documents for violations of **German and EU law** and produces:

- **`LegalAudit.md`** — finding table with severity classification (CRIT / HIGH / MED / LOW)
- **Clean versions** of flagged passages — ready to paste 1:1 into your project
- **Live browser checks** via `chrome-devtools-mcp` (cookie banner blocking, Google Fonts leaks, pre-/post-consent behavior)
- **Single-document reviews** (T&Cs, privacy policy, imprint, withdrawal notice, cookie policy)

## Who is this for?

Designed for developers, founders, and small teams operating in or targeting the German / EU market who:

- Don't have an in-house legal department
- Need to prepare compliance documentation before attorney review
- Want to reduce the hours of attorney billing spent on "obvious" issues
- Work with AI-assisted development and want their tooling to know DE/EU law specifics

**English-speaking engineers in Germany** are explicitly in scope — the plugin handles the rigorous German paragraph references while giving you English-language explanations in the wiki.

## Features

### 🔎 Commands

| Command | Purpose |
|---------|---------|
| `/legal-audit <path>` | Full legal audit of a codebase |
| `/legal-audit-live <url>` | Live browser check of a public URL |
| `/legal-client-test <url>` | Website check-up for agencies: report as HTML and PDF with your own letterhead |
| `/legal-doc-check <file>` | Single-document review (T&C / privacy / imprint / withdrawal / cookie / social bio) |
| `/legal-kb <slug>` | Load a specific KB article into context |
| `/legal-verify <topic>` | Attorney and tool recommendations |
| `/legal-update [--stale-only]` | Refresh KB against primary sources |
| `/legal-audit-de-update` | Update plugin + KB together (marketplace refresh + primary source verification) |
| `/legal-status` | Plugin health (KB age, placeholders, hook status, Pro-Mode status) |
| `/legal-pro-mode enable\|disable\|status` | Pro-Mode toggle (context-saving agent variants, same model) |

### 🤖 Agents

Three custom agents, all using the model alias `opus` (Claude Code resolves it to the current Opus model):

- `legal-auditor` — scans codebase, classifies findings
- `legal-researcher` — verifies every citation against Tier-1 primary sources
- `legal-text-writer` — produces clean versions with automatic disclaimer injection

**Pro-Mode** for small context windows or a tight usage quota: three `-pro` agent variants with the
same model and the same prompt plus a saving protocol (only matching KB chunks, short quotations,
partial runs for large codebases). Activate via `/legal-pro-mode enable` or
`python scripts/legal-audit-pro-mode.py enable`. The marker lives in
`~/.claude/legal-audit-de-pro-mode.json` and survives plugin updates. Pro-Mode does not change the
context window of the model.

### 📚 Knowledge Base

74 curated KB files with primary-source links (plus `knowledge/INDEX.md`, 75 files in total):

- **Statutes (17)**: GDPR (DSGVO), BDSG, TDDDG (cookies), UWG (competition), PAngV (pricing), BGB (civil code, T&C), DDG (digital services), DSA, DMA, AI Act, BFSG (accessibility), UrhG (copyright), MarkenG (trademark), NIS2-BSIG (IT security), CRA (Cyber Resilience Act, Regulation (EU) 2024/2847), ProdHaftG (product liability), P2B Regulation (EU) 2019/1150
- **Topics (28)**: T&C templates, right of access, automated decisions and scoring, employee data protection, DPA templates, accessibility, order button, cookie consent, privacy policy, international transfers, DPIA, email marketing, images of third parties (KUG), imprint, AI content, AI transparency, data breach notification, price indications, seal-based advertising, social media privacy, TOM, tool catalog (80+ tools), tracking and analytics, copyright and stock photos, ROPA, advertising labelling, withdrawal instructions, quotation right
- **Case law (9)**: ECJ Schrems II, Planet49, Meta/Bundeskartellamt, C-654/25 (Google Fonts, referral by the BGH); General Court T-553/23 (Latombe, EU-US data privacy framework); BGH Cookie Consent, Inbox Advertising, VI ZR 10/24 (loss of control); Munich I "Google Fonts"
- **Authorities (4)**: DSK, EDPB, BfDI, state data protection officers
- **Checklists (8)** for SaaS, landing pages, e-commerce, n8n, content/blog, mobile apps, APIs/backends, pre-launch
- **Attorney and tool recommendations (7)**: IT-law specialist attorneys, data protection officers, SaaS-focused law firms, generators, consent management, scanners, supervisory authorities
- **English overview (1)**: [`knowledge/en/SUMMARY.md`](knowledge/en/SUMMARY.md)

**Verification status (as of 2026-12-26):** In each KB file's frontmatter, `verifiziert-am` holds the date of the last full verification against primary sources. A file is stale if this date is more than 90 days old, missing or unusable; `aktualisiert` (last edit) and `teilverifiziert-am` (partial check) do not replace it. `python scripts/legal-status.py` currently reports 75 files: 70 current (verified at most 90 days ago), 3 stale (`themen/tool-katalog.md` over 180 days, `themen/beschaeftigtendatenschutz.md` and `checklisten/audit-mobile-app.md` without `verifiziert-am`), plus the navigation files `INDEX.md` and `en/SUMMARY.md`. 48 files additionally carry `teilverifiziert-am`. `python scripts/find-placeholders.py` reports 55 open `<<VERIFIKATION AUSSTEHEND>>` markers in 38 files and no `<<UNVERIFIZIERT>>` marker.

### 🔌 Optional MCP acceleration

If you register the [`rechtsinformationen-bund-de-mcp`](https://github.com/wolfgangihloff/rechtsinformationen-bund-de-mcp) server locally, the `legal-researcher` agent automatically uses structured ELI and ECLI access to the official German federal portal `rechtsinformationen.bund.de` instead of HTML scraping. The plugin works the same without it. Setup: [`templates/mcp/README.md`](templates/mcp/README.md).

### ⚡ Hook-based context management

The key: the 74 KB files are **not** loaded into every session. Instead:

- **SessionStart hook** loads only `knowledge/INDEX.md` (at most 9,500 characters; if the file is longer, history and editing notes are dropped first)
- **UserPromptSubmit hook** matches prompts against regex patterns in `.claude/hooks/triggers.json` and gives path, verification date and an excerpt from the overview for up to 4 matching KB files (at most 9,000 characters in total); further matches appear as a list of paths. Claude loads the full text with Read or `/legal-kb`
- **PostToolUse hook** checks written `.md` files under `docs/legal-audit/` (in legal-audit-de workspaces also `knowledge/`, `templates/` and `audits/`): a missing disclaimer produces a warning, duplicate finding IDs block

Knowledge base and triggers always come from the plugin folder, never from your project. This keeps your context window lean while current legal knowledge is always within reach.

## Installation

### Requirements

- Python ≥ 3.10 (for hook scripts and the sync tool)
- One of the following CLIs:
  - [Claude Code](https://claude.com/claude-code) ≥ 2.0 (full feature support)
  - [OpenAI Codex CLI](https://github.com/openai/codex) (with limitations — see below)
  - [GitHub Copilot CLI](https://docs.github.com/en/copilot/github-copilot-in-the-cli) (with limitations — see below)
- Optional: [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) for `/legal-audit-live` and `/legal-client-test`
- Optional: [Obsidian](https://obsidian.md/) for visual KB navigation (graph view, backlinks)

### Claude Code (recommended — full hook architecture)

#### Marketplace

```bash
# In Claude Code — add marketplace, then install plugin
/plugin marketplace add FutureRootsDE/legal-audit-de
/plugin install legal-audit-de@futureroots-legal
```

For updates later:
```bash
/plugin marketplace update futureroots-legal
/legal-audit-de-update
```

#### Workspace clone

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
claude
```

In a clone, `.claude/settings.json` registers the same hooks as the installed plugin (Claude Code asks whether you trust the folder when you first open it). On start, the SessionStart hook automatically loads `knowledge/INDEX.md`. Then you can run:

```
/legal-audit /path/to/your/project
```

### Codex CLI

Requires [OpenAI Codex CLI](https://github.com/openai/codex).

#### As a Codex plugin / marketplace

```bash
codex plugin marketplace add FutureRootsDE/legal-audit-de
```

The repository contains:

- `.codex-plugin/plugin.json` as the native Codex plugin manifest
- `.agents/plugins/marketplace.json` as the Codex marketplace definition
- `.codex/skills/` with the Codex-ported skills

#### As a workspace clone

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
codex
```

Codex loads `AGENTS.md` in a workspace. Codex adapters live under `.codex/`; native plugin metadata lives under `.codex-plugin/`. Slash prompts live under `.codex/prompts/`. Run:

```
/legal-audit ./your-project
```

**Differences from Claude Code:**
- No SessionStart / UserPromptSubmit hooks → skills load `knowledge/INDEX.md` themselves and pull relevant KB chunks on demand (auto-routing).
- No `WebSearch` tool → Tier-1 verification only via `http.get` against the whitelist in `.codex/config.toml`.
- Model selection: the agents name the Claude alias `opus` (with a `model_note`); Codex users select an equivalent large-context model (e.g. `gpt-5`).

### GitHub Copilot CLI

Requires `gh` CLI with a Copilot subscription, or standalone GitHub Copilot CLI.

```bash
git clone https://github.com/FutureRootsDE/legal-audit-de.git
cd legal-audit-de
gh copilot suggest "Run legal-audit on the current directory"
```

Copilot auto-loads `.github/copilot-instructions.md`. Slash prompts live under `.github/prompts/<name>/PROMPT.md`.

**Differences from Claude Code:**
- No hook API → analogous auto-routing as in Codex.
- Permissions are managed via GitHub App scopes, not via plugin config. The whitelist in `.github/copilot-instructions.md` is a convention, not enforcement.
- `model:` fields in agents are ignored; Copilot uses its own default.

### Maintainer workflow (cross-platform sync)

If you edit `.claude/` (the source of truth), run the sync before committing:

```bash
python scripts/sync-platforms.py --apply  # generates .codex/, .codex-plugin/, and .github/prompts/
python scripts/sync-platforms.py --check  # CI mode: exit 1 on drift
```

The `validate.yml` GitHub Action blocks PRs when the sync wasn't run. Its jobs: platform adapter sync check, citation check unit tests (no network, run as `python -m unittest discover -s tests`), Pro-Mode agent variant drift check, Pro-Mode toggle smoke test and plugin in a foreign project (hooks), each on Ubuntu and Windows, plus disclaimer validation, placeholder scan (open markers are informational, an unreadable or missing KB fails the job) and Markdown lint (relaxed). Size of the test suite: 951 tests. Actions are pinned by commit SHA. `kb-freshness.yml` reports KB files due for verification in an issue every week; `release.yml` only publishes when tests, sync checks and the comparison of tag and version pass. In addition, `python scripts/sync-pro-variants.py --check` verifies the `-pro` agent variants for drift.

## Quick Start

### 1. Codebase audit

```
/legal-audit /path/to/your/nextjs-saas
```

Claude detects the project type (mobile app / SaaS / landing page / e-commerce / n8n / content / API), picks the matching checklist, and dispatches the three agents for full analysis + clean versions + citation verification. Output lands in `docs/legal-audit/` inside the target project.

### 2. Live website check

```
/legal-audit-live https://your-website.com
```

Uses browser automation to check which third-party requests fire before and after cookie consent. Catches classic violations: Google Fonts runtime leaks, trackers before consent, pixels without opt-in.

### 3. Document review

```
/legal-doc-check /path/to/your/tos.md
```

Individual legal texts (T&C, privacy policy, imprint, withdrawal notice, cookie policy) are reviewed against current law. Produces a finding table + fully corrected version.

### 4. Helper scripts (optional)

If `python` is not available, use `python3`.

```bash
python scripts/legal-status.py [--verbose] [--json]   # KB age, placeholders, hooks, Pro-Mode
python scripts/find-placeholders.py [--json] [--group-by-file]
python scripts/kb-freshness.py [--format markdown|json] [--max-age-days N] [--fail-on-stale]
python scripts/verify-citations.py [options]          # citation check, standard library only
```

`verify-citations.py` checks federal court case numbers against the German federal legal-information API and ECJ/General Court case numbers against the Cellar of the EU Publications Office (status `PENDING` for pending cases; `--no-eu` switches the EU check off). With `--check-norms` (a mode of its own), statute citations are checked against gesetze-im-internet.de and BGBl. references against recht.bund.de (`--max-bgbl N`, default 0); ambiguous numbers in `§§` lists are reported as `NORM_AMBIGUOUS` without a lookup (a note, not an error). Further options: `--path`, `--json`, `--offline`, `--only-pending`, `--today YYYY-MM-DD`, `--strict` (exit 1 on `DATE_MISMATCH`, with `--check-norms` on `NORM_MISSING`, `ABSATZ_MISSING` or `BGBL_MISSING`; exit 4 if there is no other error but citations could not be checked), `--timeout`, `--rate`, `--eu-rate`, `--norm-rate`, `--no-cache`, `--cache-dir`, `--cache-ttl-days` and `--write-ecli` (with `--dry-run` preview only). A hit counts as a primary-source confirmation, a missing hit is never proof to the contrary.

`find-placeholders.py` exits with 1 if a KB file is unreadable and with 2 if the KB is missing or empty; markers alone give exit 0.

## Legal scope

**Covered:** GDPR · BDSG · TDDDG · UWG · PAngV · BGB/AGB · DDG · DSA · DMA · AI Act · BFSG · UrhG · KUG · MarkenG · NIS2-BSIG · CRA · ProdHaftG · P2B Regulation

**Out of scope:** Criminal law · Employment law · Tax law (except HGB § 257 retention) · Corporate law · Jurisdictions outside DE/EU

## Language

All outputs, findings, and KB articles are in **German**. Code comments and metadata use English.

Why German content? Because German legal paragraph wording is binding in the original language. A slightly off translation of "§ 7 Abs. 3 UWG" into English could mislead an attorney reviewing your output. The plugin therefore keeps all legal text in German — but gives you English-language explanations in the [wiki](https://github.com/FutureRootsDE/legal-audit-de/wiki/Home-English) and this README.

## Source hierarchy

The `legal-researcher` agent verifies every citation against:

**Tier 1** (binding): `eur-lex.europa.eu`, `gesetze-im-internet.de`, `rechtsprechung-im-internet.de`, `curia.europa.eu`, `bundesanzeiger.de`

**Tier 2** (official secondary): `bfdi.bund.de`, `datenschutzkonferenz-online.de`, `edpb.europa.eu`, state data protection officers, `bsi.bund.de`

**Tier 3** (context only, never as citation evidence): Law firm blogs

Every verification is logged under `.claude/logs/zitate-verifikation-<date>.log`.

## Architecture

See [CLAUDE.md](CLAUDE.md) (Claude-specific) and [AGENTS.md](AGENTS.md) (cross-platform). Short version:

```
legal-audit-de/
├── AGENTS.md                       # Top-level for Codex / generic agent CLIs
├── CLAUDE.md                       # Claude Code-specific guide
├── README.md / README.en.md        # User docs (DE / EN)
│
├── .claude-plugin/
│   ├── plugin.json                 # Claude Code plugin manifest
│   └── marketplace.json            # Marketplace metadata
│
├── .claude/                        # ★ SOURCE OF TRUTH ★
│   ├── commands/*.md               # 10 slash commands
│   ├── agents/*.md                 # 6 custom agents (3 plus 3 -pro variants)
│   ├── skills/*/SKILL.md           # 4 skills
│   ├── hooks/*.py                  # 3 hooks (SessionStart / PromptSubmit / PostToolUse), registered in .claude-plugin/plugin.json and (clone) settings.json
│   ├── hooks/triggers.json         # 65 trigger patterns (keyword to KB file)
│   └── settings.json               # Permissions, WebFetch whitelist, hooks in clone mode
│
├── .codex/                         # ⚙ generated by scripts/sync-platforms.py
│   ├── config.toml                 # Codex configuration
│   ├── prompts/*.md                # 10 prompts
│   ├── agents/*.md                 # 6 agents
│   └── skills/*/SKILL.md           # 4 skills (with auto-routing)
│
├── .codex-plugin/
│   └── plugin.json                 # ⚙ native Codex plugin manifest
│
├── .agents/plugins/
│   └── marketplace.json            # ⚙ Codex marketplace definition
│
├── .github/
│   ├── copilot-instructions.md     # Top-level for Copilot CLI
│   ├── workflows/                  # GitHub Actions (validate.yml, release.yml, kb-freshness.yml)
│   ├── prompts/<name>/PROMPT.md    # ⚙ 10 prompts (generated)
│   ├── agents/*.md                 # ⚙ 6 agents (generated)
│   └── skills/*/SKILL.md           # ⚙ 4 skills (generated)
│
├── knowledge/                      # 74 KB files plus INDEX.md (statutes, topics, case law, authorities, checklists, attorney and tool recommendations, English overview)
│   └── INDEX.md                    # only always-loaded file (Claude Code via hook)
│
├── templates/                      # LegalAudit, clean, disclaimer templates, git-hooks/, mcp/, client-test/
├── docs/                           # documentation site (GitHub Pages)
├── tests/                          # offline unit tests (hooks, scripts, citation check, workflows, client report)
└── scripts/
    ├── sync-platforms.py           # Codex / Copilot adapter generator
    ├── sync-pro-variants.py        # generate -pro agent variants from the default agents
    ├── legal-audit-pro-mode.py     # set, clear and query the Pro-Mode marker
    ├── legal-status.py             # plugin health check
    ├── audit-compare.py            # audit diff tool
    ├── find-placeholders.py        # placeholder scanner
    ├── kb-freshness.py             # reports KB files due for verification
    ├── legal_paths.py              # paths: plugin folder and audit archive
    ├── placeholder_check.py        # module for placeholder detection
    ├── verify-citations.py         # citation check: federal courts, EU Cellar, norms (optional)
    ├── citation_check/             # modules of the citation check
    ├── client-test.py              # entry point for /legal-client-test (check, profile, tempfile, init, plan, render, pdf)
    ├── client_report/              # library of the website check-up (standard library only)
    └── legal-audit-pdf.py          # PDF bundling
```

Directories marked ⚙ are automatically generated from `.claude/`. Direct edits there are overwritten by the sync tool.

## Roadmap

- [x] **v1.6.0** Hooks load knowledge base and triggers from the plugin instead of the user project and stay below the output limit of Claude Code; nine new KB files (CRA, product liability, P2B Regulation, right of access, automated decisions, employee data protection, checklists for mobile apps and APIs, English overview), 65 trigger patterns, release gate and weekly KB freshness check
- [x] **v1.5.1** Valid frontmatter for agents and commands, text corrections
- [x] **v1.5.0** `/legal-client-test`: website check-up with a report as HTML and PDF
- [x] **v1.4.3** Component paths in the plugin manifest, marketplace source via HTTPS
- [x] **v1.4.2** Round 2 of the double independent review of the knowledge base completed (all eight groups, 65 KB files), new Federal Court of Justice rulings on the cancellation button and on withdrawal instructions, misattributed case numbers removed
- [x] **v1.4.1** Corrections in 65 KB files after a double independent review (round 1, placeholders 53 to 50), citation check extended to EU case law via Cellar (status `PENDING`) and norm check `--check-norms`; local file paths removed from shipped files
- [x] **v1.4.0** Citation check against the German federal legal-information API (`scripts/verify-citations.py` with offline tests and CI job), optional MCP integration (`rechtsinformationen`), documentation site under `docs/`, large KB update (65 KB files, AI Omnibus Regulation (EU) 2026/1744, § 356a BGB as amended, three new landmark rulings) and 35 trigger patterns
- [x] **v1.3.2** Pro-Mode for Claude Pro subscribers (standard context instead of 1M): `/legal-pro-mode enable`, six permanent agent variants, `${CLAUDE_PLUGIN_DATA}` marker
- [x] **v1.3.1** Native Codex plugin manifest + frontmatter-order fix ([@AllstarGER](https://github.com/AllstarGER))
- [x] **v1.3.0** Multi-platform support: Codex CLI + GitHub Copilot CLI (in addition to Claude Code)
- [x] **v1.3.0** GitHub Actions: `validate.yml` (sync check, disclaimer check, placeholder scan) + `release.yml` (bundle build and auto-release on tag)
- [x] **v1.2.0** Tier-1 KB update wave: 40+ case-number corrections, primary-source verification
- [x] **v1.1.0** Marketplace structure (`.claude-plugin/marketplace.json`) + `/legal-audit-de-update`
- [ ] Submission to the official Claude Code plugin marketplace registry
- [x] English KB summary under `knowledge/en/SUMMARY.md` (v1.6.0)
- [x] Additional checklists: mobile apps (iOS / Android BFSG), API-only services (v1.6.0)
- [ ] Integration with `trivy`, `bandit`, other security scanners for combined audits
- [x] CI integration: weekly check which KB files are due for verification (v1.6.0; the comparison against Tier-1 sources remains `/legal-update`)

## Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) (German) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md) (English):
- New checklists
- KB articles on special topics
- English wiki translations
- Verification of outdated citations
- Bug reports for incorrect statements

## Disclaimer

> **⚠️ This plugin does NOT provide legal advice within the meaning of § 2 RDG (German Legal Services Act).**
>
> All outputs (LegalAudit.md, clean versions, KB articles, command results) are intended as **technical preparation** for review by a licensed attorney. Final approval by a qualified attorney (specialist for IT law, or a certified data protection expert) is **mandatory** before putting content into production.
>
> Laws and case law change — verify currency before relying on any output.
>
> Use of this plugin is at your own risk. The authors and contributors assume no liability for damages arising from use or reliance on the outputs. See [LICENSE](LICENSE) for the full disclaimer.

## Ethics and responsibility

This plugin is meant to:
- **Reduce preparation time** for legal reviews
- **Democratize standards** — even solo founders should be able to launch compliantly
- **Sensitize developers** to key legal topics in the DE/EU context

This plugin is **not** meant to:
- Replace attorneys or data protection officers
- Legitimize production decisions without human review
- Cover up incorrect or outdated statements (we maintain issues and PRs for that)

If you use the plugin professionally, please indicate that it's a **preparatory tool** and secure attorney sign-off.

## Security

See [SECURITY.md](SECURITY.md) for the vulnerability disclosure policy.

## License

[MIT](LICENSE) — free for any purpose. All rights to cited statutes and judgments remain with their respective holders (EU, Federal Republic of Germany, courts).

## Credits

Built on [Claude Code](https://claude.com/claude-code) by Anthropic.

Inspired by the observation that GDPR compliance is unnecessarily hard for technical teams without a legal department — and that good preparation tooling makes qualified attorney access affordable for solo founders.

### Contributors

Heartfelt thanks to everyone who has contributed to this plugin:

- [@AllstarGER](https://github.com/AllstarGER) — native Codex plugin manifest, frontmatter-order bug fix, and real-world validation against the Codex CLI ([PR #1](https://github.com/FutureRootsDE/legal-audit-de/pull/1), v1.3.1).

PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) / [CONTRIBUTING.en.md](CONTRIBUTING.en.md).

---

**Questions? Issues? Contributions?** → [GitHub Issues](https://github.com/FutureRootsDE/legal-audit-de/issues) · [Discussions](https://github.com/FutureRootsDE/legal-audit-de/discussions) · [Wiki](https://github.com/FutureRootsDE/legal-audit-de/wiki)
