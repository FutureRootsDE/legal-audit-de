---
aktualisiert: 2026-12-26
gilt-fuer: API-only-Dienste, Backends ohne eigene Oberflaeche, Webhook-Dienste, Entwicklerportale (REST, GraphQL, gRPC)
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
quellen-sekundaer:
  - https://www.gesetze-im-internet.de/bgb/__310.html
  - https://www.gesetze-im-internet.de/bsig_2025/__28.html
  - https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32023R2854
verifiziert-am: 2026-12-25
geltungsbereich: [DE, EU]
---

> **Haftungsausschluss: Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) erstellt. Es ist
> **keine Rechtsberatung** im Sinne des § 2 RDG. Eine Pruefung durch einen
> zugelassenen Rechtsanwalt ist zwingend, bevor eine API produktiv angeboten wird.
>
> **Stand:** 2026-12-26

# Audit-Checkliste: API / Backend ohne eigene Oberflaeche

## Kurz-Ueberblick

Eine API hat keinen Cookie-Banner und keinen Checkout, verarbeitet aber oft die sensibelsten Daten. Die Pruefung verschiebt sich von Pflichttexten zu **Rollen, Vertraegen, Datenfluessen und Sicherheit**. Haeufigster Fehler: Der Anbieter behandelt sich pauschal als Auftragsverarbeiter, nutzt Payloads aber fuer eigene Zwecke (Analyse, Modelltraining, Betrugserkennung).

Hat das Produkt zusaetzlich ein Dashboard oder Self-Service-Checkout, gilt auch [[checklisten/audit-saas]].

### Kurz-Scope

- [ ] Kunden nur Unternehmer (§ 14 BGB) oder auch Verbraucher? Wie wird das bei der Registrierung sichergestellt?
- [ ] Welche personenbezogenen Daten **Dritter** (Endkunden der API-Kunden) laufen durch?
- [ ] Synchron durchgereicht, gespeichert oder angereichert?
- [ ] KI-Endpunkte?
- [ ] Speichert der Dienst Inhalte im Auftrag der Nutzer? Dann Hosting-Pflichten nach [[gesetze/dsa]] pruefen

### Fundstellen im Code

| Stelle | Prueffrage |
|--------|------------|
| OpenAPI-/GraphQL-Schema | PII-Felder, `additionalProperties`, ueberbreite Responses |
| Logging-Middleware, APM, Tracing | Request-/Response-Body, `Authorization`-Header, Query-Strings |
| Webhook-Versand, Retry-Queue, Dead-Letter-Queue | gespeicherte Payloads, Signatur, Aufbewahrung |
| Auth-Middleware, Key-Tabelle | Hashing, Scopes, Rotation, Mandantentrennung |
| Terraform/Helm/Compose | Region, Subprozessoren, Verschluesselung |

## Pass 1: Rollenklaerung und AVV

- [ ] Rolle **je Verarbeitung** bestimmt (Art. 4 Nr. 7, 8 DSGVO):

| Verarbeitung | Typische Rolle des API-Anbieters |
|--------------|----------------------------------|
| Verarbeitung der Payload nach Weisung des Kunden | Auftragsverarbeiter |
| Kunden-, Abrechnungs- und Ansprechpartnerdaten | Verantwortlicher |
| Nutzung von Payloads fuer Produktverbesserung, Training, eigene Statistik | Verantwortlicher; eigene Rechtsgrundlage noetig |
| Gemeinsame Festlegung von Zwecken und Mitteln | gemeinsam Verantwortliche (Art. 26 DSGVO) |

- [ ] Wer als Auftragsverarbeiter Zwecke und Mittel selbst bestimmt, gilt insoweit als **Verantwortlicher** (Art. 28 Abs. 10 DSGVO)
- [ ] **Eigenes AVV-Muster** fuer Kunden vorhanden, mit allen Inhalten nach Art. 28 Abs. 3 DSGVO, elektronisch abschliessbar (Abs. 9), im Onboarding **vor** dem ersten produktiven API-Key
- [ ] Beschreibung von Datenarten und Betroffenenkategorien im AVV passt zum API-Schema
- [ ] Verzeichnis als Auftragsverarbeiter nach Art. 30 Abs. 2 DSGVO, zusaetzlich zum eigenen nach Abs. 1
- [ ] Verbotene Datenarten (z. B. Gesundheitsdaten) vertraglich und technisch ausgeschlossen, wenn das Schutzniveau dafuer nicht ausgelegt ist
- [ ] Siehe [[themen/avv-muster]], [[themen/verarbeitungsverzeichnis]]

