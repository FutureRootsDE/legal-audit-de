---
aktualisiert: 2026-12-26
quelle-primaer: https://eur-lex.europa.eu/eli/reg/2024/2847/oj
quellen-sekundaer:
  - https://eur-lex.europa.eu/eli/reg/2024/2847/corrigendum/2025-07-02/oj
  - https://eur-lex.europa.eu/eli/reg/2024/2847/corrigendum/2025-10-17/oj
  - https://eur-lex.europa.eu/eli/reg/2024/2847/corrigendum/2026-08-06/oj
  - https://eur-lex.europa.eu/eli/reg/2025/327/oj
  - https://eur-lex.europa.eu/eli/reg_del/2025/1535/oj
  - https://eur-lex.europa.eu/eli/reg_del/2026/881/oj
  - https://eur-lex.europa.eu/eli/C/2026/6013/oj
  - https://eur-lex.europa.eu/eli/reg_impl/2025/2392/oj
  - https://www.recht.bund.de/bgbl/1/2026/355/VO.html
  - https://www.gesetze-im-internet.de/bsig_2025/__3.html
  - https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
  - https://www.bsi.bund.de/dok/TR-03183
verifiziert-am: 2026-12-25
geltungsbereich: [DE, EU]
eli: http://data.europa.eu/eli/reg/2024/2847/oj
---

> **Haftungsausschluss: Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) auf Basis oeffentlicher
> Rechtsquellen erstellt. Es ist **ausdruecklich keine Rechtsberatung** im Sinne
> des § 2 RDG. Eine Pruefung durch einen zugelassenen Rechtsanwalt ist zwingend
> erforderlich, bevor Inhalte produktiv eingesetzt werden.
>
> **Stand:** 2026-12-26

# Cyber Resilience Act (CRA, Cyberresilienz-Verordnung): VO (EU) 2024/2847

## Kurz-Ueberblick

Die Verordnung (EU) 2024/2847 vom 23.10.2024 (ABl. L, 2024/2847, 20.11.2024) stellt EU-weit einheitliche Cybersicherheitsanforderungen an **Produkte mit digitalen Elementen**, also an Hardware und Software, die auf dem Unionsmarkt bereitgestellt wird. Sie knuepft am **Produkt** an, nicht an Branche oder Groesse des Unternehmens (Unterschied zu NIS-2).

**Was gilt am 2026-12-25?** Die **Meldepflichten der Hersteller** nach Art. 14 gelten seit dem 11.09.2026, auch fuer Bestandsprodukte. Die uebrigen Hersteller-, Einfuehrer- und Haendlerpflichten (sichere Standardkonfiguration, SBOM, Supportzeitraum, CE-Kennzeichnung) gelten **erst ab dem 11.12.2027**.

Reines SaaS, das nur im Browser genutzt wird, ist nach den Leitlinien der Kommission fuer sich genommen **kein** Produkt mit digitalen Elementen. Eine App, ein Desktop-Client, ein Plugin oder eine selbst gehostete Software kann es sein, und das zugehoerige Backend wird dann als "Datenfernverarbeitung" miterfasst.

## Anwendungsdaten (Art. 71 Abs. 2, Art. 69)

| Datum | Was | Status am 2026-12-25 |
|-------|-----|----------------------|
| 11.06.2026 | Kapitel IV (Art. 35 bis 51): Notifizierung von Konformitaetsbewertungsstellen | gilt |
| 11.09.2026 | Art. 14: Meldepflichten der Hersteller | **gilt** |
| 11.12.2027 | alle uebrigen Vorschriften, darunter Art. 13, Anhang I, Konformitaetsbewertung, Pflichten der Einfuehrer und Haendler, Sanktionen (Art. 64) | **gilt noch nicht** |

- **Bestandsprodukte** (vor dem 11.12.2027 in Verkehr gebracht) unterliegen den Anforderungen nur, wenn sie danach **wesentlich geaendert** werden (Art. 69 Abs. 2). **Ausnahme:** Art. 14 gilt fuer alle erfassten Produkte, auch fuer aeltere (Art. 69 Abs. 3).
- **Open-Source-Verwalter (Stewards):** Die Kommission geht davon aus, dass deren Meldepflichten aus Art. 24 Abs. 3 erst ab dem 11.12.2027 gelten (Kommissionsseite "Reporting obligations").

