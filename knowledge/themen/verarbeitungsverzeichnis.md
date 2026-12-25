---
aktualisiert: 2026-12-26
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
quellen-sekundaer:
  - https://www.datenschutzkonferenz-online.de/kurzpapiere.html
  - https://www.bfdi.bund.de/
verifiziert-am: 2026-11-14
teilverifiziert-am: 2026-12-26
geltungsbereich: [DE, EU]
---

> **Haftungsausschluss — Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) auf Basis oeffentlicher
> Rechtsquellen erstellt. Es ist **ausdruecklich keine Rechtsberatung** im Sinne
> des § 2 RDG. Eine Pruefung durch einen zugelassenen Rechtsanwalt ist zwingend
> erforderlich, bevor Inhalte produktiv eingesetzt werden.
>
> **Stand:** 2026-12-26

# Verzeichnis von Verarbeitungstätigkeiten (VVT) — Art. 30 DSGVO

## Kurz-Überblick

Das Verzeichnis von Verarbeitungstätigkeiten (VVT) ist die interne Datenschutz-Dokumentation, die die DSGVO von fast jedem Unternehmen verlangt. Es dient als Nachweis der Rechenschaftspflicht (Art. 5 Abs. 2 DSGVO) und ist Grundlage für Audits, Betroffenenauskünfte und DSFAs. Bei Anfrage muss es der Aufsichtsbehörde vorgelegt werden (Art. 30 Abs. 4).

## Kernaussagen

### Pflicht zur Führung (Art. 30 Abs. 5)

**Grundsätzlich pflichtig**, außer wenn ALLE vier Voraussetzungen erfüllt sind:
1. Unternehmen mit weniger als 250 Mitarbeitern, UND
2. Verarbeitung birgt **kein** Risiko für die Rechte und Freiheiten der Betroffenen, UND
3. Verarbeitung ist **gelegentlich**, UND
4. **keine** besonderen Kategorien (Art. 9) oder strafrechtlichen Daten (Art. 10)

→ In der Praxis: **Fast jedes Unternehmen braucht ein VVT**, weil die laufende Verarbeitung von Mitarbeiter- und Kundendaten selten „nur gelegentlich" ist.

**Beschlossene Neufassung, noch nicht in Kraft (Stand 2026-12-26):** Die Verordnung zur Ausweitung von KMU-Erleichterungen (Verfahren 2025/0130(COD), PE-CONS 49/26) wurde am 24.11.2026 vom Parlament und am 11.12.2026 vom Rat angenommen und am 16.12.2026 unterzeichnet. Sie tritt am zwanzigsten Tag nach ihrer Veröffentlichung im Amtsblatt in Kraft (Art. 8); bis zum 2026-12-26 war sie dort nicht veröffentlicht (letzte Ausgabe der Reihe L: 23.12.2026). Bis dahin gilt die oben dargestellte Fassung. Nach Art. 1 Nr. 2 lautet Art. 30 Abs. 5 DSGVO künftig im Kern:
- Die Pflichten nach Abs. 1 und 2 gelten nicht für Unternehmen oder Einrichtungen mit weniger als **1000 Beschäftigten** (der Kommissionsvorschlag sah 750 vor).
- Rückausnahme je Verarbeitungstätigkeit: Ein VVT bleibt Pflicht, soweit die spezifische Tätigkeit voraussichtlich ein **hohes Risiko** nach Art. 35 birgt, insbesondere in den Fällen des Art. 35 Abs. 3, und in jedem Fall bei Kerntätigkeiten, die nach Art. 37 Abs. 1 lit. b oder c einen Datenschutzbeauftragten erfordern.
- Behörden und öffentliche Stellen sollen von der Ausnahme nicht profitieren (Erwägungsgründe).

Nummer der Verordnung, Amtsblatt-Fundstelle und Tag des Inkrafttretens: <<VERIFIKATION AUSSTEHEND>> (Stand 2026-12-26; Prüfauftrag: EUR-Lex-Tagesausgaben Reihe L ab 28.12.2026, danach Abschnitt auf geltendes Recht umstellen).

### Zwei Perspektiven

**Verantwortlicher (Art. 30 Abs. 1):**
- (a) Name und Kontaktdaten des Verantwortlichen (+ Vertreter, DSB)
- (b) Zwecke der Verarbeitung
- (c) Kategorien betroffener Personen + Kategorien personenbezogener Daten
- (d) Kategorien von Empfängern (inkl. Drittländer)
- (e) Drittland-Übermittlungen + Garantien
- (f) Vorgesehene Löschfristen (falls möglich)
- (g) Allgemeine Beschreibung der TOM (Art. 32)

