---
aktualisiert: 2026-12-26
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
quellen-sekundaer:
  - https://webbkoll.5july.net/
  - https://observatory.mozilla.org/
  - https://www.ssllabs.com/
  - https://www.deque.com/axe/
  - https://wave.webaim.org/
  - https://pa11y.org/
  - https://www.lda.bayern.de/
verifiziert-am: 2026-11-14
teilverifiziert-am: 2026-11-15
geltungsbereich: [DE, EU, weltweit]
---

> **Haftungsausschluss — Keine Rechtsberatung**
>
> Die hier genannten Scanner-Tools liefern **technische Indikatoren**. Sie
> ersetzen keine juristische Pruefung. Ein "gruenes" Webbkoll-Ergebnis bedeutet
> nicht DSGVO-Konformitaet; ein "rotes" Ergebnis ist nicht automatisch ein
> DSGVO-Verstoss.
>
> **Stand:** 2026-11-14

# Scanner- und Audit-Tools

## Kategorie-Ueberblick

Automatisierte Scanner pruefen Websites/APIs auf Datenschutz- und Sicherheits-
Indikatoren. Sie sind **schnell** (wenige Sekunden pro Scan) und decken
haeufige Probleme auf, ersetzen aber nie den Full-Audit mit JSON-Export-
Analyse, PII-Inventar und Vertragspruefung.

## Tier 1: Datenschutz-Scanner

### Webbkoll (5th of July Foundation)

| Feld | Wert |
|------|------|
| URL | https://webbkoll.5july.net/ (neue Domain seit 2024/25) |
| Frueher | webbkoll.dataskydd.net (redirected; ALTE URL nicht mehr benutzen) |
| Betreiber | 5th of July Foundation, Schweden; Entwicklung von dataskydd.net |
| Was wird geprueft | HTTPS-Redirect, HSTS, Referrer-Policy, Cookies (first- und third-party), externe Requests (Third-Party-Ressourcen), Server-Location, CSP-Header |
| Privatsphaere des Tools | Scan-Ergebnisse 24h im Server-Speicher; IP-Adressen werden nicht geloggt; nur ein essentieller Session-Cookie (CSRF-Schutz); Quellcode auf Codeberg |
| Nutzbarkeit | Single-URL-Scan, kostenlos, kein Account noetig |
| Alte URL-Hinweis | Wer Links zu `webbkoll.dataskydd.net` hat, bitte auf `webbkoll.5july.net` migrieren |

## Tier 2: Security-Scanner (Server/TLS/HTTP-Header)

### Mozilla Observatory

| Feld | Wert |
|------|------|
| URL | https://developer.mozilla.org/en-US/observatory (seit 2024/25; `observatory.mozilla.org` leitet per HTTP 301 permanent dorthin, verifiziert 2026-11-14) |
| Betreiber | Mozilla Foundation |
| Was wird geprueft | HTTP-Security-Header (CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy), Cookie-Attribute (Secure, HttpOnly, SameSite), Subresource Integrity |
| Bewertung | A+ bis F, detaillierte Empfehlungen |
| Relevanz fuer DSGVO | Art. 32 DSGVO nennt den Stand der Technik als Abwaegungskriterium; fehlende Header sind ein Indiz fuer unzureichende TOM, Art. 32 schreibt aber keinen Header-Standard vor |

### SSL Labs (Qualys)

| Feld | Wert |
|------|------|
| URL | https://www.ssllabs.com/ssltest/ |
| Was wird geprueft | TLS-Konfiguration, Cipher-Suites, Zertifikats-Kette, Vulnerabilitaeten (Heartbleed, POODLE, etc.) |
| Bewertung | A+ bis F |
| Relevanz | Art. 32 DSGVO: Stand der Technik ist ein Abwaegungskriterium; eine schwache TLS-Konfiguration ist ein Indiz fuer unzureichende TOM |

### Security Headers (securityheaders.com)

