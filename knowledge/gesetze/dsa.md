---
aktualisiert: 2026-12-25
quelle-primaer: https://eur-lex.europa.eu/eli/reg/2022/2065/oj
quellen-sekundaer:
  - https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DSA/start.html
  - https://www.gesetze-im-internet.de/ddg/
  - https://www.bfdi.bund.de/DE/Buerger/Inhalte/Telemedien/DDG/Digitale_Dienste_Gesetz.html
  - https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=OLG+N%C3%BCrnberg&Datum=23.07.2024&Aktenzeichen=3+U+2469/23
verifiziert-am: 2026-10-24
teilverifiziert-am: 2026-11-15
geltungsbereich: [DE, EU]
---

> **Haftungsausschluss — Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) auf Basis oeffentlicher
> Rechtsquellen erstellt. Es ist **ausdruecklich keine Rechtsberatung** im Sinne
> des § 2 RDG. Eine Pruefung durch einen zugelassenen Rechtsanwalt ist zwingend
> erforderlich, bevor Inhalte produktiv eingesetzt werden.
>
> **Stand:** 2026-12-25

# Digital Services Act (DSA) — VO (EU) 2022/2065

## Kurz-Ueberblick

Die Verordnung (EU) 2022/2065 ueber einen Binnenmarkt fuer digitale Dienste (Digital Services Act, DSA) schafft ein gestuftes Pflichtenregime fuer Vermittlungsdienste im Internet. Sie ist am 16.11.2022 in Kraft getreten und **seit 17.02.2024 fuer alle Anbieter voll anwendbar** (fuer VLOPs/VLOSEs bereits seit 25.08.2023).

In Deutschland wird der DSA durch das **Digitale-Dienste-Gesetz (DDG)** vom 06.05.2024 (in Kraft seit 14.05.2024) flankiert. Zustaendig ist die **Bundesnetzagentur** als Digital Services Coordinator (DSC).

Der DSA regelt in einem Stufenmodell Pflichten fuer:
- **Vermittlungsdienste** allgemein (Mere Conduit, Caching, Hosting)
- **Hosting-Dienste**
- **Online-Plattformen** (UGC, Marktplaetze)
- **Sehr grosse Online-Plattformen (VLOPs)** und **sehr grosse Online-Suchmaschinen (VLOSEs)** ab 45 Mio. monatlichen EU-Nutzern

## Schluesselparagraphen / Kernaussagen

### Art. 12 DSA — Kontaktstellen fuer Nutzer

Anbieter von Vermittlungsdiensten muessen eine **zentrale Kontaktstelle** fuer die direkte und schnelle elektronische Kommunikation mit Nutzern benennen. Nutzer muessen ein Kommunikationsmittel waehlen koennen, das nicht ausschliesslich automatisiert ist (ein Chatbot allein genuegt nicht). Die Angaben sind leicht zugaenglich und aktuell zu halten (Art. 12 Abs. 2).

Zusaetzlich (Art. 11) ist eine elektronische Kontaktstelle fuer Behoerden und die Kommission zu benennen.

### Art. 13 DSA: Gesetzlicher Vertreter

Art. 13 DSA: Vermittlungsdienste ohne Niederlassung in der EU, die Dienste in der EU anbieten, muessen schriftlich einen gesetzlichen Vertreter in einem Mitgliedstaat benennen, der fuer Behoerden, Kommission und Gremium in Anspruch genommen werden kann (relevant fuer Nicht-EU-SaaS mit Nutzerinhalten).

### Art. 14 DSA — Allgemeine Geschaeftsbedingungen

Anbieter muessen in ihren AGB **"klar, einfach, verstaendlich, benutzerfreundlich und eindeutig"** darlegen:
- Informationen zu Einschraenkungen, die sie in Bezug auf Nutzerinhalte auferlegen
- Ihre Content-Moderation-Politik, Verfahren, Massnahmen und Werkzeuge
- Regeln zur algorithmischen Entscheidungsfindung und menschlichen Ueberpruefung

