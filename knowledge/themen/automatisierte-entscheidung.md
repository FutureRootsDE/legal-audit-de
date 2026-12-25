---
aktualisiert: 2026-12-26
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:02016R0679-20160504
quellen-sekundaer:
  - https://www.gesetze-im-internet.de/bdsg_2018/__37a.html
  - https://www.recht.bund.de/bgbl/1/2026/139/VO.html
  - https://www.datenschutzkonferenz-online.de/media/dskb/20261126_Beschluss_DSK_Anwendungsbereich-neuer-37a-BDSG-bei-Scoring-Sachverhalten.pdf
  - https://ec.europa.eu/newsroom/article29/items/612053/en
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
> **Stand:** 2026-12-26

# Automatisierte Entscheidung, Profiling und Scoring (Art. 22 DSGVO)

## Kurz-Überblick

Art. 22 Abs. 1 DSGVO verbietet grundsätzlich Entscheidungen, die **ausschließlich** auf automatisierter Verarbeitung beruhen und gegenüber der Person **rechtliche Wirkung** entfalten oder sie **in ähnlicher Weise erheblich beeinträchtigen**. Ausnahmen bestehen bei Vertragserforderlichkeit, gesetzlicher Erlaubnis und ausdrücklicher Einwilligung, jeweils mit Schutzmaßnahmen. In Deutschland gilt für Scoring seit **20.11.2026** der neue **§ 37a BDSG**; § 31 BDSG ist weggefallen. Betroffen sind im Code vor allem automatische Ablehnungen, Kontosperren, Bonitätsprüfungen im Checkout und Bewerberfilter.

## Kernaussagen

### Tatbestand (Art. 22 Abs. 1)

Drei Voraussetzungen müssen zusammen vorliegen (EuGH C-634/21, Rn. 43):

1. **Entscheidung.** Der Begriff ist weit. Erfasst sein kann schon die Berechnung eines Wahrscheinlichkeitswerts (Rn. 46).
2. **Ausschließlich automatisiert**, einschließlich Profiling.
3. **Rechtliche Wirkung oder ähnlich erhebliche Beeinträchtigung.** Erwägungsgrund 71 nennt die automatische Ablehnung eines Online-Kreditantrags und Online-Einstellungsverfahren ohne jegliches menschliche Eingreifen.

Die Norm enthält ein **grundsätzliches Verbot**, das die Person nicht erst geltend machen muss (Rn. 52). Das unterscheidet sie von einem bloßen Widerspruchsrecht.

**Profiling** (Art. 4 Nr. 4 DSGVO) ist die automatisierte Bewertung persönlicher Aspekte. Es fällt nur unter Art. 22, wenn darauf eine Entscheidung mit erheblicher Wirkung beruht. Andernfalls gelten die allgemeinen Regeln, insbesondere Art. 5, 6 und 21.

**Scheinbeteiligung hilft nicht.** Die Leitlinien WP 251 rev.01 verlangen eine bedeutsame menschliche Aufsicht durch jemanden mit Befugnis und Kompetenz zur Änderung der Entscheidung. Wer automatisch erzeugte Profile routinemäßig ohne tatsächlichen Einfluss übernimmt, entscheidet weiterhin ausschließlich automatisiert.

### Scoring durch Dritte

Der Score einer Auskunftei ist **selbst** eine automatisierte Entscheidung, wenn das Handeln des Dritten **maßgeblich** von ihm abhängt (EuGH C-634/21, Tenor). Die Aufteilung „Dienst A berechnet, Shop B entscheidet" beseitigt Art. 22 also nicht.

Der BGH hat das am 21.10.2026 fortgeführt (I ZR 227/25): Die Darlegungs- und Beweislast für die Voraussetzungen des Anspruchs aus Art. 15 Abs. 1 lit. h trägt die betroffene Person, die Anforderungen sind aber nicht hoch. Trägt sie eine Score-Übermittlung und eine zeitlich damit zusammenhängende nachteilige Vertragsentscheidung vor und beweist dies nötigenfalls, besteht eine tatsächliche Vermutung, dass die Entscheidung maßgeblich auf dem Score beruht (Leitsatz 3).

### Ausnahmen (Art. 22 Abs. 2) und Schutzmaßnahmen

| Ausnahme | Voraussetzung | Schutzmaßnahmen |
|----------|---------------|-----------------|
| lit. a Vertrag | **erforderlich** für Abschluss oder Erfüllung des Vertrags zwischen Person und Verantwortlichem | Art. 22 Abs. 3 |
| lit. b Rechtsvorschrift | Erlaubnis im Unionsrecht oder nationalen Recht | in der Vorschrift selbst |
| lit. c Einwilligung | **ausdrückliche** Einwilligung | Art. 22 Abs. 3 |