## Schluesselparagraphen / Kernaussagen

### Anwendungsbereich (Art. 2, Art. 3)

- Erfasst sind auf dem Markt bereitgestellte Produkte, deren bestimmungsgemaesser Zweck oder vernuenftigerweise vorhersehbare Verwendung eine direkte oder indirekte **Datenverbindung** mit einem Geraet oder Netz einschliesst (Art. 2 Abs. 1).
- **Produkt mit digitalen Elementen** (Art. 3 Nr. 1): "ein Software- oder Hardwareprodukt und dessen Datenfernverarbeitungsloesungen, einschliesslich Software- oder Hardwarekomponenten, die getrennt in den Verkehr gebracht werden".
- **Bereitstellung auf dem Markt** (Art. 3 Nr. 22): entgeltliche oder unentgeltliche Abgabe **im Rahmen einer Geschaeftstaetigkeit**. Kostenlos heisst also nicht ausgenommen. Eine Geschaeftstaetigkeit kann auch vorliegen, wenn die Nutzung von der Verarbeitung personenbezogener Daten zu anderen Zwecken als Sicherheit, Kompatibilitaet oder Interoperabilitaet abhaengt (Erwaegungsgrund 15).
- **Ausgenommen** sind unter anderem Produkte, auf die die Verordnungen (EU) 2017/745 (Medizinprodukte), 2017/746 (In-vitro-Diagnostika) oder 2019/2144 (Kfz-Typgenehmigung) anwendbar sind (Art. 2 Abs. 2). Ferner nimmt die Delegierte Verordnung (EU) 2025/1535 (ABl. L vom 29.10.2025) Produkte im Anwendungsbereich der VO (EU) Nr. 168/2013 aus (zwei-, drei- und vierraedrige Fahrzeuge der Klasse L). Fahrzeuge der Klasse L1e, die fuer den Pedalantrieb ausgelegt sind (Art. 3 Nr. 94 Buchst. b VO (EU) Nr. 168/2013), bleiben erfasst.

### Abgrenzung: SaaS, Website und Datenfernverarbeitung

**Datenfernverarbeitung** (Art. 3 Nr. 2) ist eine entfernt stattfindende Datenverarbeitung, fuer die eine Software **vom Hersteller selbst oder unter dessen Verantwortung** konzipiert und entwickelt wird und **ohne die das Produkt eine seiner Funktionen nicht erfuellen koennte**. Beide Merkmale muessen vorliegen.

| Konstellation | Einordnung | Beleg |
|---------------|------------|-------|
| Webanwendung oder PWA, ausschliesslich ueber den Browser genutzt | in der Regel kein Produkt; Ausnahme: sie unterstuetzt die Funktion eines Produkts | Leitlinien C/2026/6013, Rn. 21, Beispiel 5 |
| Reine Informations-Website | nicht erfasst | Leitlinien, Beispiel 6; Erwaegungsgrund 12 |
| Lokal installierter Client, Mobile App, Browser-Erweiterung | Produkt mit digitalen Elementen, wenn geschaeftlich bereitgestellt | Leitlinien, Rn. 20 und Beispiel 5 |
| Eigene API oder Datenbank, die eine App braucht | Datenfernverarbeitung, Teil des Produkts | Erwaegungsgrund 11 |
| Login-Portal, das Tokens fuer das Produkt ausstellt | kann Datenfernverarbeitung sein | Leitlinien, Rn. 194 |
| SaaS eines Dritten im eigenen Produkt (zum Beispiel Support-Chat) | keine Datenfernverarbeitung, aber in der Risikobewertung wie eine Drittkomponente zu behandeln | Leitlinien, Abschnitt 8 |