## Pass 2: Datenminimierung in Payloads, URLs und Logs

- [ ] Responses liefern nur erforderliche Felder (Art. 5 Abs. 1 lit. c, Art. 25 DSGVO); keine vollstaendigen DB-Objekte serialisiert
- [ ] Keine PII oder Tokens in URL-Pfaden und Query-Strings (landen in Proxy- und CDN-Logs)
- [ ] Bodies standardmaessig **nicht** geloggt; Redaction fuer `Authorization`, `Cookie`, `email`, `name`, `iban`
- [ ] Fehlermeldungen und Traces ohne Payload-Auszuege; Error-Tracking mit PII-Scrubbing
- [ ] Webhooks nach Moeglichkeit mit ID statt Volldaten; Empfaenger ruft Details authentifiziert ab
- [ ] Sandbox und Dokumentation nur mit synthetischen Beispieldaten
- [ ] IP-Adressen der Aufrufer als moeglicherweise personenbezogen behandelt, Zweck und Speicherdauer festgelegt

## Pass 3: Aufbewahrung und Loeschung

- [ ] Speicherdauer je Speicherort festgelegt und begruendet (Art. 5 Abs. 1 lit. e DSGVO): Datenbank, Logs, Queues, Caches, Idempotency-Store, Backups, Objektspeicher
- [ ] Vertragsende: Loeschung **oder Rueckgabe nach Wahl des Kunden** (Art. 28 Abs. 3 lit. g DSGVO), technisch umgesetzt und protokolliert
- [ ] TTL oder Loesch-Job mit Fehler-Alarm, auch fuer Dead-Letter-Queues
- [ ] Eigene Rechnungsdaten nach gesetzlichen Aufbewahrungsfristen, getrennt von Payload-Daten; siehe Pass 8 in [[checklisten/audit-saas]]

## Pass 4: Betroffenenrechte ueber die API

Der API-Anbieter **unterstuetzt** den Kunden als Auftragsverarbeiter mit geeigneten Massnahmen bei Betroffenenantraegen (Art. 28 Abs. 3 lit. e DSGVO); der Verantwortliche muss innerhalb eines Monats reagieren (Art. 12 Abs. 3).

- [ ] Such- und Export-Endpunkt nach Endkunden-Kennung (Art. 15); strukturiertes, gaengiges, maschinenlesbares Format (Art. 20)
- [ ] Berichtigungs- und Loesch-Endpunkt (Art. 16, 17), der auch Caches, Suchindizes, abgeleitete Daten und Subprozessoren erreicht
- [ ] Verarbeitung laesst sich je Datensatz einschraenken (Art. 18)
- [ ] Empfaenger ueber Berichtigung, Loeschung und Einschraenkung informiert, soweit nicht unmoeglich oder unverhaeltnismaessig (Art. 19), z. B. per Webhook-Ereignis
- [ ] Direkt eingehende Antraege von Endkunden werden an den Verantwortlichen weitergeleitet (Prozess im AVV)
- [ ] Automatisierte Entscheidungen (Scoring, Ablehnung) auf Art. 22 DSGVO geprueft

## Pass 5: Drittland und Subprozessoren

- [ ] Aktuelle Subprozessoren-Liste veroeffentlicht oder im AVV; gleiche Datenschutzpflichten weitergegeben (Art. 28 Abs. 4 DSGVO)
- [ ] Bei allgemeiner Genehmigung: Vorabinformation ueber Aenderungen mit **Einspruchsmoeglichkeit** (Art. 28 Abs. 2 DSGVO); Verteiler oder Feed vorhanden
- [ ] Region je Dienst dokumentiert, einschliesslich CDN, Logging, Support-Zugriff und KI-Anbieter
- [ ] Drittlandtransfer: Angemessenheitsbeschluss bzw. DPF-Eintrag am Audittag geprueft, sonst SCC im passenden Modul mit Transferpruefung (Klausel 14); Anbieter als Auftragsverarbeiter mit Unterauftragsverarbeiter: Modul 3
- [ ] API-Kunden ausserhalb des EWR: auch die **Rueckuebermittlung** an den Kunden als Transfer geprueft (Modul 4)
- [ ] Siehe [[themen/drittland-transfer]], [[urteile/eugh-schrems-ii]]

