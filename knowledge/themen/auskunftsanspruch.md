---
aktualisiert: 2026-12-25
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:02016R0679-20160504
quellen-sekundaer:
  - https://www.gesetze-im-internet.de/bdsg_2018/__34.html
  - https://www.gesetze-im-internet.de/bdsg_2018/__29.html
  - https://www.edpb.europa.eu/system/files/documents/2025-09/edpb_guidelines_202201_data_subject_rights_access_v2_de.pdf
  - https://www.edpb.europa.eu/system/files/documents/2023-04/edpb_guidelines_202201_data_subject_rights_access_v2_en.pdf
verifiziert-am: 2026-12-25
geltungsbereich: [DE, EU]
eli: http://data.europa.eu/eli/reg/2016/679/oj
---

> **Haftungsausschluss: Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) auf Basis oeffentlicher
> Rechtsquellen erstellt. Es ist **ausdruecklich keine Rechtsberatung** im Sinne
> des § 2 RDG. Eine Pruefung durch einen zugelassenen Rechtsanwalt ist zwingend
> erforderlich, bevor Inhalte produktiv eingesetzt werden.
>
> **Stand:** 2026-12-25

# Auskunftsanspruch (Art. 15 DSGVO)

## Kurz-Überblick

Jede betroffene Person kann vom Verantwortlichen eine Bestätigung verlangen, ob er Daten über sie verarbeitet, dazu Auskunft über diese Daten, die Informationen nach Art. 15 Abs. 1 lit. a bis h DSGVO und eine Kopie der Daten (Abs. 3). Die Antwort ist **unverzüglich, spätestens innerhalb eines Monats** nach Eingang fällig (Art. 12 Abs. 3) und grundsätzlich unentgeltlich (Art. 12 Abs. 5). Für Codebases ist das vor allem eine Architekturfrage: Findet das System alle Daten einer Person, auch bei Auftragsverarbeitern und in Logs, und gibt es sie nur an die richtige Person heraus? Verstöße sind nach Art. 83 Abs. 5 lit. b DSGVO bußgeldbewehrt und können Schadensersatz nach Art. 82 DSGVO auslösen.

## Kernaussagen

### Verfahren (Art. 12 DSGVO)

| Punkt | Regel | Norm |
|-------|-------|------|
| Frist | unverzüglich, in jedem Fall innerhalb eines Monats nach Eingang | Art. 12 Abs. 3 Satz 1 |
| Verlängerung | um weitere zwei Monate, wenn wegen Komplexität und Anzahl der Anträge erforderlich; Mitteilung mit Gründen innerhalb des ersten Monats | Art. 12 Abs. 3 Satz 2, 3 |
| Ablehnung | Gründe und Hinweis auf Beschwerde und gerichtlichen Rechtsbehelf, spätestens innerhalb eines Monats | Art. 12 Abs. 4 |
| Form | präzise, transparent, verständlich, leicht zugänglich, klare und einfache Sprache | Art. 12 Abs. 1 |
| Elektronischer Antrag | gängiges elektronisches Format, sofern die Person nichts anderes angibt | Art. 15 Abs. 3 Satz 3 |
| Kosten | erste Kopie unentgeltlich; für weitere Kopien angemessenes Entgelt möglich | Art. 12 Abs. 5, Art. 15 Abs. 3 Satz 2 |
| Identität | zusätzliche Informationen nur bei **begründeten Zweifeln** | Art. 12 Abs. 6 |

Die Frist beginnt nach den EDSA-Leitlinien 01/2022 (Rn. 159), sobald der Antrag über einen offiziellen Kommunikationsweg eingeht; tatsächliche Kenntnis ist nicht nötig. Fordert der Verantwortliche ohne unangemessene Verzögerung notwendige Angaben zur Identität an, kann die Frist bis zu deren Eingang ausgesetzt werden. Die Leitlinien sind Auslegungshilfe, kein Gesetz.

Ein Antrag braucht keine bestimmte Form und **keine Begründung**. Die unentgeltliche erste Kopie ist auch geschuldet, wenn der Antrag anderen als den in Erwägungsgrund 63 genannten Zwecken dient (EuGH C-307/22, Tenor 1).

### Offenkundig unbegründete oder exzessive Anträge (Art. 12 Abs. 5 Satz 2)

Der Verantwortliche kann dann ein angemessenes Entgelt verlangen oder die Bearbeitung verweigern. Er trägt die Beweislast.