SaaS, PaaS und IaaS koennen stattdessen unter NIS-2 fallen (Erwaegungsgrund 12), siehe [[nis2-bsig]]. Die Leitlinien der Kommission (ABl. C/2026/6013 vom 17.11.2026) sind **nicht rechtsverbindlich**, aber die wichtigste amtliche Auslegungshilfe.

### Freie und quelloffene Software (Art. 3 Nr. 14 und 48, Art. 24)

- Erfasst ist sie nur, wenn sie **im Rahmen einer Geschaeftstaetigkeit** bereitgestellt wird. Vom Hersteller nicht zu Geld gemachte Open-Source-Software gilt nicht als geschaeftlich bereitgestellt (Erwaegungsgrund 18).
- Die blosse Ablage in offenen Archiven, Paketverwaltungen oder Kollaborationsplattformen ist fuer sich keine Bereitstellung auf dem Markt (Erwaegungsgrund 20).
- Bezahlte Edition oder Zugang nur gegen Entgelt: in Verkehr gebracht (Leitlinien, Rn. 57). Freiwillig separat buchbare Beratung oder Schulung zu frei verfuegbarer Software fuehrt dagegen nicht dazu (Leitlinien, Rn. 56).
- **Verwalter quelloffener Software (Steward)**: juristische Person, die nicht Hersteller ist und die Entwicklung bestimmter, fuer kommerzielle Taetigkeiten bestimmter Open-Source-Produkte systematisch und nachhaltig unterstuetzt (Art. 3 Nr. 14). Pflichten: dokumentierte Cybersicherheitsstrategie, Zusammenarbeit mit der Marktueberwachung, abgestufte Meldepflichten (Art. 24). Geldbussen gegen Stewards sind ausgeschlossen (Art. 64 Abs. 10 Buchst. b).
- **Wer Open Source in ein eigenes Produkt einbaut**, bleibt als Hersteller verantwortlich: gebotene Sorgfalt bei Drittkomponenten (Art. 13 Abs. 5) und Meldung gefundener Schwachstellen an die Stelle, die die Komponente herstellt oder wartet (Art. 13 Abs. 6).

### Rollen

- **Hersteller** (Art. 3 Nr. 13): entwickelt oder laesst entwickeln und vermarktet unter eigenem Namen oder eigener Marke, auch unentgeltlich.
- **Einfuehrer** (Art. 3 Nr. 16, Art. 19): bringt Produkte unter Namen oder Marke eines Nicht-EU-Anbieters in der Union in Verkehr. Prueft vorab Konformitaetsbewertung, technische Dokumentation, CE-Kennzeichnung und Herstellerangaben.
- **Haendler** (Art. 3 Nr. 17, Art. 20): prueft vor der Bereitstellung unter anderem CE-Kennzeichnung, Herstellerangaben und Angabe des Supportendes; kein Verkauf bei Anhaltspunkten fuer Nichtkonformitaet.
- **Rollenwechsel:** Wer unter **eigener Marke** in Verkehr bringt (White Label) oder ein Produkt **wesentlich aendert**, gilt als Hersteller (Art. 21, 22; anwendbar ab 11.12.2027).

### Herstellerpflichten (Art. 13, Anhang I): ab 11.12.2027

**Produkteigenschaften (Anhang I Teil I)**, risikobasiert und soweit zutreffend, unter anderem:
- keine bekannten ausnutzbaren Schwachstellen bei Bereitstellung (Nr. 2 Buchst. a)
- **sichere Standardkonfiguration** und Ruecksetzmoeglichkeit (Buchst. b)
- Sicherheitsaktualisierungen, gegebenenfalls automatisch als Standardeinstellung mit Opt-out (Buchst. c)
- Schutz vor unbefugtem Zugriff, Vertraulichkeit, Integritaet (Buchst. d bis f), Datenminimierung (Buchst. g)
- geringe Angriffsflaeche (Buchst. j), sicherheitsrelevante Protokollierung (Buchst. l), sichere Datenloeschung (Buchst. m)