Mindestschutz nach Abs. 3: Eingreifen einer Person seitens des Verantwortlichen, Darlegung des eigenen Standpunkts, Anfechtung der Entscheidung. Erwägungsgrund 71 nennt zusätzlich die Erläuterung der Entscheidung und sagt, dass eine solche Maßnahme kein Kind betreffen sollte.

**Besondere Kategorien (Abs. 4):** Entscheidungen dürfen nicht auf Daten nach Art. 9 Abs. 1 beruhen, außer bei Art. 9 Abs. 2 lit. a oder g und angemessenen Schutzmaßnahmen.

Eine Ausnahme nach Art. 22 Abs. 2 ersetzt nicht die **Rechtsgrundlage nach Art. 6** und die Grundsätze des Art. 5 (EuGH C-634/21, Rn. 67 f.).

### § 37a BDSG (Scoring), in Kraft seit 20.11.2026

Eingefügt durch Art. 3 des Gesetzes vom 12.05.2026 (BGBl. 2026 I Nr. 139, verkündet am 18.05.2026; Inkrafttreten nach Art. 16 Abs. 1). Dasselbe Gesetz hat § 31 BDSG aufgehoben.

- **Anwendungsbereich (Abs. 1):** Erstellung **oder Verwendung** von Wahrscheinlichkeitswerten über (Nr. 1) ein bestimmtes zukünftiges Verhalten zum Zweck der Entscheidung über Begründung, Durchführung oder Beendigung eines Vertragsverhältnisses mit der Person oder (Nr. 2) Zahlungsfähigkeit und Zahlungswilligkeit durch Auskunfteien unter Einbeziehung von Informationen über Forderungen. Auch eigenes Scoring eines Shops oder SaaS kann unter Nr. 1 fallen.
- **Verbotene Eingangsdaten (Abs. 2 Nr. 1):** besondere Kategorien nach Art. 9 Abs. 1 DSGVO; Alter, Geschlecht, Name; Daten aus der Nutzung sozialer Netzwerke; Zahlungseingänge und Zahlungsausgänge auf und von Bankkonten; **Anschriftendaten**.
- **Weitere Schranken (Abs. 2 Nr. 2, 3):** keine Minderjährigen; nachweisbare Erheblichkeit nach wissenschaftlich anerkanntem mathematisch-statistischem Verfahren; keine Nutzung der Werte für andere Zwecke.
- **Forderungen (Abs. 3):** Auskunfteien dürfen offene Forderungen nur in den dort genannten Fällen berücksichtigen, etwa bei Titulierung, ausdrücklichem Anerkenntnis oder nach zwei schriftlichen Mahnungen mit Vorabhinweis und ohne Bestreiten.
- **Auskunft auf Antrag (Abs. 4):** Wer Werte erstellt, teilt innerhalb der Frist des Art. 12 Abs. 3 DSGVO mit: genutzte Daten und Kriterien, Gewichtung der einflussreichsten Kriterien, Aussagekraft des konkreten Werts, erstellte Werte und Empfänger. Die nötigen Informationen sind **ein Jahr** zu speichern.
- **Rechte (Abs. 5):** Anfechtung, Darlegung des Standpunkts und Entscheidung einer natürlichen Person.

**Einordnung der DSK (Beschluss vom 26.11.2026):** § 37a BDSG ist nur eine Ausnahme vom Verbot des Art. 22 Abs. 1 DSGVO und **keine Rechtsgrundlage**. Es bleibt bei Art. 6 Abs. 1 DSGVO. Die Wertungen aus § 37a Abs. 2 und 3 sollen bei Scoring außerhalb von Art. 22 in Interessenabwägung und Erforderlichkeitsprüfung einfließen. Eigene Ableitung dieses Workspace, nicht Aussage der DSK: Anschrift oder Alter als Score-Merkmal sind auch bei „nur vorbereitenden" Scores ein Finding.

Daneben erlaubt **§ 37 BDSG** bestimmte automatisierte Entscheidungen bei der Leistungserbringung nach einem Versicherungsvertrag.

### Transparenz