| Feld | Wert |
|------|------|
| URL | https://securityheaders.com/ |
| Betreiber | Snyk (laut Seitenfuss) |
| Was wird geprueft | HTTP-Security-Header (CSP, X-Content-Type-Options, HSTS, etc.) |
| Bewertung | A+ bis F |
| Besonderheit | Einfach, fokussiert, schnell |

## Tier 3: A11y/Barrierefreiheits-Scanner (BFSG)

### axe DevTools (Deque)

| Feld | Wert |
|------|------|
| URL | https://www.deque.com/axe/ |
| Verfuegbarkeit | Chrome-/Firefox-Extension (kostenlos), Pro-Version, CLI, CI-Integration |
| Was wird geprueft | WCAG 2.1 A/AA/AAA Automated Checks (decken nur einen Teil der Anforderungen ab), manuelle Pruefungen noetig |
| Relevanz | BFSG-Pflicht ab 2025-06-28 (Stichtage nach § 1 Abs. 2, 3 BFSG); ausgenommen sind nur Kleinstunternehmen, die Dienstleistungen anbieten oder erbringen (weniger als 10 Beschaeftigte und Jahresumsatz oder Jahresbilanzsumme hoechstens 2 Mio EUR, § 2 Nr. 17, § 3 Abs. 3 BFSG). Fuer Produkte gilt keine Kleinstunternehmen-Ausnahme. |

### Lighthouse Accessibility (Google)

| Feld | Wert |
|------|------|
| URL | integriert in Chrome DevTools (F12 → Lighthouse) |
| Was wird geprueft | Subset von axe-core, generiert Accessibility-Score |
| Relevanz | gut fuer Schnellcheck, axe detaillierter |

### WAVE (WebAIM)

| Feld | Wert |
|------|------|
| URL | https://wave.webaim.org/ |
| Was wird geprueft | Visuelle Darstellung der Probleme direkt auf der Seite |
| Besonderheit | Gut fuer visuelle Review mit Kunden |

### Pa11y

| Feld | Wert |
|------|------|
| URL | https://pa11y.org/ |
| Was ist es | CLI- und CI-orientiertes A11y-Test-Tool (npm), automatisierbar in Build-Pipelines |
| Was wird geprueft | WCAG 2.1 / 2.2 Konformitaet (per HTML CodeSniffer / axe-core) |
| Relevanz | BFSG-Pflicht ab 2025-06-28 (Ausnahme nur fuer Kleinstunternehmen bei Dienstleistungen, § 2 Nr. 17, § 3 Abs. 3 BFSG; siehe axe DevTools); automatisierte Regress-Tests in CI moeglich |
| Pricing | Open Source, kostenlos (LGPL-3.0) |

## Tier 4: DSGVO-Checklisten-Tools

### BayLDA "Pruef Dich selbst" / Checklisten

- Pruefung am 2026-05-08: Auf der BayLDA-Startseite (lda.bayern.de) wird **kein interaktives "Pruef Dich selbst"-Tool** unter dieser Bezeichnung gelistet.
- Verfuegbar sind:
  - **Datenschutz-Checkliste fuer Solo-Selbststaendige und KMU im Handel** (PDF, lda.bayern.de/media/checkliste/baylda_checkliste_handel_solo.pdf)
  - **Cyberfestung** (Cybersicherheits-Strategie, lda.bayern.de/de/cyberfestung.html)
  - Online-Formulare fuer Beschwerden, Beratung, Datenpannen-Meldung, DSB-Meldung
- Frueher diskutierte interaktive Selbstchecks sind aktuell nicht prominent verlinkt; gegebenenfalls direkt bei der BayLDA nachfragen. <<VERIFIKATION AUSSTEHEND>>

### IT-Recht Kanzlei Website-Scanner

- Teil der Schutzpakete (siehe [[anwaelte-tools/tools-generatoren]])
- Integriert in Abo ab Starter-Paket
- Scannt Cookies, eingebettete Dienste, Impressum / DSE / AGB auf Vollstaendigkeit

