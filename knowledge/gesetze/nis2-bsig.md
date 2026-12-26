---
aktualisiert: 2026-12-26
quelle-primaer: https://www.gesetze-im-internet.de/bsig_2025/
quellen-sekundaer:
  - https://www.bundestag.de/dokumente/textarchiv/2025/kw46-de-nis-2-1123138
  - https://www.openkritis.de/it-sicherheitsgesetz/nis2-umsetzung-gesetz-cybersicherheit.html
  - https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/NIS-2-Pflichten/nis-2-pflichten.html
  - https://eur-lex.europa.eu/eli/dir/2022/2555/oj
  - https://www.recht.bund.de/bgbl/1/2025/301/VO.html
  - https://www.recht.bund.de/bgbl/1/2026/364/VO.html
  - https://www.gesetze-im-internet.de/bsig_2025/__33.html
  - https://www.gesetze-im-internet.de/bsig_2025/__65.html
verifiziert-am: 2026-10-24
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

# BSIG / NIS-2-Umsetzungsgesetz (NIS2UmsuCG)

## Kurz-Ueberblick

Die **NIS-2-Richtlinie (EU) 2022/2555** loest die NIS-1-Richtlinie ab und setzt deutlich erweiterte Anforderungen an die **Cybersicherheit von Unternehmen und oeffentlichen Stellen** in der EU. Umsetzungsfrist war **17.10.2024**.

**Deutschland** hat verzoegert umgesetzt: Das **Gesetz zur Umsetzung der NIS-2-Richtlinie und zur Regelung wesentlicher Grundzuege des Informationssicherheitsmanagements in der Bundesverwaltung** vom 02.12.2025 (BGBl. 2025 I Nr. 301, verkuendet 05.12.2025, in Kraft 06.12.2025; im Entwurf "NIS2UmsuCG") wurde
- am **13.11.2025** vom Bundestag beschlossen
- am **21.11.2025** vom Bundesrat gebilligt
- am **05.12.2025** im Bundesgesetzblatt verkuendet (**BGBl. 2025 I Nr. 301 vom 05.12.2025**) und am **06.12.2025 in Kraft getreten** (ohne Uebergangsfrist)

Quellen: Bundesregierung, Bundestag-Pressearchiv (2025-11), BGBl. 2025 I Nr. 301 (recht.bund.de)

Art. 1 des Gesetzes erlaesst ein neues BSI-Gesetz (BSIG); das BSI-Gesetz vom 14.08.2009 ist nach Art. 29 am Tag nach der Verkuendung ausser Kraft getreten.

Fassung: BSIG vom 02.12.2025, zuletzt geaendert durch Art. 2 des Gesetzes zur Staerkung der Cybersicherheit vom 30.11.2026 (BGBl. 2026 I Nr. 364, verkuendet 02.12.2026, in Kraft seit 03.12.2026). Davor: Gesetz zur Durchfuehrung der Verordnung (EU) 2024/2847 vom 20.11.2026 (BGBl. 2026 I Nr. 355), das gestaffelt in Kraft tritt; Einzelheiten und die spaetere Umnummerierung der Bussgeldvorschriften in [[cra]]. Davor: Art. 8 G v. 22.10.2026 (BGBl. 2026 I Nr. 318).

