# legal-audit-de: Knowledge Base Index

**Stand:** 2026-12-26 | **KB-Version:** 1.3 | **Letztes `/legal-update --all`:** 2026-05-08 | **Letztes `/legal-update --stale-only`:** 2026-11-14

Obsidian-kompatibler Markdown-Vault zum deutschen und europaeischen Recht. Diese INDEX.md laedt der SessionStart-Hook in jede Sitzung. Bei passenden Schlagwoertern (`.claude/hooks/triggers.json`) nennt der UserPromptSubmit-Hook Pfad, Pruefstand und Auszug der Artikel; die volle Datei kommt per Read oder `/legal-kb <slug>`.

## Disclaimer (global, gilt fuer alle KB-Dateien)

> Die hier gesammelten Inhalte sind **keine Rechtsberatung** im Sinne des § 2 RDG. Sie dienen der technischen Vorbereitung einer anwaltlichen Pruefung. Primaerquellen sind in jedem Einzelartikel verlinkt — bei Abweichungen gilt stets die Primaerquelle.

## Scope-Gebiete

| Gebiet | Verzeichnis | Kern-Dateien |
|--------|-------------|--------------|
| Datenschutz (DSGVO/BDSG/TDDDG) | `gesetze/`, `themen/` | `dsgvo.md`, `bdsg.md`, `tdddg.md`, `avv-muster.md`, `verarbeitungsverzeichnis.md`, `tom.md`, `dsfa.md`, `drittland-transfer.md`, `datenschutzerklaerung.md`, `cookie-consent.md`, `tracking-analytics.md`, `meldepflicht-datenpanne.md`, `auskunftsanspruch.md` (Art. 15 DSGVO), `automatisierte-entscheidung.md` (Art. 22 DSGVO, § 37a BDSG), `beschaeftigtendatenschutz.md` (§ 26 BDSG) |
| Marketing (UWG/PAngV) | `gesetze/`, `themen/` | `uwg.md` (inkl. EmpCo-Richtlinie (EU) 2024/825 / Greenwashing-Umsetzung), `pangv.md` (Preisangabengesetz vom 03.12.1984, geaendert durch BGBl. 2026 I Nr. 314; Aenderungen in Kraft ab 01.01.2027), `email-marketing.md`, `werbekennzeichnung.md`, `preisangaben.md` |
| Vertragsrecht (BGB) | `gesetze/`, `themen/` | `bgb-agb.md`, `agb-muster.md`, `widerrufsbelehrung.md` (§ 356a BGB elektronische Widerrufsfunktion), `button-loesung.md` (§ 312j Abs. 3 + § 312k + § 356a BGB) |
| Telemedien/Plattform (DDG/DSA/DMA/P2B) | `gesetze/`, `themen/` | `ddg.md`, `dsa.md`, `dma.md`, `p2b-vo.md` (VO (EU) 2019/1150), `impressum.md` |
| KI / Barrierefreiheit (AI Act / BFSG) | `gesetze/`, `themen/` | `ai-act.md` (VO (EU) 2024/1689 i. d. F. VO (EU) 2026/1744 "Digital Omnibus on AI" seit 27.07.2026), `bfsg.md`, `ki-transparenz.md`, `barrierefreiheit.md`, `ki-content.md` |
| Urheber/Marken (UrhG/MarkenG) | `gesetze/`, `themen/` | `urhg.md`, `markeng.md`, `urheber-stockfoto.md`, `fotos-dritter-kug.md`, `zitatrecht.md` |
| IT-Sicherheit (NIS2) | `gesetze/` | `nis2-bsig.md` |
| Produkt-Cybersicherheit (CRA) | `gesetze/` | `cra.md` (VO (EU) 2024/2847; Kapitel IV (Art. 35 bis 51) seit 11.06.2026, Art. 14 seit 11.09.2026, Rest ab 11.12.2027) |
| Produkthaftung | `gesetze/` | `produkthaftung.md` (ProdHaftG 2026, BGBl. 2026 I Nr. 321, seit 09.12.2026) |
| Social Media / Plattform-Pflege | `themen/` | `social-media-datenschutz.md` |
| Werbung mit Siegeln/Auszeichnungen | `themen/` | `siegel-werbung.md` |
| Tool-Katalog (DSGVO-Einordnung von ~80 SaaS-Tools) | `themen/` | `tool-katalog.md` |
| Englische Kurzuebersicht | `en/` | `SUMMARY.md` |

## Rechtsprechung (Auswahl)