## Pass 6: Technische und organisatorische Massnahmen

Massstab ist ein dem Risiko angemessenes Schutzniveau (Art. 32 DSGVO, trifft auch den Auftragsverarbeiter). Anbieter digitaler Dienste sichern ihre Systeme ausserdem nach § 19 Abs. 4 TDDDG gegen unerlaubten Zugriff und Stoerungen.

- [ ] **Authentifizierung:** kein Endpunkt mit personenbezogenen Daten ohne Authentifizierung; kurzlebige Tokens oder signierte Requests; MFA fuer Portal und Admin
- [ ] **Autorisierung auf Objektebene:** Mandant und Eigentuemer bei jedem Zugriff serverseitig geprueft, keine blosse ID-Kenntnis (IDOR/BOLA)
- [ ] **API-Schluessel:** nur gehasht gespeichert, einmalige Anzeige, Scopes, Ablauf, Rotation ohne Ausfall, sofortiger Widerruf, Leak-Erkennung
- [ ] **Rate-Limits** und Quoten je Schluessel; Schutz gegen Enumeration und Massenabruf (vgl. [[urteile/bgh-vi-zr-10-24-kontrollverlust]] zum Scraping)
- [ ] **Verschluesselung:** TLS fuer jeden Transport einschliesslich Webhooks, Verschluesselung ruhender Daten, Schluesselverwaltung getrennt von den Daten
- [ ] **Webhooks:** Signatur mit Zeitstempel, Replay-Schutz, SSRF-Schutz bei Ziel-URLs
- [ ] **Eingabevalidierung** gegen das Schema, Groessenlimits
- [ ] **Audit-Log** fuer Admin- und Support-Zugriffe
- [ ] Regelmaessige Wirksamkeitspruefung dokumentiert (Art. 32 Abs. 1 lit. d), Restore getestet
- [ ] Siehe [[themen/tom]]

## Pass 7: Meldewege bei Datenpannen und Vorfaellen

- [ ] Als Auftragsverarbeiter: Meldung an den Kunden **unverzueglich** nach Bekanntwerden (Art. 33 Abs. 2 DSGVO); Kontaktadresse je Kunde hinterlegt, Vorlage vorhanden
- [ ] Als Verantwortlicher: Meldung an die Aufsichtsbehoerde unverzueglich, moeglichst binnen 72 Stunden (Art. 33 Abs. 1); Benachrichtigung Betroffener bei hohem Risiko (Art. 34)
- [ ] Betroffene Kunden und Datensaetze lassen sich aus Logs bestimmen, ohne dass Bodies geloggt werden
- [ ] Vertragliche Meldefristen gegenueber Kunden tatsaechlich einhaltbar
- [ ] **NIS2/BSIG:** Einordnung geprueft, insbesondere als Anbieter von Cloud-Computing-Diensten (Anlage 1 Nr. 6.1.4 BSIG). Wichtige Einrichtung ab 50 Mitarbeitern oder Jahresumsatz **und** Jahresbilanzsumme jeweils ueber 10 Mio. EUR (§ 28 Abs. 2 Nr. 3 BSIG)
  - Risikomanagementmassnahmen (§ 30), Registrierung (§ 33)
  - Erhebliche Sicherheitsvorfaelle: 24 Stunden Erstmeldung, 72 Stunden Meldung, Abschlussmeldung spaetestens einen Monat danach (§ 32 Abs. 1)
- [ ] Siehe [[themen/meldepflicht-datenpanne]], [[gesetze/nis2-bsig]]

## Pass 8: API-Nutzungsbedingungen (B2B)