### Cookiebot Free Cookie-Scan

- URL: https://www.cookiebot.com/de/cookie-checker/
- Single-URL-Scan als Teaser fuer das Abo
- Listet erkannte Cookies + Zwecke

### Cookiepedia (OneTrust)

| Feld | Wert |
|------|------|
| URL | https://cookiepedia.co.uk/ |
| Betreiber | OneTrust |
| Was ist es | Cookie-Datenbank — Nachschlagewerk fuer einzelne Cookies (Anbieter, Zweck, Lebensdauer, Kategorie) |
| Relevanz fuer Audit | nuetzlich, um nicht-zugeordnete Cookies bei Webbkoll/Cookiebot-Scan einzuordnen |
| Pricing | kostenlos im Web-Interface (nicht erschoepfend); kommerzielle DB-Anbindung ueber OneTrust |

## Tier 5: Forensik / Tracker-Analyse

### Ghostery (Browser-Extension)

| Feld | Wert |
|------|------|
| URL | https://www.ghostery.com/ |
| Was macht es | zeigt Tracker auf jeder Website in Echtzeit |
| Relevanz fuer Audit | schnelle Einordnung welche Third-Party-Services aktiv sind |

### uBlock Origin mit Filterlisten

- Kostenlose Open-Source-Extension
- Macht Tracker, Scripts, iframes sichtbar (Developer-Tools-Ansicht)
- Relevant fuer manuelle Audits

### PrivacyBadger (EFF)

- URL: https://privacybadger.org/
- Automatisches Blockieren von Trackern
- Fuer Audit weniger hilfreich (blockiert, statt auflistet)

## Tier 6: Browser-DevTools (manuell)

Das wichtigste Audit-Tool ist eigentlich der Browser selbst:

- **Network-Tab** (F12 → Network) — alle HTTP-Requests, Ziel-Domains, Payload
- **Application → Cookies** — first- und third-party Cookies
- **Application → Storage** — localStorage / sessionStorage / IndexedDB
- **Application → Service Workers** — haeufig uebersehener Tracking-Vektor
- **Console** — Errors, Warnings, Tracking-Debug

**Pflicht-Workflow vor jedem Audit:**
1. Fresh Incognito-Tab, DevTools offen
2. URL laden, Network-Tab einfrieren (Throttling)
3. Cookie-Banner NICHT akzeptieren
4. Pruefen: was laedt VOR Consent? Alles bis auf notwendige Scripts ist problematisch
5. Screenshot der Network-Liste als Beweis
6. Dann Consent akzeptieren, erneut pruefen
7. Widerruf simulieren (Cookie-Banner zurueck), alle Cookies muessten geloescht werden

## Scanner-Workflow fuer vollstaendigen Audit

```
1. Webbkoll-Scan (5 sek)                    → Grobueberblick
2. Mozilla Observatory (1 min)               → Security-Header
3. SSL Labs (3 min)                          → TLS-Config
4. Lighthouse Accessibility (Chrome)         → Erstes A11y-Level
5. axe DevTools Extension                    → Detailliertes A11y
6. Manuell DevTools Network-Tab (10-30 min)  → tatsaechliches Tracking-Verhalten
7. Cookiebot / IT-Recht Scanner (falls Abo)  → Cookie-Inventar
8. JSON-Export / Codebase-Review             → Konfigurations-Tiefe
```

## Grenzen automatischer Scanner

Scanner sehen **nicht**:
- AVV-Vertraege (rechtlich, offline)
- Verarbeitungsverzeichnis (internes Dokument)
- TOM-Dokument (intern)
- Joint-Controller-Agreements
- Datenfluesse im Backend (Server-side API-Calls)
- Mobile Apps (nur Web)
- Interne Prozesse (Datenpannen-Reaktion, Betroffenen-Rechte-Workflow)
- Loeschkonzepte und tatsaechliche Umsetzung