Unter `urteile/`:
- `eugh-schrems-ii.md` — C-311/18, Drittland-Transfer USA (DPF-Beschluss 10.07.2023 verifiziert)
- `eugh-planet49.md` — C-673/17, Cookie-Einwilligung
- `bgh-cookie-einwilligung.md` — BGH I ZR 7/16, 28.05.2020 (Cookie-Einwilligung II, Planet49-Folgeurteil)
- `bgh-google-fonts.md` — LG Muenchen I, Endurteil v. 20.01.2022, 3 O 17493/20 (kein BGH-Urteil) + EuGH C-340/21, 14.12.2023
- `bgh-inbox-werbung.md` — **I ZR 25/19, 13.01.2022** (zuvor faelschlich I ZR 186/17 zitiert — am 2026-05-08 ueberall korrigiert)
- `eugh-meta-bundeskartellamt.md` — C-252/21 (+ OLG Duesseldorf-Verfahrensende 10.10.2024)
- `bgh-vi-zr-10-24-kontrollverlust.md` — BGH VI ZR 10/24, 18.11.2024 (Leitentscheidung Kontrollverlust als immaterieller Schaden Art. 82 DSGVO, Facebook-Scraping)
- `eug-latombe-dpf.md` — EuG T-553/23 „Latombe", 03.09.2025 (DPF-Angemessenheitsbeschluss erstinstanzlich bestaetigt; Rechtsmittel C-703/25 P anhaengig)
- `eugh-c-654-25-google-fonts-vorlage.md` — EuGH C-654/25 (anhaengig; BGH-Vorlage VI ZR 258/24 vom 28.08.2025 zu Google Fonts, dynamische IP-Adresse, provozierter DSGVO-Verstoss)

## Behoerden / Leitlinien

Unter `behoerden/`:
- `dsk-beschluesse.md` — Datenschutzkonferenz Bund/Laender
- `edsa-leitlinien.md` — European Data Protection Board
- `bfdi-leitfaeden.md` — Bundesbeauftragter
- `landesbeauftragte-kontakte.md` — LDA Bayern, LDI NRW, BlnBDI etc.

## Audit-Checklisten

Unter `checklisten/`:
- `audit-saas.md` — Next.js/React SaaS
- `audit-landingpage.md` — Marketing-/Landingpage
- `audit-ecommerce.md` — Shop-Systeme
- `audit-n8n.md` — n8n-Workflows
- `audit-content-blog.md` — Content/Blog/YouTube
- `audit-mobile-app.md`: Mobile Apps (iOS, Android, React Native, Flutter)
- `audit-api.md`: API und Backend ohne Oberflaeche
- `general-pre-launch.md` — generischer Pre-Launch-Check

## Anwalts-/Tool-Empfehlungen

Unter `anwaelte-tools/`:
- `fachanwaelte-it-recht.md` — Qualifikationen, Zertifikate
- `datenschutzbeauftragte.md` — BvD, udis, TUEV-zertifiziert
- `kanzleien-saas-spezialisiert.md` — konkrete Empfehlungen
- `tools-generatoren.md` — eRecht24, IT-Recht Kanzlei, Trusted Shops, Haendlerbund
- `tools-consent-mgmt.md` — Usercentrics, Cookiebot, Klaro, Osano
- `tools-scanner.md` — Webbkoll, Mozilla Observatory, SSL Labs, axe/Pa11y (Barrierefreiheit)
- `tools-aufsichtsbehoerden.md` — Meldewege

## Cross-Ref-Konventionen

- Obsidian-Style Wiki-Links: `[[themen/cookie-consent]]`
- YAML-Frontmatter pro Datei: `aktualisiert`, `quelle-primaer`, `verifiziert-am`, `geltungsbereich`
- Aenderung in einer Datei sollte per `## Siehe auch`-Block Cross-Ref-Dateien aktualisieren

## Bearbeitungs-Hinweise

- Primaer-Befuellung erfolgt durch `legal-researcher`-Agent via `/legal-update`
- Manuelle Eingriffe sind erlaubt und setzen `aktualisiert:` neu. `verifiziert-am:` aendert sich nur, wenn die Datei dabei gegen die Primaerquelle geprueft wurde
- Sekundaerquellen (Schwenke, Haerting, e-recht24) NIE als Zitat-Grundlage, nur zur Einordnung

## Update-Historie (letzter `--all`-Run)