Wesentliche Aenderungen durch BGBl. 2026 I Nr. 364 (Art. 2), soweit fuer Unternehmen relevant:
- **§ 31 Abs. 2 bis 6 BSIG (nur Betreiber kritischer Anlagen):** Systeme zur Angriffserkennung bleiben Pflicht (Abs. 2). Neu ist die automatisierte Uebermittlung von Verfuegbarkeits- und Angriffsindikatoren sowie Informationen zu Schwachstellen an das BSI, innerhalb von zwoelf Monaten nach der Einstufung als Betreiber, jedoch nicht frueher als zwoelf Monate nach Veroeffentlichung der BSI-Anforderungen (Abs. 3 und 6). `<<VERIFIKATION AUSSTEHEND>>`: Pruefauftrag, ob und wann das BSI die Anforderungen nach § 31 Abs. 6 BSIG veroeffentlicht hat (Fristbeginn).
- **§ 39 Abs. 1 Satz 1 BSIG:** Die turnusmaessige Nachweispflicht nimmt nur noch auf § 31 Abs. 1 BSIG Bezug, nicht mehr auf die Angriffserkennung nach § 31 Abs. 2.
- **§§ 16, 16a, 17 und 50 BSIG:** Anordnungsbefugnisse des BSI (§§ 16 bis 17) und Zugang zu Domain-Registrierungsdaten (§ 50) neu gefasst oder geaendert.
- **Bussgeld:** Das Gesetz ergaenzt Tatbestaende zu §§ 16, 16a, 17 und § 31 Abs. 2 und 3, richtet den Aenderungsbefehl aber an "§ 68" BSIG. So heissen die Bussgeldvorschriften erst ab 11.12.2027; § 65 BSIG in der Fassung auf gesetze-im-internet.de (Abruf 2026-12-26) enthaelt die neuen Tatbestaende nicht. `<<VERIFIKATION AUSSTEHEND>>`: Pruefauftrag, ab wann die neuen Tatbestaende anwendbar sind.

## Schluesselparagraphen / Kernaussagen

### Betroffenenkreis (stark erweitert vs. NIS-1)

Zwei Kategorien:

**1. Besonders wichtige Einrichtungen (bwE)** / "essential entities":
- **Grossunternehmen** (>= 250 Beschaeftigte ODER > 50 Mio. EUR Jahresumsatz UND > 43 Mio. EUR Bilanzsumme)
- **Groessenunabhaengig** besonders wichtig: Betreiber kritischer Anlagen, qualifizierte Vertrauensdiensteanbieter, TLD-Registries, DNS-Diensteanbieter; TK-Anbieter schon ab mindestens 50 Mitarbeitern oder bei einem Jahresumsatz und einer Jahresbilanzsumme von jeweils ueber 10 Millionen Euro (§ 28 Abs. 1 Nr. 1 bis 3 BSIG)
- Aus Sektoren nach **Anlage 1 BSIG** (setzt Anhang I der NIS-2-Richtlinie um): Energie; Transport und Verkehr (Luftverkehr, Schienenverkehr, Schifffahrt, Strassenverkehr); Finanzwesen (Bankwesen, Finanzmarktinfrastrukturen); Gesundheit; Wasser (Trinkwasserversorgung, Abwasserbeseitigung); Digitale Infrastruktur (DNS, TLD-Registries, Cloud-, Rechenzentrums-, CDN-Anbieter); Weltraum. Einrichtungen der Bundesverwaltung sind gesondert geregelt und von § 28 Abs. 1 und 2 BSIG ausgenommen.
- **Proaktive BSI-Aufsicht**; eine turnusmaessige Nachweispflicht alle drei Jahre haben nur Betreiber kritischer Anlagen (§ 39 BSIG)
- Bussgelder bis **10 Mio. EUR**; nur bei Gesamtumsatz ueber 500 Mio. EUR bis **2 %** des weltweiten Jahresumsatzes (§ 65 Abs. 5 bis 7 BSIG)

**2. Wichtige Einrichtungen (wE)** / "important entities":
- **Mittelgrosse Unternehmen** (>= 50 Beschaeftigte ODER > 10 Mio. EUR Umsatz UND > 10 Mio. EUR Bilanzsumme)
- Aus Sektoren nach **Anlage 1 oder Anlage 2 BSIG**: Wichtige Einrichtungen sind auch die Unternehmen der Anlage-1-Sektoren, die die Schwelle fuer besonders wichtige Einrichtungen nicht erreichen (§ 28 Abs. 2 Nr. 3 BSIG); hinzu kommen die Sektoren der Anlage 2: Transport und Verkehr (Post- und Kurierdienste); Abfallbewirtschaftung; Produktion, Herstellung und Handel mit chemischen Stoffen; Produktion, Verarbeitung und Vertrieb von Lebensmitteln; Verarbeitendes Gewerbe/Herstellung von Waren (Medizinprodukte und In-vitro-Diagnostika, Datenverarbeitungsgeraete, elektronische und optische Erzeugnisse, elektrische Ausruestungen, Maschinenbau, Kraftwagen und Kraftwagenteile, sonstiger Fahrzeugbau); Anbieter digitaler Dienste; Forschung
- **Reaktive Aufsicht** (anlassbezogen)
- Bussgelder bis **7 Mio. EUR**; nur bei Gesamtumsatz ueber 500 Mio. EUR bis **1,4 %** des weltweiten Jahresumsatzes (§ 65 Abs. 5 bis 7 BSIG)