**Schwachstellenbehandlung (Anhang I Teil II)**, unter anderem:
- **Software-Stueckliste (SBOM)** "in einem gaengigen maschinenlesbaren Format, aus der zumindest die obersten Abhaengigkeiten der Produkte hervorgehen" (Nr. 1). Eine Pflicht zur Veroeffentlichung besteht nicht: Sie gehoert in die technische Dokumentation (Anhang VII Nr. 2 Buchst. b); stellt der Hersteller sie Nutzern bereit, ist der Fundort anzugeben (Anhang II Nr. 9).
- unverzuegliche Behebung, Sicherheitsupdates nach Moeglichkeit **getrennt von Funktionsupdates** (Nr. 2)
- regelmaessige Tests (Nr. 3), Veroeffentlichung behobener Schwachstellen (Nr. 4)
- **Strategie fuer die koordinierte Offenlegung** (Nr. 5) und **Kontaktadresse** fuer Meldungen (Nr. 6)
- sichere Verteilung (Nr. 7), Sicherheitsupdates unverzueglich und grundsaetzlich **kostenlos** (Nr. 8)

**Weitere Pflichten:**
- Dokumentierte **Bewertung der Cybersicherheitsrisiken** (Art. 13 Abs. 2 bis 4)
- **Supportzeitraum** entsprechend der voraussichtlichen Nutzungsdauer, **mindestens fuenf Jahre**, bei kuerzerer Nutzungsdauer entsprechend kuerzer (Art. 13 Abs. 8). Das Enddatum (mindestens Monat und Jahr) ist beim Kauf anzugeben (Art. 13 Abs. 19).
- **Zentrale Anlaufstelle** fuer Nutzer, nicht nur automatisiert (Art. 13 Abs. 17)
- Nutzerinformationen nach Anhang II (Art. 13 Abs. 18), technische Dokumentation nach Anhang VII (Art. 31)

### Konformitaet und CE-Kennzeichnung (Art. 28 bis 32): ab 11.12.2027

- **Standardfall:** interne Kontrolle, also Selbstbewertung nach Modul A (Art. 32 Abs. 1).
- **Wichtige Produkte** (Art. 7, Anhang III): Klasse I zum Beispiel Identitaetsmanagementsysteme, Browser, Passwort-Manager, VPN, SIEM, Betriebssysteme. Selbstbewertung nur, soweit harmonisierte Normen, gemeinsame Spezifikationen oder passende Zertifizierungsschemata vollstaendig angewandt werden (Art. 32 Abs. 2). Klasse II zum Beispiel Hypervisoren, Container-Runtimes, Firewalls: grundsaetzlich keine Selbstbewertung (Art. 32 Abs. 3). **Ausnahme fuer freie und quelloffene Software:** Hersteller solcher Produkte der Anhang-III-Kategorien (Klasse I und II) koennen jedes Verfahren nach Abs. 1 nutzen, also auch Modul A, wenn die technische Dokumentation nach Art. 31 beim Inverkehrbringen oeffentlich zugaenglich ist (Art. 32 Abs. 5).
- **Kritische Produkte** (Art. 8, Anhang IV): zum Beispiel Smart-Meter-Gateways und Chipkarten.
- Massgeblich ist die **Kernfunktion** des Produkts. Der Einbau einer wichtigen Komponente macht das Gesamtprodukt nicht automatisch zum wichtigen Produkt (Art. 7 Abs. 1). Technische Beschreibung der Kategorien: Durchfuehrungsverordnung (EU) 2025/2392.
- **Elektronische Patientenaktensysteme (EHR-Systeme):** Art. 104 der VO (EU) 2025/327 (Europaeischer Gesundheitsdatenraum) fasst Art. 13 Abs. 4 und Art. 31 Abs. 3 CRA neu und fuegt Art. 32 Abs. 5a ein: Hersteller weisen die Konformitaet ueber das Verfahren nach Kapitel III jener Verordnung nach. Die VO (EU) 2025/327 gilt im Grundsatz ab 26.03.2027 (Art. 105); aus ihrem Kapitel III gelten jedoch die Art. 25, 26, 27, 47, 48 und 49 fuer EHR-Systeme je nach Datenkategorie erst ab 26.03.2029 oder 26.03.2031, und fuer EHR-Systeme, die nach Art. 26 Abs. 2 in Betrieb genommen werden, gilt das gesamte Kapitel III erst ab 26.03.2031. Die geaenderten CRA-Vorschriften selbst gelten erst ab 11.12.2027.
- Bei Software steht das CE-Zeichen auf der EU-Konformitaetserklaerung oder auf der begleitenden Website (Art. 30 Abs. 1).