- **Vorab:** Art. 13 Abs. 2 lit. f und Art. 14 Abs. 2 lit. g DSGVO verlangen Angaben über das Bestehen der automatisierten Entscheidungsfindung, aussagekräftige Informationen über die involvierte Logik sowie Tragweite und angestrebte Auswirkungen.
- **Auf Antrag:** Art. 15 Abs. 1 lit. h gibt ein echtes Recht auf Erläuterung von Funktionsweise und Ergebnis (EuGH C-203/22, Rn. 57). Zu beschreiben ist, welche Daten auf welche Art verwendet wurden (Rn. 61). **Weder** eine komplexe Formel **noch** die Beschreibung jedes Rechenschritts genügt (Rn. 59). Hilfreich kann die Angabe sein, in welchem Maß abweichende Daten zu einem anderen Ergebnis geführt hätten (Rn. 62).
- **Geschäftsgeheimnis:** kein pauschaler Ablehnungsgrund. Die angeblich geschützten Informationen sind der Aufsichtsbehörde oder dem Gericht zur Abwägung vorzulegen (Tenor 2).
- **Personalisierte Preise:** Bei Fernabsatzverträgen mit Verbrauchern ist nach Art. 246a § 1 Abs. 1 Satz 1 Nr. 6 EGBGB gegebenenfalls darauf hinzuweisen, dass der Preis auf der Grundlage einer automatisierten Entscheidungsfindung personalisiert wurde. Das gilt unabhängig davon, ob Art. 22 DSGVO erfüllt ist.

### Verhältnis zum AI Act

Beide Regelwerke gelten nebeneinander; Details und Geltungsbeginn in [[gesetze/ai-act]].

- **Hochrisiko (Anhang III):** unter anderem Einstellung und Auswahl, Sichten oder Filtern von Bewerbungen (Nr. 4 lit. a), Leistungsbewertung und Kündigung (Nr. 4 lit. b), Kreditwürdigkeitsprüfung und Bonitätsbewertung, ausgenommen Systeme zur Aufdeckung von Finanzbetrug (Nr. 5 lit. b). Die Hochrisiko-Pflichten aus Kapitel III Abschnitte 1 bis 3 gelten dafür ab **02.12.2027** (Art. 113 Abs. 3 lit. c KI-VO i. d. F. der VO (EU) 2026/1744).
- **Menschliche Aufsicht (Art. 14, Art. 26 Abs. 2 KI-VO):** Vorgabe für Gestaltung und Betrieb des Systems. Sie ersetzt nicht das Recht der einzelnen Person auf Eingreifen nach Art. 22 Abs. 3 DSGVO.
- **Recht auf Erläuterung (Art. 86 KI-VO):** gegenüber dem Betreiber bei Entscheidungen auf Grundlage bestimmter Anhang-III-Systeme; gilt nur, soweit das Recht nicht anderweitig im Unionsrecht festgelegt ist (Abs. 3). Art. 86 fällt unter keine Ausnahme des Art. 113 und gilt damit nach dem Wortlaut seit **02.08.2026** (konsolidierte Fassung CELEX 02024R1689-20260727). Eigene Auslegung dieses Workspace, nicht belegt: Weil Art. 86 an die Hochrisiko-Einstufung anknüpft und diese für Anhang III erst ab 02.12.2027 gilt, ließe sich eine praktische Anwendbarkeit erst ab dann vertreten. Vorsorglich vom früheren Datum ausgehen und anwaltlich klären. Art. 15 Abs. 1 lit. h DSGVO gilt bereits heute.

## Typische Fallstricke in Codebases

- **Harte Schwelle im Code:** `if (score < X) reject()` ohne Zwischenstatus, ohne Prüfqueue, ohne Benachrichtigung.
- **Bonitätsabfrage im Checkout:** Rechnungskauf verschwindet kommentarlos. Ob die Beeinträchtigung erheblich ist, hängt vom Einzelfall ab, insbesondere von verfügbaren Alternativen. Rechtsgrundlage, Hinweis und Einspruchsweg sind in jedem Fall zu prüfen.
- **Betrugserkennung sperrt Konten:** Erwägungsgrund 71 nennt Betrugsüberwachung nur im Zusammenhang mit einer ausdrücklichen gesetzlichen Zulassung. Ein pauschales „dient der Sicherheit" genügt nicht als Ausnahme.
- **LLM als Entscheider:** Das Modell liefert „geeignet/ungeeignet" und der Workflow setzt es direkt um.
- **Freigabe-Button als Feigenblatt:** Sammelfreigabe ohne Einsicht in die Gründe.
- **PLZ oder Alter als Merkmal** im Risikomodell: Konflikt mit § 37a Abs. 2 Nr. 1 BDSG.
- **Keine Versionierung:** Modell, Schwelle und Eingangsdaten zum Entscheidungszeitpunkt sind nicht mehr rekonstruierbar, Auskunft also unmöglich.

## Prüfpunkte im Audit