**Schaetzung**: ca. **30.000 Einrichtungen** in DE erfasst (gegenueber ~4.500 unter NIS-1 / altem BSIG).

### Kernpflichten (nach BSIG n.F. / NIS-2-Art. 21)

**Risikomanagement-Massnahmen** (mindestens):
1. Konzepte und Verfahren **Risikoanalyse und Informationssicherheit**
2. **Incident Handling**
3. **Business Continuity / Backup / Krisenmanagement**
4. **Supply-Chain-Security** (Lieferkette)
5. Sicherheit in Netz- und Informationssystemen (Beschaffung, Entwicklung, Wartung)
6. **Wirksamkeitsbewertung** der Risikomanagement-Massnahmen
7. Grundlegende **Cyberhygiene** und Schulungen
8. **Kryptografie** und ggf. Verschluesselung
9. Personalsicherheit, Zugangskontrolle, Asset Management
10. **MFA / kontinuierliche Authentifizierung**, gesicherte Sprach-/Video-/Textkommunikation, gesicherte Notfallkommunikation

### Meldepflichten (nach NIS-2-Art. 23)

Bei **erheblichen Sicherheitsvorfaellen**:
- **24 Stunden**: Erstmeldung (Fruehwarnung)
- **72 Stunden**: Vorfallsmeldung (mit Erstbewertung, Indicators of Compromise)
- **Auf Ersuchen**: Zwischenmeldung (§ 32 Abs. 1 Nr. 3 BSIG)
- **Spaetestens 1 Monat nach Uebermittlung der 72-Stunden-Meldung** (§ 32 Abs. 1 Nr. 2): Abschlussmeldung (§ 32 Abs. 1 Nr. 4 BSIG)

Meldung an die **gemeinsame Meldestelle von BSI und BBK** (§ 32 Abs. 1 BSIG; zentral in DE ueber NIS-2-Meldeportal).

### Leitungshaftung (neu, Art. 20 NIS-2)

Pflichten der Geschaeftsleitungen (Geschaeftsfuehrer, Vorstand) nach § 38 BSIG:
- Risikomanagementmassnahmen **umsetzen und ueberwachen** (Abs. 1)
- **Innenhaftung** gegenueber der Einrichtung nach den Regeln des Gesellschaftsrechts (Abs. 2)
- **Regelmaessige Schulungen** zu Cybersicherheit (Abs. 3)
- Bussgelder nach § 65 BSIG; nur bei besonders wichtigen Einrichtungen als letztes Mittel vorruebergehende Untersagung der Leitungstaetigkeit unzuverlaessiger Geschaeftsleitungen (§ 61 Abs. 9 Nr. 2 BSIG)

### Registrierungspflicht

Betroffene Einrichtungen muessen sich **beim BSI registrieren** (3-Monats-Frist nach Feststellung der Betroffenheit). Eine Registrierungspflicht "beim Markteintritt" besteht nicht; auch fuer digitale Infrastruktur-Anbieter gilt eine Frist von drei Monaten.

BSI-Praxis (Stand 2026-12-25, bsi.bund.de):
- **Zweistufiges Verfahren**: zuerst "Mein Unternehmenskonto" (MUK) mit ELSTER-Organisationszertifikat, dann Registrierung im BSI-Portal (portal.bsi.bund.de). Einzelheiten legt das BSI durch Mitteilung auf seiner Internetseite fest (§ 33 Abs. 6 BSIG).
- Fuer Einrichtungen, die schon bei Inkrafttreten erfasst waren, weist das BSI darauf hin, dass die gesetzliche Frist abgelaufen ist und die Registrierung **umgehend nachzuholen** ist.
- Aenderungen der Angaben: unverzueglich, spaetestens binnen **zwei Wochen** ab Kenntnis (§ 33 Abs. 5 BSIG).
- Bei unterbliebener Registrierung kann das BSI die Einrichtung selbst registrieren (§ 33 Abs. 3) und Unterlagen sowie Auskunft verlangen (§ 33 Abs. 4 BSIG).
- Bis 30.09.2026 waren 20.141 Einrichtungen registriert (13.252 wichtige, 6.837 besonders wichtige), bei nach BSI-Angabe ca. 29.500 erfassten Einrichtungen.