- Die Ausnahme ist **eng auszulegen**. Schon ein **erster** Antrag kann exzessiv sein, aber nur ausnahmsweise und wenn der Verantwortliche eine Missbrauchsabsicht nachweist, etwa die künstliche Schaffung der Voraussetzungen für Schadensersatz (EuGH C-526/24, Rn. 29, 35, Tenor 1).
- Öffentlich bekannte Serienanträge mit anschließenden Forderungen dürfen berücksichtigt werden, müssen aber durch weitere Anhaltspunkte bestätigt sein (Rn. 43).
- Die bloße Zahl der Anfragen genügt nicht (EuGH C-416/23, Tenor 2, zu Anfragen an Aufsichtsbehörden nach Art. 57 Abs. 4 DSGVO).

Folge für Software: keine automatische Ablehnung nach Zähler oder Sperrliste. Nötig ist eine dokumentierte Einzelfallentscheidung.

### Umfang und „Kopie"

- **Kopie** heißt originalgetreue und verständliche Reproduktion **aller** Daten, die Gegenstand der Verarbeitung sind. Auszüge aus Dokumenten oder Datenbanken oder ganze Dokumente sind nur geschuldet, wenn das für die wirksame Ausübung der Rechte unerlässlich ist (EuGH C-487/21, Tenor 1). Eine allgemeine Beschreibung oder ein Verweis auf Datenkategorien reicht nicht (wiedergegeben in EuGH C-579/21, Rn. 64).
- **Schreiben der betroffenen Person** an den Verantwortlichen sind ihrem gesamten Inhalt nach personenbezogene Daten. Schreiben des Verantwortlichen sind es nur, soweit sie Informationen über die Person enthalten (BGH VI ZR 330/21, Rn. 16).
- **Interne Vermerke** und zurückliegende Korrespondenz sind nicht kategorisch ausgenommen (BGH VI ZR 576/19, Rn. 24). Support-Tickets, CRM-Notizen und interne Kommentare gehören deshalb in die Suche.
- **Zugriffsprotokolle:** Zeitpunkt und Zweck von Abfragen der eigenen Daten sind mitzuteilen. Die Identität der abfragenden Beschäftigten ist es nur, wenn das für die Rechtsausübung unerlässlich ist und deren Rechte berücksichtigt werden (EuGH C-579/21, Tenor 2).
- **Automatisierte Entscheidungen:** Zu lit. h (involvierte Logik) siehe [[themen/automatisierte-entscheidung]].

### Empfänger (Art. 15 Abs. 1 lit. c)

Verlangt die Person das, muss der Verantwortliche die **konkreten Empfänger** nennen. Kategorien genügen nur, wenn die Empfänger nicht identifizierbar sind oder der Antrag nachweislich offenkundig unbegründet oder exzessiv ist (EuGH C-154/21, Rn. 51). Bei Drittlandübermittlung kommen die Garantien nach Art. 46 hinzu (Art. 15 Abs. 2).

### Grenzen

- **Rechte Dritter (Art. 15 Abs. 4):** Die Kopie darf Rechte und Freiheiten anderer nicht beeinträchtigen. Erwägungsgrund 63 nennt Geschäftsgeheimnisse und geistiges Eigentum, stellt aber klar, dass dies nicht dazu führen darf, jegliche Auskunft zu verweigern. Regelfall ist also Schwärzung statt Ablehnung.
- **Geschäftsgeheimnisse:** kein absoluter Schutz. Beruft sich der Verantwortliche bei Art. 15 Abs. 1 lit. h darauf, muss er die Informationen der Aufsichtsbehörde oder dem Gericht vorlegen, die abwägen (EuGH C-203/22, Tenor 2).
- **§ 29 Abs. 1 Satz 2 BDSG:** kein Anspruch, soweit Informationen offenbart würden, die nach einer Rechtsvorschrift oder ihrem Wesen nach geheim zu halten sind.
- **§ 34 Abs. 1 Nr. 2 BDSG:** kein Anspruch bei Daten, die nur wegen gesetzlicher oder satzungsmäßiger Aufbewahrungsvorschriften noch gespeichert sind (lit. a) oder ausschließlich der Datensicherung oder Datenschutzkontrolle dienen (lit. b). **Zusätzlich** müssen die Auskunft einen unverhältnismäßigen Aufwand erfordern und eine Verarbeitung zu anderen Zwecken durch geeignete technische und organisatorische Maßnahmen ausgeschlossen sein.
- **§ 34 Abs. 2 BDSG:** Gründe der Verweigerung dokumentieren; Ablehnung grundsätzlich begründen.
- **Fehlende Identifizierbarkeit (Art. 11 Abs. 2, Art. 12 Abs. 2):** Der Verantwortliche muss darlegen, dass er die Person nicht identifizieren kann. Liefert sie Zusatzinformationen, lebt der Anspruch auf.

