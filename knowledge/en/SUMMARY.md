---
title: Knowledge Base Summary (English)
aktualisiert: 2026-12-25
sprache: en
abgeleitet-aus:
  - knowledge/INDEX.md
  - README.en.md
  - docs/knowledge-base.md
geltungsbereich: [DE, EU]
---

> **Disclaimer: no legal advice (Haftungsausschluss: Keine Rechtsberatung)**
>
> This page was written by an AI (Claude, Anthropic). It is navigation help and
> **not legal advice** within the meaning of section 2 of the German Legal
> Services Act (§ 2 RDG). Neither this page nor the articles it points to replace
> a review by a qualified lawyer admitted in Germany. Laws and case law change;
> check the primary source linked in each article. If this summary and a German
> article differ, the primary source and then the German article prevail.
>
> **Last updated:** 2026-12-25

# Knowledge Base: English Summary

## Overview

The folder `knowledge/` is a curated Markdown vault (Obsidian compatible) on German and EU law for software projects. The audit commands use it as their reference, so that findings rest on checked sources instead of model memory. This page makes **no legal statements of its own** and does not translate individual articles.

**The articles are written in German**, because the wording of German law is binding in German and a loose translation could mislead a lawyer reading your report. File names, frontmatter keys and this summary should be enough to find the right article; you can then ask Claude to explain it in English.

## What it covers

**In scope:** GDPR and German data protection law, device access and cookies, unfair competition and price indication, contract and consumer law, digital services and platform regulation, AI, accessibility, copyright and image rights, trade marks, IT security, cybersecurity of products, product liability.

**Out of scope:** criminal law, employment law, tax law (except retention periods), corporate law, jurisdictions outside Germany and the EU.

## Folder structure

| Folder | Content |
|--------|---------|
| `INDEX.md` | German table of contents, the only file that is loaded in every session |
| `gesetze/` | One article per statute or regulation |
| `themen/` | Cross-cutting topics such as cookie consent or data breaches |
| `urteile/` | Key court decisions and pending proceedings |
| `behoerden/` | Guidance and contacts of supervisory authorities |
| `checklisten/` | Audit checklists per codebase type |
| `anwaelte-tools/` | How to find lawyers, data protection officers and tools |
| `en/` | This summary |

## Files by area

### Data protection

- Statutes: `gesetze/dsgvo.md` (GDPR), `gesetze/bdsg.md` (Federal Data Protection Act), `gesetze/tdddg.md` (device access, cookies)
- Consent and tracking: `themen/cookie-consent.md`, `themen/tracking-analytics.md`, `themen/social-media-datenschutz.md`, `themen/tool-katalog.md` (tool catalogue)
- Documents: `themen/datenschutzerklaerung.md` (privacy policy), `themen/avv-muster.md` (data processing agreement), `themen/verarbeitungsverzeichnis.md` (records of processing), `themen/dsfa.md` (impact assessment)
- Security and transfers: `themen/tom.md` (technical and organisational measures), `themen/meldepflicht-datenpanne.md` (breach notification), `themen/drittland-transfer.md` (transfers to third countries)
- Rights and special cases: `themen/auskunftsanspruch.md` (right of access), `themen/automatisierte-entscheidung.md` (automated decisions, scoring), `themen/beschaeftigtendatenschutz.md` (employee data)

### Marketing and prices

- Statutes: `gesetze/uwg.md` (unfair competition), `gesetze/pangv.md` (price indication)
- Topics: `themen/email-marketing.md`, `themen/werbekennzeichnung.md` (labelling of advertising), `themen/preisangaben.md` (prices), `themen/siegel-werbung.md` (seals and badges)

### Contracts and consumers

- Statute: `gesetze/bgb-agb.md` (Civil Code, terms and conditions)
- Topics: `themen/agb-muster.md` (terms and conditions), `themen/widerrufsbelehrung.md` (right of withdrawal), `themen/button-loesung.md` (order, cancellation and withdrawal buttons)

### Digital services and platforms

- Statutes: `gesetze/ddg.md` (German Digital Services Act, legal notice), `gesetze/dsa.md` (EU Digital Services Act), `gesetze/dma.md` (Digital Markets Act), `gesetze/p2b-vo.md` (Platform-to-Business Regulation)
- Topic: `themen/impressum.md` (legal notice)

### Artificial intelligence

- Statute: `gesetze/ai-act.md`
- Topics: `themen/ki-transparenz.md` (transparency), `themen/ki-content.md` (AI-generated content)