### Meldepflichten (Art. 14): gelten seit 11.09.2026

Zu melden sind **aktiv ausgenutzte Schwachstellen** im Produkt (Abs. 1) und **schwerwiegende Sicherheitsvorfaelle** mit Auswirkung auf die Produktsicherheit (Abs. 3, Definition in Abs. 5).

| Stufe | Aktiv ausgenutzte Schwachstelle | Schwerwiegender Vorfall |
|-------|--------------------------------|-------------------------|
| Fruehwarnung | unverzueglich, spaetestens **24 Stunden** ab Kenntnis | ebenso |
| Meldung | spaetestens **72 Stunden** ab Kenntnis | ebenso |
| Abschlussbericht | spaetestens **14 Tage** nach Verfuegbarkeit einer Korrektur- oder Risikominderungsmassnahme | **ein Monat** nach der 72-Stunden-Meldung |

- **Meldeweg:** einheitliche Meldeplattform der ENISA (Single Reporting Platform, Art. 16), seit 11.09.2026 in Betrieb. Adressat ist das koordinierende CSIRT am Ort der Hauptniederlassung (Art. 14 Abs. 7); die ENISA-Liste nennt fuer Deutschland CERT-Bund beim BSI.
- **Weitergabe zwischen den CSIRTs:** Das zuerst befasste CSIRT kann die Verbreitung einer Meldung aus Gruenden der Cybersicherheit aufschieben; Voraussetzungen in der Delegierten Verordnung (EU) 2026/881 (ABl. L vom 20.04.2026). Die Meldefristen des Herstellers aendert das nicht.
- **Nutzer informieren:** betroffene, gegebenenfalls alle Nutzer, samt moeglicher Gegenmassnahmen (Art. 14 Abs. 8).
- **Kein Ende mit dem Support:** Nach den Leitlinien (Rn. 210) gilt die Meldepflicht auch fuer nicht mehr unterstuetzte Produkte.
- **Keine Rueckwirkung:** War die aktive Ausnutzung schon vor dem 11.09.2026 bekannt, entsteht keine Meldepflicht (Leitlinien, Rn. 217).
- **Drittkomponenten:** Meldepflichtig ist auch eine im eigenen Produkt aktiv ausgenutzte Schwachstelle einer fremden Komponente. Ist sie dort nicht ausnutzbar oder nicht ausgenutzt worden, entfaellt die Meldepflicht (Leitlinien, Rn. 218).

### Sanktionen (Art. 64): anwendbar ab 11.12.2027

| Verstoss | Hoechstbetrag |
|----------|---------------|
| Anhang I, Art. 13, Art. 14 (Abs. 2) | 15 Mio. EUR oder 2,5 % des weltweiten Jahresumsatzes |
| unter anderem Art. 18 bis 23, 28, 31, 32 Abs. 1 bis 3 (Abs. 3) | 10 Mio. EUR oder 2 % |
| falsche, unvollstaendige oder irrefuehrende Angaben gegenueber Behoerden und notifizierten Stellen (Abs. 4) | 5 Mio. EUR oder 1 % |

Bei Unternehmen zaehlt jeweils der hoehere Betrag. **Ausnahmen (Abs. 10):** keine Geldbusse gegen Kleinst- und Kleinunternehmen wegen Versaeumung der **24-Stunden-Frist** und keine Geldbusse gegen Stewards. Achtung: Die urspruengliche deutsche Fassung verwies nur auf "Absaetze 3 bis 9"; berichtigt ist "Absaetze 2 bis 9" (ABl. L, 2025/90555, 2.7.2025).