- [ ] **Inventar:** Wo entscheidet Code über Personen? Suchbegriffe: `score`, `risk`, `reject`, `ban`, `block`, `eligib`, `fraud`, `credit`, `rank`, `threshold`.
- [ ] **Automatische Ablehnung oder Sperrung:** Wirkung auf die Person, Benachrichtigung, Einspruch, Frist bis zur Prüfung.
- [ ] **Preisbildung:** personalisierte Preise, verwendete Merkmale, Hinweis vor Vertragsschluss.
- [ ] **Betrugserkennung:** Eingriffstiefe (Zusatzprüfung statt Sperre), Fehlerquote, Rückweg für Betroffene.
- [ ] **Bonitätsabfrage:** Zeitpunkt (erst bei Wahl eines riskanten Zahlungsmittels), Rechtsgrundlage, Auskunftei benannt, übermittelte Merkmale, § 37a BDSG eingehalten.
- [ ] **Bewerberfilter:** K.-o.-Kriterien und KI-Ranking, siehe [[themen/beschaeftigtendatenschutz]].
- [ ] **Ausnahme und Rechtsgrundlage:** Art. 22 Abs. 2 **und** Art. 6 je Entscheidung dokumentiert; bei Art.-9-Daten zusätzlich Abs. 4.
- [ ] **Menschliche Überprüfung:** Rolle mit Befugnis zum Überstimmen, Sicht auf Daten und Gründe, dokumentiertes Ergebnis. Quote der Abweichungen auswerten; nahe null spricht für Scheinbeteiligung.
- [ ] **Transparenztexte:** Datenschutzerklärung enthält Logik, Tragweite und Auswirkungen in verständlicher Form.
- [ ] **Nachvollziehbarkeit:** Eingangsdaten, Modellversion, Schwelle und Hauptgründe je Entscheidung; bei Scoring Jahresfrist des § 37a Abs. 4 Satz 2 BDSG.
- [ ] **DSFA:** Art. 35 Abs. 3 lit. a DSGVO prüfen, siehe [[themen/dsfa]].

Severity-Orientierung (Einschätzung dieses Workspace): erhebliche Entscheidung ohne Ausnahme oder ohne menschliche Überprüfung = CRIT bis HIGH; fehlende Angaben zur Logik = HIGH; fehlende Versionierung = MED.

## Relevanz für Codebase-Typen

- **Next.js SaaS:** Kontosperren, Missbrauchserkennung, Scoring-Funktionen für Kunden. Als Anbieter die Kunden in die Lage versetzen, Eingriff und Auskunft zu leisten.
- **Landingpage:** Lead-Scoring ist meist Profiling ohne erhebliche Wirkung; Transparenz trotzdem prüfen.
- **n8n:** KI-Knoten mit direkter Folgeaktion; vor erheblichen Aktionen einen Freigabeschritt einbauen.
- **E-Commerce:** Bonität, Betrug, Zahlungsarten-Steuerung, dynamische Preise, Retourensperren.
- **Content/Blog:** selten relevant; Moderationssperren prüfen.

## Behörden-Hinweise

- **Art.-29-Gruppe WP 251 rev.01**, zuletzt angenommen am 06.02.2018: Leitlinien zu automatisierten Entscheidungen im Einzelfall und Profiling; vom EuGH in C-203/22 (Rn. 60) herangezogen.
- **DSK-Beschluss vom 26.11.2026** zum Anwendungsbereich des § 37a BDSG.
- **Reformstand:** Der Kommissionsvorschlag COM(2025) 837 vom 19.11.2025 will Art. 22 Abs. 1 und 2 DSGVO neu fassen. Er ist am 2026-12-25 nicht angenommen; es gilt die bisherige Fassung.

## Zitierbare Urteile

- **EuGH C-634/21 (SCHUFA Holding, Scoring), 07.12.2023**, ECLI:EU:C:2023:957: Score als automatisierte Entscheidung, grundsätzliches Verbot
- **EuGH C-203/22 (Dun & Bradstreet Austria), 27.02.2025**, ECLI:EU:C:2025:117: Erläuterung der involvierten Logik, Geschäftsgeheimnisse
- **BGH I ZR 227/25 (Auskunftspflicht der SCHUFA), 21.10.2026**, ECLI:DE:BGH:2026:211026UIZR227.25.0: Voraussetzungen und Beweislast bei Art. 15 Abs. 1 lit. h DSGVO; Zurückverweisung an das Berufungsgericht

## Siehe auch

- [[gesetze/dsgvo]]
- [[gesetze/bdsg]]
- [[gesetze/ai-act]]
- [[themen/auskunftsanspruch]]
- [[themen/beschaeftigtendatenschutz]]
- [[themen/dsfa]]
- [[themen/ki-transparenz]]
- [[themen/datenschutzerklaerung]]
- [[themen/preisangaben]]

## Aenderungsvermerk

- **2026-12-26**: Geltungsbeginn von Art. 86 KI-VO am Wortlaut des Art. 113 gefasst; eigene Ableitungen als solche gekennzeichnet.