VLOPs/VLOSEs muessen AGB **in den Amtssprachen aller EU-Mitgliedstaaten** bereitstellen, in denen sie Dienste anbieten, sowie eine **kompakte, leicht zugaengliche und maschinenlesbare Zusammenfassung** (Art. 14 Abs. 5) zur Verfuegung stellen.

### Art. 16 DSA — Melde- und Abhilfeverfahren (Notice-and-Action)

Hosting-Diensteanbieter muessen **leicht zugaengliche Meldemechanismen** einrichten, ueber die Dritte Inhalte melden koennen, die sie fuer rechtswidrig halten. Meldungen muessen:
- **Hinreichend genau und angemessen begruendet** sein
- Die Identifizierung des gemeldeten Inhalts (z. B. URL) enthalten
- Eine Begruendung der Rechtswidrigkeit enthalten

Der Anbieter muss:
- Den Eingang unverzueglich bestaetigen, sofern die Meldung eine elektronische Kontaktangabe enthaelt (Art. 16 Abs. 4)
- **Zeitnah** entscheiden
- Die Entscheidung und die Begruendung mitteilen (Art. 17)

### Weitere zentrale Pflichten

- **Art. 15**: Transparenzberichte aller Vermittlungsdienste mindestens jaehrlich, ausgenommen Kleinst- und Kleinunternehmen (Abs. 2); Zusatzangaben fuer Online-Plattformen (Art. 24); VLOPs/VLOSEs halbjaehrlich (Art. 42)
- **Art. 18**: Verdacht auf Straftaten mit Gefahr fuer Leben oder Sicherheit **unverzueglich** den Strafverfolgungs- oder Justizbehoerden melden (in Deutschland BKA, § 13 DDG)
- **Art. 20**: Internes Beschwerdemanagement bei Plattformen
- **Art. 21**: Aussergerichtliche Streitbeilegung
- **Art. 22**: Bevorzugte Behandlung vertrauenswuerdiger Hinweisgeber (Trusted Flagger)
- **Art. 26**: Werbetransparenz und Verbot profilingbasierter Werbung mit besonderen Datenkategorien (Abs. 3); **Art. 27**: Transparenz der Empfehlungssysteme; **Art. 28**: Online-Schutz Minderjaehriger
- **Art. 34/35**: Bewertung systemischer Risiken (Art. 34) und Risikominderung (Art. 35) bei VLOPs und VLOSEs

## Typische Fallstricke in Codebases

- **KMU-Ausnahme nicht geprueft**: Kleinst- und Kleinunternehmen im Sinne der Empfehlung 2003/361/EG sind von Art. 20 bis 28 DSA ausgenommen, ausser Art. 24 Abs. 3 (Art. 19 Abs. 1), und vom Transparenzbericht nach Art. 15 (Abs. 2)
- **Fehlende Kontaktstelle** nach Art. 12 (nicht im Impressum sichtbar oder kein Formular) → Bussgeldrisiko
- **AGB nicht DSA-konform**: Content-Moderation-Praxis nicht offengelegt, keine klare Regelung zur algorithmischen Entscheidung
- **Notice-and-Action-Mechanismus fehlt oder ist zu tief versteckt** (muss leicht zugaenglich sein)
- **Keine Begruendung bei Content-Entfernung** (Art. 17 "Statement of Reasons")
- **Transparenzberichte ueberfaellig** (Art. 15, Art. 24)
- **Dark Patterns in der UI von Online-Plattformen** (Art. 25 DSA, subsidiaer zu UGP-Richtlinie/UWG und DSGVO; fuer Websites ohne Plattformcharakter gelten UWG und DSGVO)
- **Werbekennzeichnung unklar** (Art. 26: Erkennbarkeit als Werbung + wer wirbt + warum es dem Nutzer gezeigt wird)
- **Minderjaehrige**: Profiling-basierte Werbung verboten, wenn mit hinreichender Sicherheit erkennbar (Art. 28)