**Berichtigungen der deutschen Fassung:** 2025/90555 (2.7.2025) streicht ausserdem in Art. 13 Abs. 8 die Worte "der erwarteten Produktlebensdauer und": Schwachstellen sind beim Inverkehrbringen und waehrend des Unterstuetzungszeitraums zu behandeln. 2025/90828 (17.10.2025) korrigiert nur eine Nummerierung in Art. 67. 2026/90667 (6.8.2026) betrifft sprachliche Fehler in Art. 7 Abs. 2 Buchst. b, Art. 13 Abs. 15, Art. 17 Abs. 1, Art. 55 Abs. 4 und Anhang VIII.

Art. 14 gilt also schon, waehrend Art. 64 nach Art. 71 Abs. 2 erst ab 11.12.2027 gilt. Auch die Verbandsklagen nach Art. 65 sind erst ab 11.12.2027 vorgesehen. Die Meldepflicht selbst besteht unabhaengig davon bereits.

## Deutsche Durchfuehrung

**Gesetz zur Durchfuehrung der Verordnung (EU) 2024/2847 vom 20.11.2026** (BGBl. 2026 I Nr. 355, ausgegeben am 25.11.2026). Es aendert vor allem das BSI-Gesetz und tritt gestaffelt in Kraft (Art. 4 des Gesetzes):

| Vorschrift | Inhalt | In Kraft |
|------------|--------|----------|
| § 3 Abs. 1 Satz 2 Nr. 30, 31 BSIG | BSI nimmt Aufgaben als Marktueberwachungs- und notifizierende Behoerde wahr | seit 26.11.2026 |
| § 5 Abs. 3 Satz 2 Nr. 6 BSIG | BSI darf gemeldete Schwachstelleninformationen fuer seine CSIRT-Aufgaben nach dem CRA nutzen | seit 26.11.2026 |
| § 66 BSIG (neu) | Notifizierung und Akkreditierung von Konformitaetsbewertungsstellen | seit 26.11.2026 |
| § 65 BSIG (neu) | BSI als zustaendige Marktueberwachungsbehoerde, Beschwerdestelle fuer Verbraucher | 11.12.2027 |
| § 67 BSIG (neu) | Unterstuetzung, insbesondere fuer KMU und Stewards; Reallabor | 11.12.2027 |
| §§ 69, 70 BSIG (neu) | Bussgeldverfahren; BSI als Verwaltungsbehoerde fuer Art. 64 CRA, keine Geldbussen gegen oeffentliche Stellen | 11.12.2027 |

**Zitierfalle:** Die heutigen Bussgeldvorschriften in **§ 65 BSIG** (NIS-2) werden erst am 11.12.2027 zu **§ 68 BSIG**. Bis dahin bleibt § 65 BSIG die richtige Fundstelle fuer NIS-2-Bussgelder. Seit 26.11.2026 gibt es zudem voruebergehend **zwei § 66 BSIG** (Notifizierung sowie Uebergangsregelung, Letztere wird spaeter § 71).

## Verhaeltnis zu anderen Regelwerken

- **NIS-2 / BSIG** ([[nis2-bsig]]): NIS-2 reguliert Einrichtungen und deren Betrieb, der CRA Produkte. Beides kann nebeneinander gelten, mit derzeit getrennten Meldewegen. **Vorhaben, kein geltendes Recht:** Nach dem Digital-Omnibus-Vorschlag COM(2025) 837 und dem Verhandlungsmandat des Rates (Dok. 14756/26, 2025/0360(COD)) soll die Meldung eines schwerwiegenden Vorfalls nach Art. 14 Abs. 3 CRA zugleich als Meldung nach Art. 23 Abs. 4 NIS-2-Richtlinie gelten, wenn sie die dort verlangten Informationen enthaelt. CRA-konforme Produkte sollen die Lieferkettenanforderungen erleichtern (Erwaegungsgrund 24).
- **AI Act** ([[ai-act]]): Hochrisiko-KI-Systeme, die zugleich Produkte mit digitalen Elementen sind, gelten unter den Voraussetzungen des Art. 12 Abs. 1 CRA als konform mit den Cybersicherheitsanforderungen des Art. 15 KI-VO.
- **DSGVO** ([[dsgvo]]): Der CRA gilt unbeschadet der DSGVO (Erwaegungsgrund 32). CRA-Konformitaet ersetzt weder Art. 25 noch Art. 32 DSGVO, und eine CRA-Meldung ersetzt nicht die Meldung nach Art. 33 DSGVO, siehe [[../themen/meldepflicht-datenpanne]].
- **Produkthaftung** ([[produkthaftung]]): Der CRA regelt die Update-Pflicht, das Produkthaftungsrecht die Haftung bei Schaeden (Erwaegungsgrund 31). Ein Verstoss gegen verbindliche Produktsicherheitsanforderungen kann die Fehlervermutung des § 20 Abs. 1 Nr. 2 ProdHaftG ausloesen.