### Accessibility, copyright, trade marks, IT security, products

- Accessibility: `gesetze/bfsg.md`, `themen/barrierefreiheit.md`
- Copyright and images: `gesetze/urhg.md`, `themen/urheber-stockfoto.md` (stock photos), `themen/fotos-dritter-kug.md` (photos of people), `themen/zitatrecht.md` (quotations)
- Trade marks: `gesetze/markeng.md`
- IT security: `gesetze/nis2-bsig.md`
- Products with digital elements: `gesetze/cra.md` (Cyber Resilience Act), `gesetze/produkthaftung.md` (Product Liability Act)

### Case law

- EU courts: `urteile/eugh-schrems-ii.md`, `urteile/eugh-planet49.md`, `urteile/eugh-meta-bundeskartellamt.md`, `urteile/eugh-c-654-25-google-fonts-vorlage.md` (Google Fonts referral), `urteile/eug-latombe-dpf.md`
- German courts: `urteile/bgh-cookie-einwilligung.md`, `urteile/bgh-inbox-werbung.md`, `urteile/bgh-vi-zr-10-24-kontrollverlust.md` (loss of control over data), `urteile/bgh-google-fonts.md` (despite the file name a Munich Regional Court judgment)

### Authorities

`behoerden/dsk-beschluesse.md`, `behoerden/edsa-leitlinien.md` (EDPB), `behoerden/bfdi-leitfaeden.md`, `behoerden/landesbeauftragte-kontakte.md` (state authorities)

### Checklists

| Project type | File |
|--------------|------|
| SaaS (Next.js, React) | `checklisten/audit-saas.md` |
| Landing page | `checklisten/audit-landingpage.md` |
| Online shop | `checklisten/audit-ecommerce.md` |
| n8n workflows | `checklisten/audit-n8n.md` |
| Content site or blog | `checklisten/audit-content-blog.md` |
| Mobile app | `checklisten/audit-mobile-app.md` |
| API or backend without user interface | `checklisten/audit-api.md` |
| Unclear or mixed | `checklisten/general-pre-launch.md` |

### Lawyers and tools

`anwaelte-tools/fachanwaelte-it-recht.md`, `anwaelte-tools/kanzleien-saas-spezialisiert.md`, `anwaelte-tools/datenschutzbeauftragte.md`, `anwaelte-tools/tools-generatoren.md`, `anwaelte-tools/tools-consent-mgmt.md`, `anwaelte-tools/tools-scanner.md`, `anwaelte-tools/tools-aufsichtsbehoerden.md`

## How content is loaded

The articles are not all loaded into every session:

1. **SessionStart hook** loads only `INDEX.md`, shortened in a controlled way if it would exceed 9,500 characters.
2. **UserPromptSubmit hook** compares your prompt with the patterns in `.claude/hooks/triggers.json` and adds pointers, not whole articles: path, verification date and an excerpt from the overview section for up to four articles, at most 9,000 characters in total. Further matches appear as a list of paths. Claude opens the full article with Read or `/legal-kb` before relying on it. Most patterns are German terms; common English ones such as `cookie`, `consent`, `privacy policy` or `accessibility` also match.
3. **`/legal-kb <slug>`** loads an article on request, for example `/legal-kb cookie-consent`. The slug is the file name without `.md`. A command call loads at most three files.

Codex CLI and GitHub Copilot CLI have no such hooks; there the skills read `INDEX.md` and pick the articles.

## Sources and verification

| Tier | Use | Sources |
|------|-----|---------|
| 1 | Only accepted proof for a citation | `eur-lex.europa.eu`, `gesetze-im-internet.de`, `rechtsprechung-im-internet.de`, `curia.europa.eu`, `bundesanzeiger.de` |
| 2 | Official guidance | `bfdi.bund.de`, `datenschutzkonferenz-online.de`, `edpb.europa.eu`, state authorities, `bsi.bund.de` |
| 3 | Context only, never proof | Law firm and specialist blogs |

Reading the frontmatter of an article:

- `verifiziert-am`: date of the last check against primary sources
- `teilverifiziert-am`: only partly verified, never counted as fresh
- `aktualisiert`: last edit
- `geltungsbereich`: Germany (`DE`), EU (`EU`) or both

Statements that are still unconfirmed carry a visible marker in the text. `python scripts/find-placeholders.py` lists them, `python scripts/legal-status.py` shows the age of the articles.

## See also

- [[INDEX]]: full German index
- `README.en.md`: installation and commands