**Auftragsverarbeiter (Art. 30 Abs. 2):**
- (a) Name Auftragsverarbeiter + Verantwortliche + ggf. DSB
- (b) Kategorien der Verarbeitung im Auftrag
- (c) Drittland-Übermittlungen
- (d) TOM-Beschreibung

## Template-Struktur (pro Verarbeitungstätigkeit)

```
Nr. / Bezeichnung: [z. B. "Newsletter-Versand"]
Verantwortlicher: [Firmenname, Adresse]
Zweck: [z. B. "Informationsversand an eingewillige Empfaenger"]
Rechtsgrundlage: [z. B. Art. 6 Abs. 1 lit. a DSGVO]
Kategorien Betroffener: [z. B. Newsletter-Abonnenten]
Datenkategorien: [E-Mail, Vorname, Anmelde-IP, Anmeldezeitpunkt]
Empfaenger: [Mail-Dienstleister Postmark (DPF)]
Drittland: [USA via DPF]
Garantien: [DPF-Zertifizierung + SCCs als Fallback]
Loeschfristen: [3 Monate nach Abmeldung, Beweis-Archiv 3 Jahre]
TOM: [TLS, 2FA, Rollen-/Rechte-Konzept]
Sub-Auftragsverarbeiter: [AWS via Postmark]
DSFA durchgefuehrt: [Nein — geringes Risiko]
Quelle der Daten: [Aktive Anmeldung via Double-Opt-In]
```

### Typische VVT-Einträge für Tech-Unternehmen

1. Bewerbermanagement
2. Mitarbeiterverwaltung (HR)
3. Lohnabrechnung
4. Kundenverwaltung (CRM)
5. Vertragsabwicklung
6. Rechnungsstellung / Buchhaltung
7. Website-Hosting / Logs
8. Kontaktformular
9. Newsletter-Versand
10. Web-Analytics
11. Marketing-Kampagnen
12. Social-Media-Auftritte
13. Videoüberwachung (falls vorhanden)
14. Support-Ticketing
15. Besucher-Management (Empfang)

## Typische Fallstricke in Codebases

- **VVT ist Word-Dokument ohne Versionierung:** Datenquellen ändern sich ständig; Pflege muss organisiert sein.
- **Neues Feature / neuer Service ohne VVT-Update:** Gängiger DevOps-Gap. Lösung: VVT-Update in Definition-of-Done für Features mit PII.
- **Drittanbieter-Liste nicht synchron mit AVV-Ordner:** VVT nennt Dienst X, aber kein AVV vorhanden — oder umgekehrt.
- **Löschfristen nur vage („solange erforderlich"):** konkrete Trigger benennen (z. B. „Buchungsbelege 8 Jahre ab Schluss des Kalenderjahrs gemäß § 147 Abs. 3, 4 AO"; § 147 AO kennt keine Drei-Jahres-Frist).
- **Fehlende Mitarbeiter-Verarbeitung:** Fokus auf Kundendaten, aber HR wird übersehen.
- **Keine Zuordnung zu Datenbank-Tabellen / API-Endpoints:** VVT lebt losgelöst vom tatsächlichen Code. Empfehlung: technische Referenzen (z. B. DB-Schema, Tabelle `users`, Spalten `email`, `name`) im VVT ergänzen.

## Relevanz für Codebase-Typen

- **Next.js SaaS:** VVT-Tabelle pro Feature (Auth, Onboarding, Billing, Support). Als Markdown/YAML in Repo pflegbar.
- **Landingpage:** Kleineres VVT (5–10 Einträge), kann im Excel/Notion liegen.
- **n8n:** Jeder Workflow, der personenbezogene Daten verarbeitet, = ein VVT-Eintrag. `name`, `description`, `tags`-Felder für Dokumentation nutzen.
- **E-Commerce:** Häufig 20+ Einträge (Shop-Stack mit Payment, Versand, Fraud, Reviews, Analytics).
- **Content/Blog:** VVT überschaubar (Hosting, Kommentare, Analytics, Newsletter).

## Tools zur VVT-Führung