## Relevanz fuer Codebase-Typen

- **Next.js SaaS**: Pflicht zur Kontaktstelle (Impressum/Kontakt-Route), ggf. Notice-and-Action wenn Nutzer-Content (Kommentare, Uploads, Reviews). AGB anpassen.
- **Landingpage**: Typischerweise nicht als Vermittlungsdienst einzustufen — Pflichten minimal, aber Kontaktstelle sinnvoll.
- **n8n**: Wenn n8n-Workflows Inhalte Dritter moderieren/verarbeiten: Protokollierung der Content-Moderation-Entscheidungen sinnvoll.
- **E-Commerce (Marktplatz-Modell)**: Plattformpflichten (Art. 20 ff.) und Abschnitt 4 (Art. 30 Know-Your-Business-Customer, Art. 31 Compliance by Design, Art. 32 Informationsrecht) plus Notice-and-Action (Art. 16). Achtung: Kleinst- und Kleinunternehmen sind von Abschnitt 3 und 4 ausgenommen (Art. 19, 29), Art. 16 gilt trotzdem.
- **Content/Blog mit Kommentarfunktion**: Hosting-Dienst → Art. 16 Notice-and-Action Pflicht

## Behoerden-Hinweise

- **Bundesnetzagentur (Digital Services Coordinator, DSC)**: Zentrale deutsche Aufsicht, angesiedelt beim BNetzA. Informationen: https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DSA/start.html
- **BfDI**: Zustaendig fuer Art. 26 Abs. 3 und Art. 28 Abs. 2, 3 DSA (§ 12 Abs. 3 DDG)
- **BzKJ**: Zustaendig fuer Art. 14 Abs. 3 und Art. 28 Abs. 1 DSA (§ 12 Abs. 2 DDG)
- **EU-Kommission (DG CNECT)**: Direkte Aufsicht ueber VLOPs/VLOSEs
- **DDG** (nationales Durchfuehrungsgesetz): https://www.gesetze-im-internet.de/ddg/ (amtlich: BGBl. 2024 I Nr. 149)

## Zitierbare Urteile

Noch begrenzt — DSA ist erst seit Februar 2024 voll anwendbar. Bisher vor allem:
- Verfahren der EU-Kommission gegen VLOPs (X, TikTok, Meta, AliExpress) — keine Endurteile, sondern Untersuchungsverfahren.
- **OLG Nuernberg, Urt. v. 23.07.2024 — 3 U 2469/23**: Plattformbetreiber (hier YouTube) haften auch nach dem Haftungsprivileg des Art. 6 Abs. 1 DSA nur bei unschwer erkennbaren Persoenlichkeitsrechtsverletzungen auf Unterlassung, und erst nach einer **ausreichend konkreten Meldung** des Rechtsverstosses. Relevant fuer die Ausgestaltung des Melde- und Abhilfeverfahrens nach Art. 16 DSA (Leitsatzangaben ueber dejure.org).

`<<VERIFIKATION AUSSTEHEND>>` (Stand 2026-10-24) — BGH-Endurteile speziell zu Art. 14/16 DSA sowie zu Art. 26 (Werbetransparenz) sowie gerichtliche Entscheidungen zu DDG-Bussgeldern sind weiterhin zu beobachten. Naechste Pruefung: 2027-01.

## Siehe auch

- [[dma]] — Digital Markets Act (Schwestern-VO)
- [[ai-act]] — KI-Verordnung (Transparenzpflichten Art. 50)
- [[bfsg]] — Barrierefreiheit von Online-Diensten
- [[../themen/ki-transparenz]] — Kennzeichnung KI-generierter Inhalte
- [[produkthaftung]]
- [[p2b-vo]]