- [ ] Beschraenkung auf Unternehmer klar geregelt und bei der Registrierung abgefragt; koennen Verbraucher tatsaechlich abschliessen, gelten Verbraucherpflichten (§§ 312j, 312k, 356a BGB), siehe [[themen/button-loesung]]
- [ ] **AGB-Kontrolle auch im B2B:** § 305 Abs. 2 und 3, § 308 Nr. 1, 2 bis 9 und § 309 BGB gelten nicht unmittelbar, § 307 Abs. 1 und 2 BGB aber schon, auch soweit er zur Unwirksamkeit dort genannter Klauseln fuehrt (§ 310 Abs. 1 BGB)
- [ ] **Haftung:** keine Klausel "Haftung ausgeschlossen" oder "as is" ohne Ausnahmen. Haftung wegen Vorsatzes kann nicht im Voraus erlassen werden (§ 276 Abs. 3 BGB); Ausschluesse bei Koerperschaeden, grobem Verschulden und wesentlichen Vertragspflichten sind an § 307 BGB zu messen
- [ ] **Produkthaftung:** Software ist Produkt (§ 2 Abs. 1 Nr. 3 ProdHaftG, in Kraft seit 09.12.2026; Altprodukte § 23); ausgenommen ist freie und Open-Source-Software, die ausserhalb einer Geschaeftstaetigkeit entwickelt oder bereitgestellt wird. Ein digitaler Dienst, ohne den ein Produkt Funktionen nicht ausfuehren kann, ist "verbundener Dienst" und damit Komponente (§ 4 Abs. 2). Haftung gegenueber Geschaedigten nicht zu deren Nachteil abdingbar (§ 18)
- [ ] **SLA:** Verfuegbarkeit mit Messpunkt, Zeitraum, Wartungsfenster und Rechtsfolge klar definiert (Transparenzgebot, § 307 Abs. 1 Satz 2 BGB); oeffentliche Statusangaben stimmen
- [ ] **Aenderungen und Abkuendigung:** Versionierung, Vorlauf und Sunset-Verfahren; einseitige Aenderungsvorbehalte und fingierte Zustimmung an § 307 BGB messen
- [ ] **Sperrung** von Schluesseln: Gruende, Verhaeltnismaessigkeit, Information des Kunden
- [ ] **Nutzungsrechte** an Eingaben, Ausgaben und abgeleiteten Daten geregelt; Widerspruch zum AVV vermieden
- [ ] Lizenzbedingungen fuer bereitgestellte SDKs (Open Source) genannt
- [ ] **Data Act (VO (EU) 2023/2854):**
  - Ist die API Teil eines Datenverarbeitungsdienstes (Art. 2 Nr. 8), gelten die Wechselpflichten des Kapitels VI seit 12.09.2025. Reine Fachschnittstellen ohne skalierbaren Pool von Rechenressourcen im Einzelfall einordnen
  - Wechselentgelte ab 12.01.2027 verboten, bis dahin nur ermaessigt (Art. 29)
  - Einseitig auferlegte missbraeuchliche Klauseln zu Datenzugang, Datennutzung und Haftung bei datenbezogenen Pflichten sind nicht bindend (Art. 13), fuer nach dem 12.09.2025 geschlossene Vertraege; bestimmte Altvertraege ab 12.09.2027 (Art. 50)
- [ ] Vermittelt die API Haendler an Verbraucher (Marktplatz-API)? Dann [[gesetze/p2b-vo]]
- [ ] Siehe [[themen/agb-muster]], [[gesetze/bgb-agb]]

## Pass 9: Entwicklerportal und Preisangaben

- [ ] **Impressum** (§ 5 DDG) auf Portal, Dokumentation und Statusseite unmittelbar erreichbar, siehe [[themen/impressum]]
- [ ] **Datenschutzerklaerung** fuer Portalnutzer (Registrierung, Logs, Support), getrennt vom AVV fuer Payload-Daten
- [ ] Analytics, Chat-Widget und eingebettete Schriften in der Dokumentation nur nach § 25 TDDDG, siehe [[themen/cookie-consent]]
- [ ] **Preise:** Die PAngV gilt gegenueber Verbrauchern (§ 1 Abs. 1 PAngV). Richtet sich das Angebot auch an sie, ist der Gesamtpreis anzugeben (§ 3 Abs. 1). Bei reinem B2B duerfen Nettopreise nicht irrefuehren (§ 5 UWG): Umsatzsteuerhinweis, Abrechnungseinheit, Overage, Mindestabnahme und automatische Tarifwechsel klar benennen
- [ ] "Kostenlos"-Tarif: Grenzen und Folge der Ueberschreitung genannt
- [ ] Siehe [[themen/preisangaben]], [[gesetze/pangv]]