- **2026-12-26:** Korrekturen aus unabhaengiger Zweitpruefung in 29 Dateien (u. a. § 312k BGB nach BGH I ZR 243/25, Leitsatz 3, und BT-Drs. 19/30840, S. 18; BSIG-Fassung nach BGBl. 2026 I Nr. 364; Open-Source-Ausnahme Art. 32 Abs. 5 CRA; kuenftiger Art. 30 Abs. 5 DSGVO; BGH VI ZR 97/22). Bestand unveraendert 74 Dateien plus INDEX, 57 offene Verifikationsmarker in 38 Dateien; veraltet sind `tool-katalog.md` sowie (ohne `verifiziert-am`) `beschaeftigtendatenschutz.md` und `audit-mobile-app.md`.
- **2026-12-25:** Neun neue Dateien (`gesetze/cra.md`, `gesetze/produkthaftung.md`, `gesetze/p2b-vo.md`, `themen/auskunftsanspruch.md`, `themen/automatisierte-entscheidung.md`, `themen/beschaeftigtendatenschutz.md`, `checklisten/audit-mobile-app.md`, `checklisten/audit-api.md`, `en/SUMMARY.md`); Rechtsstand-Delta in 26 Bestandsdateien (u. a. KI-VO-Fristen zum 02.12.2026, BGH VI ZR 97/22, Rechtsmittel C-703/25 P, Art. 30 Abs. 5 DSGVO beschlossen und noch nicht in Kraft), Querverweise ergaenzt. Bestand am 2026-12-25: 74 Dateien plus INDEX, 53 offene Verifikationsmarker in 37 Dateien, veraltet sind `tool-katalog.md` und (ohne `verifiziert-am`) `beschaeftigtendatenschutz.md`.
- **2026-05-08:** `/legal-update --all` ueber alle damals 63 KB-Dateien (historischer Wert, Stichtag 2026-05-08). Logs:
  - `.claude/logs/kb-updates.log` (62 Eintraege)
  - `.claude/logs/zitate-verifikation-2026-05-08.log` (134 Eintraege)
  - Schatten-Report: `audits/legal-update-2026-05-08-summary.md`
- **Hauptfunde:** 6 schwerwiegende Aktenzeichen-Korrekturen (I ZR 186/17 → I ZR 25/19; I ZR 93/20 → I ZR 134/20; I ZR 151/02 → I ZR 228/03; OLG Koeln 15 U 66/18 → 15 U 110/18; LG Mainz 3 O 12/20 falsche Zuordnung; OLG Hamburg 3 U 37/22 → 3 W 38/22). § 7 UWG Abs. 4 entfernt (existiert nicht). NEU ergaenzt: BGH I ZR 159/24 (Button-Loesung 09.10.2025), BGH I ZR 183/24 (Streichpreis 09.10.2025), OLG Hamburg 5 U 104/24 (LAION-Berufung 10.12.2025), EuGH C-604/22 (IAB Europe). ODR-Plattform-Pflicht aus Checklisten entfernt (abgeschaltet 20.07.2025).
- **2026-11-14:** `/legal-update --stale-only` ueber Themen- und Checklisten-Batches; Abschlusslauf mit Konsistenz-Normierung der Aktenzeichen-Marker, Aufloesen des ODR-Markers (VO (EU) 2024/3228) und KI-Kompetenz-Angleichung (Art. 4 KI-VO n. F.). Logs:
  - `.claude/logs/kb-update-2026-11-14-abschluss.log`
- **Verbleibende Platzhalter (Stand 2026-11-14, nach Review-Korrekturlauf PR #17):** 53 Verifikationsmarker laut `git grep -c` nach dem Verifikationsmarker in `knowledge/`; die jeweils aktuelle Zahl liefert `python scripts/find-placeholders.py` (inkl. der neu in Hinweisbloecke verschobenen Aussagen zu BAG 2 AZR 133/18 bzw. 8 AZR 253/20, BGH VIII ZR 21/19, VIII ZR 6/10, I ZR 61/20, I ZR 118/12, I ZR 102/10, I ZR 228/14). Schwerpunkte: strittige Aktenzeichen und Pricing-Angaben. Der zuvor gemeldete Verifikationsmarker zum neuen § 356a BGB-Wortlaut ist aufgeloest — die konsolidierte Fassung auf gesetze-im-internet.de zeigt jetzt die neue Paragraphenfassung (Umsetzung RL (EU) 2023/2673, BGBl. 2026 I Nr. 28 vom 05.02.2026, Anwendung seit 19.06.2026). Fehlzitate BGH I ZR 173/16 und I ZR 143/19 aus "Zitierbare Urteile" von preisangaben.md und pangv.md entfernt; der Befund ist in einem Hinweisblock dokumentiert. Naechster Recheck: `/legal-update --fix-pending`.
- **2026-11-15:** Korrekturen aus doppelter unabhaengiger Pruefung (Runde 2): Zeile zu `bgh-google-fonts.md` als LG-Muenchen-Endurteil (kein BGH-Urteil) mit EuGH C-340/21 vom 14.12.2023 gefasst; Zeile zu `bgh-cookie-einwilligung.md` auf BGH I ZR 7/16 vom 28.05.2020 beschraenkt (Aktenzeichen VI ZR 225/20 entfernt, in der Zieldatei nicht behandelt); `pangv.md` mit Fundstelle der Aenderung (BGBl. 2026 I Nr. 314).