## Typische Fallstricke in Codebases

- **"Wir sind SaaS, der CRA betrifft uns nicht"**, obwohl eine Mobile App, ein Desktop-Client, ein CLI-Tool oder ein Agent ausgeliefert wird
- **"Gilt erst 2027"**: Fuer Art. 14 ist das falsch, auch bei alten Versionen
- **Kein Prozess fuer die 24-Stunden-Fruehwarnung**: niemand bemerkt oder bewertet Hinweise auf aktive Ausnutzung
- **White Label uebersehen**: Marke auf fremder Software kann zum Hersteller machen (Art. 3 Nr. 13, Art. 21)
- **Lockfile mit SBOM verwechselt**: Ein Lockfile ist eine gute Quelle, die Pflicht verlangt ein gaengiges maschinenlesbares SBOM-Format
- **"CRA-konform" verfrueht beworben**: Irrefuehrungsrisiko, siehe [[uwg]]

## Pruefpunkte im Audit

**Schritt 1, Einordnung:** Wird Software an Nutzer ausgeliefert (App-Store-Konfiguration, Electron oder Tauri, Browser-Erweiterung, Docker-Image, npm-Paket, WordPress-Plugin, Firmware)? Geschaeftlich? Unter eigener Marke? Welche eigenen APIs braucht das Produkt?

| Pruefpunkt | Wo suchen | Norm | Pflicht |
|------------|-----------|------|---------|
| Meldeprozess 24 h / 72 h / Abschluss, Zustaendigkeit, Zugang zur Meldeplattform | `docs/`, Runbooks, Incident-Response-Plan | Art. 14 | **jetzt** |
| Nutzerbenachrichtigung bei Vorfaellen | Mail-Templates, In-App-Hinweise, Statusseite | Art. 14 Abs. 8 | **jetzt** |
| SBOM im Build erzeugt | CI-Workflows, Release-Artefakte (CycloneDX, SPDX) | Anhang I Teil II Nr. 1 | ab 11.12.2027 |
| Schwachstellen-Scan der Abhaengigkeiten | Dependabot, Renovate, `npm audit`, Container-Scan | Anhang I Teil I Nr. 2 Buchst. a, Teil II Nr. 1 bis 3 | ab 11.12.2027 |
| Meldekontakt | `SECURITY.md`, `/.well-known/security.txt` | Anhang I Teil II Nr. 6, Anhang II Nr. 2 | ab 11.12.2027 |
| Vulnerability-Disclosure-Policy | `SECURITY.md`, Website | Anhang I Teil II Nr. 5 | ab 11.12.2027 |
| Update-Mechanismus: signiert, automatisch, Opt-out, getrennt von Features | Auto-Updater, Release-Skripte | Anhang I Teil I Nr. 2 Buchst. c, Teil II Nr. 2, 7, 8 | ab 11.12.2027 |
| Default-Konfiguration: keine Standardpasswoerter, Debug aus, kein offenes CORS | `.env.example`, `docker-compose.yml`, Seeds | Anhang I Teil I Nr. 2 Buchst. b, d, j | ab 11.12.2027 |
| Supportende angegeben | Produktseite, Checkout, README | Art. 13 Abs. 19 | ab 11.12.2027 |
| Risikobewertung und technische Dokumentation | `docs/security/`, Threat Model | Art. 13 Abs. 2 bis 4, Art. 31, Anhang VII | ab 11.12.2027 |