## Pass 10: KI-Endpunkte (KI-VO)

- [ ] **Rolle geklaert:** Wer ein Drittmodell in ein eigenes KI-System einbaut und unter eigenem Namen anbietet, ist Anbieter dieses Systems (Art. 3 Nr. 3), nicht nur Betreiber, siehe [[gesetze/ai-act]]
- [ ] **Synthetische Audio-, Bild-, Video- oder Textausgaben:** Anbieter stellt maschinenlesbare Kennzeichnung sicher (Art. 50 Abs. 2, anwendbar seit 02.08.2026; Uebergangsfrist fuer aeltere Systeme am 02.12.2026 abgelaufen, Art. 111 Abs. 4)
- [ ] Kennzeichnung bleibt in Bild-/Audio-Pipeline erhalten (kein Metadaten-Stripping) und ist dokumentiert
- [ ] Ist das System fuer direkte Interaktion mit Personen bestimmt: Hinweis nach Art. 50 Abs. 1 im Produkt vorgesehen und in der Integrationsdokumentation verlangt
- [ ] Verbotene Praktiken (Art. 5) und Hochrisiko-Zwecke in den Nutzungsbedingungen geregelt
- [ ] Massnahmen zur KI-Kompetenz des Personals (Art. 4)
- [ ] Prompts und Ausgaben: Speicherung, Trainingsnutzung und Drittland beim Modellanbieter geprueft und im AVV abgebildet
- [ ] Siehe [[themen/ki-transparenz]]

## Typische Findings

### CRIT

- Endpunkt mit personenbezogenen Daten ohne Authentifizierung oder mit fehlender Objektpruefung (Art. 32 DSGVO)
- Kein AVV mit Kunden oder aktiven Subprozessoren trotz Auftragsverarbeitung (Art. 28 Abs. 3 DSGVO)
- Payloads mit besonderen Kategorien im Klartext in Logs
- Nutzung von Kundendaten zum Modelltraining ohne Weisung und eigene Rechtsgrundlage

### HIGH

- API-Schluessel im Klartext gespeichert oder nicht widerrufbar
- Neue Subprozessoren ohne Vorabinformation der Kunden
- Keine Loeschung bei Vertragsende; unbegrenzte Dead-Letter-Queue mit PII
- Pauschaler Haftungsausschluss in den Nutzungsbedingungen
- Kein Prozess zur Meldung von Datenpannen an Kunden
- KI-Ausgaben ohne Kennzeichnung oder Integrationshinweis (Art. 50 Abs. 1, 2 KI-VO; Geldbusse nach Art. 99 Abs. 4 Buchst. g)

### MED

- Verzeichnis nach Art. 30 Abs. 2 DSGVO fehlt
- Kein Export- oder Loesch-Endpunkt, Unterstuetzung nur per Support-Ticket
- Impressum fehlt auf Subdomain der Dokumentation (bei vollstaendigem Fehlen im Angebot CRIT)

### LOW

- Beispiele in der Dokumentation mit realistisch wirkenden Personendaten
- Subprozessoren-Liste ohne Aenderungsdatum

## Siehe auch

- [[gesetze/dsgvo]]
- [[gesetze/tdddg]]
- [[gesetze/nis2-bsig]]
- [[gesetze/bgb-agb]]
- [[gesetze/ai-act]]
- [[gesetze/pangv]]
- [[gesetze/p2b-vo]]
- [[themen/avv-muster]]
- [[themen/tom]]
- [[themen/drittland-transfer]]
- [[themen/meldepflicht-datenpanne]]
- [[themen/verarbeitungsverzeichnis]]
- [[themen/agb-muster]]
- [[themen/preisangaben]]
- [[themen/ki-transparenz]]
- [[checklisten/audit-saas]]
- [[checklisten/audit-n8n]]
- [[checklisten/audit-mobile-app]]

## Aenderungsvermerk

- **2026-12-26**: Open-Source-Ausnahme (§ 2 Abs. 1 Nr. 3 ProdHaftG) ergaenzt; fehlende KI-Kennzeichnung auf HIGH angehoben.