## Wichtiger Update-Hinweis — Webbkoll Domain-Wechsel

Die frueher unter `webbkoll.dataskydd.net` bekannte Software wird jetzt unter
`webbkoll.5july.net` betrieben. Alte Links (auch in Dokumenten und INDEX-Files)
sollten migriert werden. Die Betreiberschaft ging von **dataskydd.net** zur
**5th of July Foundation** (Schweden). Quellcode weiterhin frei verfuegbar
auf Codeberg.

## Siehe auch

- [[themen/tom]] — technische und organisatorische Massnahmen
- [[themen/cookie-consent]]
- [[themen/tracking-analytics]]
- [[gesetze/dsgvo]] — Art. 32
- [[gesetze/bfsg]] — Barrierefreiheit
- [[anwaelte-tools/tools-consent-mgmt]]
- [[anwaelte-tools/tools-generatoren]]
- [[checklisten/audit-saas]]
- [[checklisten/audit-landingpage]]

## Aenderungsvermerk

- **2026-11-14** (Batch E, stale-only): Zwei Platzhalter mit Suffixen zu "Dauerhafte Verfuegbarkeit" (PrivacyScore) und "Existenz Pruef-Dich-selbst-Tool" (BayLDA, jeweils Stand 2026-05-08) auf die einheitliche Form des Verifikationsmarkers normiert. BFSG-Anwendungsstichtag 28.06.2025 gegen gesetze-im-internet.de/bfsg bestaetigt.
- **2026-11-14** (Batch E3, Live-Pruefung): Jeden Scanner-Eintrag live abgerufen. Webbkoll (webbkoll.5july.net), SSL Labs (ssllabs.com/ssltest/), axe DevTools (deque.com/axe/), WAVE (wave.webaim.org), Pa11y (pa11y.org), Cookiebot-Scanner (cookiebot.com/de/cookie-scanner/), Cookiepedia (cookiepedia.co.uk, weiterhin OneTrust), privacyguides.org, Ghostery (ghostery.com) und PrivacyBadger (privacybadger.org) erreichbar und unveraendert. **Mozilla Observatory**: alte URL `observatory.mozilla.org` liefert HTTP 301 permanent auf `developer.mozilla.org/en-US/observatory` — URL im Eintrag korrigiert. **PrivacyScore**: zweiter ECONNREFUSED am 2026-11-14 bestaetigt; Eintrag mit Hinweis verschaerft, Platzhalter bleibt. **securityheaders.com**: Live-WebFetch lieferte HTTP 403 (Bot-Schutz), Dienst im Browser weiterhin erreichbar — kein Markerwechsel. **BayLDA-Checklisten**: PDF `baylda_checkliste_handel_solo.pdf` auf lda.bayern.de weiterhin verlinkt, Platzhalter zum frueheren "Pruef Dich selbst"-Tool bleibt. `aktualisiert` und `verifiziert-am` auf 2026-11-14 gesetzt.
- **2026-11-15**: Korrekturen aus doppelter unabhaengiger Pruefung (Runde 1): BFSG-Ausnahme auf Kleinstunternehmen bei Dienstleistungen beschraenkt (§ 2 Nr. 17, § 3 Abs. 3 BFSG); Art. 32 DSGVO als Abwaegungsmassstab statt Header-/TLS-Standard; Pa11y-Lizenz LGPL-3.0; Cookiebot-Scanner-URL auf /de/cookie-checker/; Betreiber Snyk bei securityheaders.com; Prozentangabe zur axe-Abdeckung entfernt; Abschnitt privacytools.io (kein Scanner) gestrichen; Abschnitt PrivacyScore samt Marker entfernt (Dienst nicht erreichbar).
- **2026-12-25**: `quelle-primaer` ergaenzt (Leitnorm, URL abgerufen); Inhalte nicht neu geprueft. Am 2026-12-26 `teilverifiziert-am` deshalb auf 2026-11-15 zurueckgesetzt.