Hinweise zur Bewertung:
- `security.txt`, CycloneDX und SPDX sind im CRA **nicht namentlich** vorgeschrieben. Sie sind technische Mittel zur Erfuellung; ihr Fehlen allein ist kein Verstoss, wenn der Zweck anders erreicht wird.
- Fehlende Punkte mit Pflicht "ab 11.12.2027" als **Vorbereitungsbedarf** kennzeichnen, nicht als geltenden Rechtsverstoss. Ein fehlender Meldeprozess bei einem erfassten Produkt ist dagegen ein **aktuelles** Finding.
- Orientierung: Technische Richtlinie BSI TR-03183 (Teil 1 allgemeine Anforderungen, Teil 2 SBOM, Teil 3 Schwachstellenmeldungen).

## Relevanz fuer Codebase-Typen

- **Next.js SaaS**: ausschliesslich im Browser genutzt in der Regel nicht erfasst. Mit eigener App, Desktop-Client oder Self-Hosting-Variante pruefen, samt Backend.
- **Landingpage**: nicht erfasst. Aussagen zu CE oder CRA-Konformitaet pruefen.
- **n8n**: interne Workflows sind keine Bereitstellung auf dem Markt. Geschaeftlich vertriebene Nodes oder Self-Hosting-Pakete gesondert einordnen.
- **E-Commerce**: Wer vernetzte Geraete oder Software verkauft, ist Haendler, bei Drittstaatenware unter Umstaenden Einfuehrer, bei Eigenmarke Hersteller (Pflichten ab 11.12.2027). Ob fuer Eigenmarken Art. 14 schon jetzt gilt, ist Auslegungsfrage: Art. 21 ist erst ab 11.12.2027 anwendbar; fuer eine heutige Meldepflicht spricht nach Einschaetzung dieses Workspace die Definition in Art. 3 Nr. 13, wenn der Haendler das Produkt entwickeln oder herstellen laesst und unter eigener Marke vermarktet. Vorsorglich Meldeprozess vorsehen.
- **Content/Blog**: nicht erfasst, ausser es werden Apps oder Plugins vertrieben.

## Behoerden-Hinweise

- **BSI**: Themenseite https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Cyber_Resilience_Act/cyber_resilience_act_node.html
- **ENISA**: Single Reporting Platform mit FAQ und Liste der CSIRTs, erreichbar ueber https://digital-strategy.ec.europa.eu/en/policies/cra-reporting

## Zitierbare Urteile

In dieser Datei ist keine Rechtsprechung zum CRA hinterlegt (Stand 2026-12-25). Es wurde nicht gezielt danach recherchiert; die Hauptpflichten sind noch nicht anwendbar.

## Siehe auch

- [[produkthaftung]]: Haftung fuer fehlerhafte Software, fehlende Updates und Cybersicherheitsmaengel
- [[nis2-bsig]]: Pflichten der Einrichtung statt des Produkts, BSI-Zustaendigkeit
- [[ai-act]]: Cybersicherheit von Hochrisiko-KI
- [[dsgvo]]: Art. 25, 32 und 33 DSGVO
- [[../themen/tom]]: technische und organisatorische Massnahmen
- [[../themen/meldepflicht-datenpanne]]: Meldung von Datenschutzverletzungen
- [[../checklisten/audit-saas]]: Audit-Checkliste SaaS
- [[../checklisten/audit-ecommerce]]: Audit-Checkliste E-Commerce

## Aenderungsvermerk

- **2026-12-26**: Korrekturen aus unabhaengiger Zweitpruefung: Open-Source-Ausnahme nach Art. 32 Abs. 5, Aussagen zu Art. 65 und zu Eigenmarken, Berichtigungen, Aenderung durch VO (EU) 2025/327, gestaffelte Geltung ihres Kapitels III (Art. 105), Delegierte Verordnungen (EU) 2025/1535 und 2026/881, Vorhaben zum Meldeweg. Beleg: Volltexte im Cellar.