### Schadensersatz (Art. 82 DSGVO)

- Schon die Verletzung des Auskunftsrechts kann einen Anspruch begründen (EuGH C-526/24, Tenor 2). Eine rechtswidrige Verarbeitung ist dafür nicht erforderlich.
- Kontrollverlust oder Ungewissheit über die Verarbeitung können ein immaterieller Schaden sein. Die Person muss aber einen **tatsächlich entstandenen** Schaden nachweisen, und ihr eigenes Verhalten darf nicht dessen entscheidende Ursache sein (Tenor 3).
- Eine verspätete Auskunft ist für sich genommen noch kein Schaden (BAG 8 AZR 61/24, Rn. 15 f.).

## Typische Fallstricke in Codebases

- **Export nur aus der Haupttabelle:** Profil und Bestellungen sind enthalten, Tickets, Events, Uploads, Notizen und Scores fehlen.
- **„Daten herunterladen" ohne Metadaten:** Zwecke, Empfänger, Speicherdauer, Herkunft und Rechte (Abs. 1 lit. a bis h) fehlen.
- **Verwechslung mit Art. 20 DSGVO:** Ein Portabilitäts-Export erfüllt Art. 15 nicht automatisch.
- **Rohdaten ohne Erläuterung:** interne Codes und Enums im JSON-Dump verfehlen Art. 12 Abs. 1.
- **Fremddaten im Export:** Chatverläufe, Team-Workspaces und Bewertungen ohne Schwärzung.
- **Export-Link ohne Schutz:** erratbare oder dauerhaft gültige URL. Eine Herausgabe an die falsche Person ist regelmäßig als Datenpanne zu prüfen, siehe [[themen/meldepflicht-datenpanne]].
- **Pauschale Ausweiskopie:** Ist die Person bereits über ihr Konto authentifiziert, ist das nach den EDSA-Leitlinien 01/2022 (Rn. 73 ff.) unverhältnismäßig.
- **Löschen nach Antragseingang:** Erst Auskunft erteilen, dann löschen. Laufende Löschjobs müssen offene Anträge berücksichtigen.

## Prüfpunkte im Audit

- [ ] **Self-Service oder Export:** Gibt es eine Funktion oder ein internes Skript? Erwägungsgrund 63 empfiehlt nach Möglichkeit einen sicheren Fernzugang. Anträge per E-Mail müssen trotzdem bearbeitet werden.
- [ ] **Vollständigkeit der Datenspeicher:** Abgleich der Exportlogik mit Datenbankschema und Verarbeitungsverzeichnis: Haupt- und Nebendatenbanken, Objektspeicher, Suchindex, Cache, Data Warehouse, Vektordatenbank, Queues.
- [ ] **Auftragsverarbeiter:** Zahlungsdienst, CRM, Helpdesk, Mailversand, Analytics, Fehler-Tracking. Der AVV muss die Unterstützung bei Betroffenenrechten regeln (Art. 28 Abs. 3 lit. e DSGVO). Ist die Abfrage je Dienst technisch möglich?
- [ ] **Empfängerliste:** Kann das System pro Person konkrete Empfänger ausgeben, nicht nur Kategorien?
- [ ] **Logs:** Sind Aktivitäts- und Zugriffsprotokolle personenbezogen durchsuchbar? Nach den EDSA-Leitlinien 01/2022 fallen personenbezogene Daten in Protokolldateien unter das Auskunftsrecht (Beispiel 26).
- [ ] **Backups:** Weichen sie vom Produktivsystem ab, verlangt der EDSA Transparenz darüber und, sofern technisch machbar, Zugang (Rn. 110). § 34 Abs. 1 Nr. 2 lit. b BDSG greift nur mit seinen Zusatzvoraussetzungen. Ist das dokumentiert?
- [ ] **Prozess und Fristen:** Eingangsdatum, Zuständigkeit, Erinnerung vor Ablauf des Monats, Vorlagen für Verlängerung und Ablehnung, Nachweis des Versands.
- [ ] **Authentifizierung:** vorhandenes Login oder Bestätigungslink an die hinterlegte Adresse; abgestuft nach Sensibilität; keine Speicherung von Ausweiskopien auf Vorrat.
- [ ] **Sichere Übermittlung:** kurzlebiger Link, erneute Anmeldung, Verschlüsselung, Protokoll des Abrufs.
- [ ] **Drittdaten:** Regel für Schwärzung und Trennung von Mandanten.
- [ ] **Datenschutzerklärung:** Hinweis auf das Auskunftsrecht und einen erreichbaren Kontaktweg.