**Open Source / kostenlos:**
- Muster-Verzeichnisse der Aufsicht (z. B. BayLDA, branchenbezogene PDF-Muster: https://www.lda.bayern.de/de/muster.html) als Vorlage für eigene CSV/Excel-Tabellen
- Markdown-Tabellen im Git-Repo (empfehlenswert für Dev-Teams — versioniert!)
- Obsidian + Datenbank-Plugin
- OneTrust Community Edition

**Kommerziell:**
- OneTrust, TrustArc, DataGuard
- Proliance GmbH, Caralegal, Ecomply
- audatis Manager, Activemind

## Behörden-Hinweise

- **DSK Kurzpapier Nr. 1** — Verzeichnis von Verarbeitungstätigkeiten
- **BayLDA Muster-VVT** (Excel-Download)
- **LfDI BW Praxisleitfaden zum VVT**
- **Art.-29-Gruppe WP 248** (noch bezugsrelevant für Risikobewertung)

## Zitierbare Urteile

- **LG Mainz 3 O 12/20, 12.11.2021** — Schadensersatz 5.000 EUR wegen rechtswidriger
  SCHUFA-Meldung (Art. 82 DSGVO). _Korrektur: Frueherer Eintrag verwies faelschlich auf
  einen 1,24-Mio.-Bussgeld-Fall fuer VVT-Maengel; das Aktenzeichen 3 O 12/20 ist tatsaechlich
  ein Schufa-Schadensersatz-Fall, nicht VVT-spezifisch._
- **OVG Lueneburg 11 LA 104/22, 19.03.2024** — VVT-Einsicht durch Aufsichtsbehoerde rechtmaessig <<VERIFIKATION AUSSTEHEND>>

## Siehe auch

- [[gesetze/dsgvo]]
- [[themen/avv-muster]]
- [[themen/tom]]
- [[themen/dsfa]]

## Aenderungsvermerk 2026-11-14

- Marker-Variante am OVG-Lueneburg-Eintrag auf die vereinheitlichte Form
  des Verifikationsmarkers gebracht.
- Digital-Omnibus-Hinweis: Die Kommission hat am 21.05.2025 (COM(2025) 501)
  vorgeschlagen, die Ausnahme in Art. 30 Abs. 5 DSGVO auf Unternehmen mit
  weniger als 750 Beschaeftigten auszudehnen; nur bei hohem Risiko bleibt die
  Pflicht. Status
  2026-11-14: **nur Kommissionsvorschlag**, noch nicht verkuendet. Bis zur
  Verkuendung bleibt Art. 30 Abs. 5 DSGVO mit der bestehenden
  250-Mitarbeiter-Schwelle und den kumulativen Zusatzkriterien verbindlich.
- EuGH C-21/23 (Lindenapotheke, 04.10.2024) in [[datenschutzerklaerung]]
  ergaenzt. Mitbewerber koennen DSGVO-Verstoesse grundsaetzlich
  lauterkeitsrechtlich verfolgen (EuGH C-21/23, Tenor 1; BGH I ZR 223/19).
  Ob Art. 30 DSGVO (internes Verzeichnis) eine Marktverhaltensregel ist, ist
  nicht geklaert; das Abmahnrisiko gilt als gering.
- Stand/verifiziert-am auf 2026-11-14 vereinheitlicht.
- 2026-11-15: Korrekturen aus doppelter unabhaengiger Pruefung (Runde 1):
  Art. 30 Abs. 5 mit vier Voraussetzungen (Zaehlfehler korrigiert);
  Loeschfrist-Beispiel auf § 147 Abs. 3, 4 AO umgestellt; Omnibus-Vorschlag
  zu Art. 30 Abs. 5 richtig datiert (COM(2025) 501 vom 21.05.2025);
  BayLDA-Muster als PDF-Vorlagen bezeichnet; nicht belegter Verweis auf den
  BayLDA-Taetigkeitsbericht 2022 gestrichen.
- 2026-11-15: Korrekturen aus doppelter unabhängiger Prüfung (Runde 2):
  Abmahnrisiko zu C-21/23 im Vermerk vom 2026-11-14 nach dem Tenor
  praezisiert (Art. 30 DSGVO als Marktverhaltensregel ungeklaert).
- 2026-12-25: Beschlossene Neufassung des Art. 30 Abs. 5 DSGVO ergaenzt
  (PE-CONS 49/26, deutsche Fassung; Verfahrensdaten laut Legislative
  Observatory des Parlaments; EUR-Lex-Tagesausgaben Reihe L vom 17. bis
  23.12.2026, letzte abrufbare Ausgabe, ohne Treffer). Der Hinweis "nur Kommissionsvorschlag" im Vermerk vom
  2026-11-14 ist damit ueberholt.
- **2026-12-26**: Veroeffentlichungsstand erneut geprueft: EUR-Lex-Tagesausgaben
  Reihe L vom 16. bis 23.12.2026 ohne Treffer; Legislative Observatory meldet
  "awaiting publication in Official Journal".