## Typische Fallstricke in Codebases

- **Supply-Chain-Security ignoriert**: Dependencies ohne CVE-Monitoring, keine SBOM (Software Bill of Materials)
- **Kein Incident-Response-Playbook**
- **Unverschluesselte Backups**
- **Keine MFA** fuer Admin-Zugaenge
- **Secrets in Git** (klassischer Fall; auch DSGVO-Risiko)
- **Container-Images** ohne Vulnerability Scanning
- **Logs unverschluesselt / nicht persistent**: 72h-Meldepflicht kaum erfuellbar
- **Third-Party-SaaS ohne Datenverarbeitungsvertrag + Sicherheitsnachweis**
- **Keine Leitungsschulung** dokumentiert
- **Nicht registriert** beim BSI trotz Betroffenheit

## Relevanz fuer Codebase-Typen

**Bitte beachten: NIS-2-Pflicht haengt an UNTERNEHMENSGROESSE + SEKTOR, nicht am Codebase-Typ.**

- **Next.js SaaS als digitaler Dienstleister**: zuerst pruefen, ob Cloud-Computing-Dienst (Anlage 1 BSIG); sonst als Online-Marktplatz, Online-Suchmaschine oder Plattform fuer soziale Netzwerke → Anlage 2 BSIG (wichtige Einrichtung), jeweils ab den Groessenschwellen. SaaS ist nach Erwaegungsgrund 33 NIS-2 ein Dienstmodell des Cloud-Computing. Ein SaaS-Anbieter ist deshalb regelmaessig 'Anbieter von Cloud-Computing-Diensten' (§ 2 Nr. 4, Anlage 1 Nr. 6.1.4 BSIG), bei Betrieb oder Wartung von Kunden-IT zusaetzlich Managed Service Provider (Nr. 6.1.10). Ab 50 Mitarbeitern oder ueber 10 Mio. EUR Umsatz und Bilanzsumme: wichtige Einrichtung; ab 250 Mitarbeitern oder ueber 50 Mio. EUR Umsatz und 43 Mio. EUR Bilanzsumme: besonders wichtige Einrichtung (§ 28). Darunter keine unmittelbare Pflicht. Vernachlaessigbare Nebentaetigkeiten bleiben ausser Betracht (§ 28 Abs. 3). Zusaetzlich Anlage 2 fuer Marktplaetze, Suchmaschinen, soziale Netzwerke.
- **Landingpage**: Nicht NIS-2-verpflichtet als solche.
- **n8n-Automation fuer interne Prozesse**: Keine direkte Pflicht. Wenn n8n-Server der Bundesbehoerde betrieben wird: Einrichtungen der Bundesverwaltung sind gesondert geregelt und von § 28 Abs. 1 und 2 BSIG ausgenommen.
- **E-Commerce als Online-Marktplatz** (B2C Plattform mit Drittanbietern): Anlage 2 BSIG wichtige Einrichtung bei Schwellen.
- **Content/Blog**: Nicht erfasst.
- **Cloud-, DNS-, CDN-, Rechenzentrums-Anbieter**: DNS-Diensteanbieter und TLD-Registries sind unabhaengig von der Groesse besonders wichtige Einrichtungen (§ 28 Abs. 1 Nr. 2 BSIG); Cloud-, Rechenzentrums- und CDN-Anbieter sind als mittlere Unternehmen wichtige Einrichtungen (§ 28 Abs. 2 Nr. 3 BSIG), erst als Grossunternehmen besonders wichtige Einrichtungen (§ 28 Abs. 1 Nr. 4 BSIG).