Severity-Orientierung (Einschätzung dieses Workspace): kein Prozess und keine technische Auffindbarkeit = HIGH; unvollständiger Export = MED bis HIGH; ungeschützter Export-Link = CRIT.

## Relevanz für Codebase-Typen

- **Next.js SaaS:** Rollen klären. Als Auftragsverarbeiter den Antrag weiterleiten und den Kunden unterstützen, für eigene Nutzerkonten selbst antworten.
- **Landingpage:** meist nur Formulare, Newsletter und CRM; trotzdem Zuständigkeit und Frist festlegen.
- **n8n:** Execution-Daten und verteilte Tabellen in die Suche einbeziehen; Aufbewahrung der Executions begrenzen.
- **E-Commerce:** Bestellungen, Zahlungsdienst, Versand, Retouren, Bonitäts- und Betrugsprüfung.
- **Content/Blog:** Kommentare, Newsletter, Mitgliederbereich.

## Behörden-Hinweise

- **EDSA Leitlinien 01/2022 zum Auskunftsrecht**, nach öffentlicher Konsultation angenommen am 28.03.2023; die englische Version 2.1 enthält kleinere Korrekturen vom 30.05.2024.
- **Reformstand:** Der Kommissionsvorschlag COM(2025) 837 vom 19.11.2025 will Art. 12 Abs. 5 DSGVO um einen Missbrauchstatbestand für Anträge nach Art. 15 ergänzen. Er ist am 2026-12-25 nicht angenommen; es gilt die bisherige Fassung.

## Zitierbare Urteile

- **EuGH C-154/21 (RW / Österreichische Post), 12.01.2023**, ECLI:EU:C:2023:3: Auskunft über konkrete Empfänger
- **EuGH C-487/21 (Österreichische Datenschutzbehörde und CRIF), 04.05.2023**, ECLI:EU:C:2023:369: Begriff der Kopie
- **EuGH C-579/21, 22.06.2023**, ECLI:EU:C:2023:501: Zugriffsprotokolle und Identität von Beschäftigten
- **EuGH C-307/22, 26.10.2023**, ECLI:EU:C:2023:811: unentgeltliche erste Kopie ohne Rücksicht auf das Motiv, Patientenakte
- **EuGH C-416/23, 09.01.2025**, ECLI:EU:C:2025:3: exzessive Anfragen erfordern Missbrauchsabsicht
- **EuGH C-203/22 (Dun & Bradstreet Austria), 27.02.2025**, ECLI:EU:C:2025:117: involvierte Logik, Geschäftsgeheimnisse
- **EuGH C-526/24 (Brillen Rottler), 19.03.2026**, ECLI:EU:C:2026:216: exzessiver Erstantrag, Schadensersatz bei Verletzung des Auskunftsrechts
- **BGH VI ZR 576/19, 15.06.2021**, ECLI:DE:BGH:2021:150621UVIZR576.19.0: Reichweite des Anspruchs, interne Vermerke
- **BGH VI ZR 330/21, 05.03.2024**, ECLI:DE:BGH:2024:050324UVIZR330.21.0: Kopie, eigene Schreiben der betroffenen Person
- **BAG 8 AZR 61/24, 20.02.2025**, ECLI:DE:BAG:2025:200225.U.8AZR61.24.0: verspätete Auskunft und Schaden

## Siehe auch

- [[gesetze/dsgvo]]
- [[gesetze/bdsg]]
- [[themen/automatisierte-entscheidung]]
- [[themen/beschaeftigtendatenschutz]]
- [[themen/verarbeitungsverzeichnis]]
- [[themen/avv-muster]]
- [[themen/datenschutzerklaerung]]
- [[themen/meldepflicht-datenpanne]]
- [[urteile/bgh-vi-zr-10-24-kontrollverlust]]
- [[behoerden/edsa-leitlinien]]