**Wichtig**: Auch wenn NIS-2 formal nicht greift, sind die Massnahmen **Good Practice**. Zudem strahlen sie ueber **Supply-Chain-Security-Anforderungen** auf KMU-Zulieferer aus (bwE-Unternehmen verlangen Nachweise von Dienstleistern).

## Behoerden-Hinweise

- **BSI (Bundesamt fuer Sicherheit in der Informationstechnik)**: https://www.bsi.bund.de/ (zustaendige Aufsichtsbehoerde, § 59 BSIG; nationale Verbindungsstelle sowie zentrale Melde- und Anlaufstelle, § 40 Abs. 1 BSIG)
- **BSI NIS-2-Informationsseite**: https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/NIS-2-Pflichten/nis-2-pflichten.html
- **BMI** (Bundesinnenministerium): Ressort, zu dessen Geschaeftsbereich das BSI gehoert (§ 1 BSIG)
- **Praxisleitfaden**: BSI IT-Grundschutz + BSI-Mindeststandards als Orientierung

## Zitierbare Urteile

**Kaum bestehende Rechtsprechung** — das NIS2UmsuCG ist erst seit Dezember 2025 in Kraft.

Indirekt relevant aus NIS-1-Ära / IT-Sicherheitsgesetz:
- **VG Koeln, Urt. v. 11.10.2019 — 1 L 861/19** (zu KRITIS-Einstufungsbescheiden)
- **BGH, Urt. v. 16.03.2021 — VI ZR 260/20** (Haftungsmassstab bei Datenpannen, DSGVO-nahe Anwendung)

**Stand 2026-10-24 (Registrierungspraxis 2026-12-25, siehe oben)**: Das NIS2UmsuCG ist am 05.12.2025 verkuendet (BGBl. 2025 I Nr. 301) und seit 06.12.2025 in Kraft (keine Uebergangsfrist). Die Registrierung beim BSI ist nach § 33 Abs. 1 BSIG spaetestens **drei Monate** nach erstmaliger Einstufung als (besonders) wichtige Einrichtung vorzunehmen; fuer bei Inkrafttreten bereits erfasste Einrichtungen lief diese Frist also bis Anfang Maerz 2026. Eine fehlende oder verspaetete Registrierung ist nach § 65 Abs. 2 Nr. 6 i.V.m. Abs. 5 Nr. 5 BSIG mit Geldbusse bis 500.000 EUR bewehrt; Verstoesse gegen Risikomanagement- und Meldepflichten bis 10 Mio. EUR (besonders wichtige Einrichtungen) bzw. 7 Mio. EUR (wichtige Einrichtungen), bei Gesamtumsatz ueber 500 Mio. EUR bis 2 % bzw. 1,4 % des weltweiten Umsatzes (§ 65 Abs. 5 bis 7 BSIG). `<<VERIFIKATION AUSSTEHEND>>` — konkrete BSI-Bussgeldbescheide unter § 65 BSIG waren bis 2026-10-24 nicht oeffentlich dokumentiert; naechste Pruefung: 2027-01.

## Siehe auch

- [[dsa]] — ueberschneidende Kontaktstelle (Art. 11/12 DSA); Security-Anforderungen an Hosting
- [[ai-act]] — Cybersicherheitsaspekte bei Hochrisiko-KI (Art. 15)
- [[cra]]
- [[produkthaftung]]

## Aenderungsvermerk

- **2026-12-26**: Fassungsangabe auf BGBl. 2026 I Nr. 364 berichtigt. Aenderungsgesetz (Art. 2) im BGBl. gelesen; §§ 28, 31, 32, 33, 38, 39, 61 und 65 BSIG, soweit hier zitiert, mit der Fassung auf gesetze-im-internet.de abgeglichen. Zwei Pruefauftraege gesetzt (Anforderungen nach § 31 Abs. 6, Geltung der neuen Bussgeldtatbestaende).
- **2026-12-25**: BSI-Registrierungspraxis ergaenzt (bsi.bund.de: NIS-2-regulierte Unternehmen, NIS-2-Pflichten, NIS-2 in Zahlen; § 33 BSIG im Volltext geprueft). Bussgeldpraxis nicht neu geprueft, Marker bleibt.
