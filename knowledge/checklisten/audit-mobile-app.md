---
aktualisiert: 2026-12-26
gilt-fuer: Mobile Apps (iOS/Android nativ, React Native, Expo, Flutter, Capacitor/Ionic)
quelle-primaer: https://www.gesetze-im-internet.de/ttdsg/__25.html
quellen-sekundaer:
  - https://www.datenschutzkonferenz-online.de/media/oh/OH_Digitale_Dienste.pdf
  - https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf
teilverifiziert-am: 2026-12-26
geltungsbereich: [DE, EU]
---

> **Haftungsausschluss: Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) erstellt. Es ist
> **keine Rechtsberatung** im Sinne des § 2 RDG. Eine Pruefung durch einen
> zugelassenen Rechtsanwalt ist zwingend, bevor eine App veroeffentlicht wird.
>
> **Stand:** 2026-12-26

# Audit-Checkliste: Mobile App (iOS / Android)

## Kurz-Ueberblick

Fuer Apps gelten dieselben Regeln wie fuer Websites, aber die Risiken liegen anders: Drittanbieter-SDKs starten oft **automatisch beim App-Start**, Geraetekennungen ersetzen Cookies, Bestellungen laufen ueber Store-Dialoge. § 25 TDDDG ist technikneutral und erfasst Apps ebenso wie Websites. Das Backend ist zusaetzlich mit [[checklisten/audit-api]] oder [[checklisten/audit-saas]] zu pruefen.

### Kurz-Scope

- [ ] Plattformen und Framework (iOS, Android, React Native, Flutter)?
- [ ] B2C, B2B oder Mixed? (BFSG, Widerruf, Kuendigungsbutton nur bei Verbrauchern)
- [ ] Zielgruppe oder tatsaechliche Nutzung durch Minderjaehrige?
- [ ] Monetarisierung: Einmalkauf, Abo, In-App-Kauf, Werbung?
- [ ] KI-Funktionen (Chatbot, Bild-/Textgenerierung)?
- [ ] Nutzerinhalte (UGC)? Dann [[gesetze/dsa]] pruefen

### Fundstellen im Code

| Datei | Prueffrage |
|-------|------------|
| `ios/**/Info.plist` | `NS*UsageDescription`-Texte, `NSUserTrackingUsageDescription`, automatische SDK-Schalter |
| `ios/**/PrivacyInfo.xcprivacy` | Angaben stimmen mit Datenschutzerklaerung ueberein? |
| `android/**/AndroidManifest.xml` | `uses-permission`, `AD_ID`, `meta-data` zur SDK-Autoinitialisierung |
| `Podfile.lock`, `build.gradle`, `package.json`, `pubspec.lock` | vollstaendige SDK-Liste einschliesslich transitiver SDKs |
| `AppDelegate`, `Application.onCreate`, `App.tsx`, `main.dart` | Was wird vor der Einwilligung initialisiert? |

## Pass 1: PII- und Berechtigungs-Inventar

- [ ] Alle Datenkategorien erfasst: Konto, Standort, Kontakte, Fotos, Mikrofon, Gesundheitsdaten (Art. 9 DSGVO), Geraetekennungen, Push-Token
- [ ] Jede Systemberechtigung ist fuer eine konkrete Funktion erforderlich (Datenminimierung, Art. 5 Abs. 1 lit. c DSGVO); ungenutzte Berechtigungen entfernt, auch von SDKs eingebrachte
- [ ] Voreinstellungen datensparsam (Art. 25 Abs. 2 DSGVO): z. B. ungefaehrer statt genauer Standort, Zugriff nur waehrend der Nutzung, Profil nicht standardmaessig oeffentlich
- [ ] Berechtigung wird erst im Nutzungskontext angefragt; App bleibt bei Ablehnung fuer die uebrigen Funktionen nutzbar
- [ ] **Systemdialog ist keine vollstaendige Einwilligung:** Betriebssystem-Freigabe allein informiert regelmaessig nicht ueber Zwecke und Empfaenger; Anforderungen aus Art. 4 Nr. 11, Art. 7 und 13 DSGVO gesondert erfuellen
- [ ] Verarbeitungen im Verarbeitungsverzeichnis erfasst, siehe [[themen/verarbeitungsverzeichnis]]
- [ ] DSFA-Schwellwertpruefung bei Standortverfolgung, Gesundheitsdaten oder Profiling dokumentiert, siehe [[themen/dsfa]]

## Pass 2: SDKs und Endgeraetezugriffe (§ 25 TDDDG)

Speichern von und Zugriff auf Informationen im Endgeraet sind nur mit Einwilligung zulaessig, ausser sie dienen allein der Nachrichtenuebertragung oder sind fuer den ausdruecklich gewuenschten Dienst **unbedingt erforderlich** (§ 25 Abs. 1, 2 TDDDG). Personenbezug ist nicht noetig.

- Die DSK nennt fuer mobile Endgeraete ausdruecklich den Zugriff auf **Hardware-Geraetekennungen, Werbe-Identifikationsnummern**, Telefonnummern, IMSI, Kontakte, Anruflisten, Bluetooth-Beacons und SMS (OH Digitale Dienste, Rn. 22).
- Nach dem EDSA kann auch ein **SDK**, das das Geraet zum Senden gespeicherter Informationen veranlasst, den Zugriffstatbestand ausloesen (Leitlinien 2/2023, Rn. 34). Nutzt eine App Schnittstellen wie Kamera, GPS oder Kontakte **rein lokal**, liegt kein Zugriff vor, solange die Information oder etwas daraus Abgeleitetes das Geraet nicht verlaesst (Rn. 44).

| SDK-Kategorie | Einordnung | Pruefung |
|---------------|-----------|----------|
| Werbung, Attribution, Retargeting (Werbe-ID) | einwilligungspflichtig | keine Initialisierung vor Opt-in |
| Produkt-Analytics, Session-Replay | in der Regel einwilligungspflichtig | Autostart deaktiviert, Masking aktiv |
| Crash-Reporting | Einzelfall: "unbedingt erforderlich" ist eng und zweckbezogen zu begruenden | keine Nutzer-ID, keine Breadcrumbs mit PII; sonst Opt-in |
| Push-Token fuer gewuenschte Funktionsnachrichten | kann erforderlich sein | Zweckbindung, kein Werbe-Mix |
| Login, Zahlung, Sicherheit | kann erforderlich sein | nur bei Nutzung der Funktion laden |

- [ ] **Einwilligung vor Initialisierung:** Solange der Dialog angezeigt wird, laden keine einwilligungspflichtigen Skripte oder Inhalte (DSK, OH Digitale Dienste, Rn. 121 f., ausdruecklich auch fuer Apps)
- [ ] Autoinitialisierung der SDKs in Manifest bzw. `Info.plist` abgeschaltet und erst nach Opt-in per Code gestartet
- [ ] Drittdienstleister einzeln benannt, Zwecke konkret (Rn. 120)
- [ ] Ablehnen auf erster Ebene, wenn der Dialog die App-Nutzung blockiert (Rn. 124); gleichwertig gestaltet
- [ ] Impressum und Datenschutzerklaerung sind trotz Dialog erreichbar (Rn. 121)
- [ ] Widerruf in den App-Einstellungen so einfach wie die Erteilung (Art. 7 Abs. 3 DSGVO); SDK wird danach wirklich gestoppt und die lokale Kennung geloescht
- [ ] Einwilligung nachweisbar mit Version und Zeitpunkt (Art. 7 Abs. 1 DSGVO)
- [ ] **Store-Tracking-Dialog (z. B. iOS ATT) ersetzt den eigenen Einwilligungsdialog nicht**, soweit er Zwecke und Empfaenger nicht vollstaendig nennt; Ablehnung dort muss im eigenen Consent-Status beruecksichtigt werden
- [ ] Netzwerkmitschnitt (Proxy) beim Erststart: vor Opt-in keine Anfragen an Werbe- oder Analytics-Hosts
- [ ] Siehe [[gesetze/tdddg]], [[themen/tracking-analytics]], [[themen/cookie-consent]]

## Pass 3: Drittland und Auftragsverarbeitung

- [ ] SDK-Liste mit Anbieter, Sitz, Rolle und Datenkategorien; Abgleich mit [[themen/tool-katalog]]
- [ ] AVV nach Art. 28 DSGVO, wo der Anbieter weisungsgebunden verarbeitet; bei gemeinsamer Festlegung von Zwecken und Mitteln Vereinbarung nach Art. 26 DSGVO, siehe [[themen/avv-muster]]
- [ ] Drittlandtransfer je SDK: Angemessenheitsbeschluss bzw. DPF-Eintrag am Audittag geprueft, sonst SCC und Transferpruefung, siehe [[themen/drittland-transfer]]
- [ ] Push-Infrastruktur (Apple, Google) und Store-Statistiken in der Datenschutzerklaerung beruecksichtigt; keine sensiblen Inhalte im Push-Payload

## Pass 4: Pflicht-Texte in App und Store-Eintrag

- [ ] **Impressum** (§ 5 Abs. 1 DDG): in der App leicht erkennbar, unmittelbar erreichbar und staendig verfuegbar, **auch ohne Login**; zusaetzlich im Store-Eintrag verlinken, siehe [[themen/impressum]]
- [ ] Impressum und Datenschutzerklaerung ohne funktionierendes Backend abrufbar (Webview-Fehlerseite vermeiden)
- [ ] **Datenschutzerklaerung** (Art. 13 DSGVO): Informationen zum Zeitpunkt der Erhebung, also bereits im Store-Eintrag und vor der Registrierung; app-spezifisch (Berechtigungen, SDKs, Geraetekennungen, Push), nicht nur Website-Text, siehe [[themen/datenschutzerklaerung]]
- [ ] Store-Datenschutzangaben, Datenschutzerklaerung und tatsaechliches SDK-Verhalten sind widerspruchsfrei; falsche Angaben koennen irrefuehrend sein (§ 5 UWG)
- [ ] **AGB/Nutzungsbedingungen** wirksam einbezogen, siehe [[themen/agb-muster]]
- [ ] Verkaeufe ueber den App-Store: Unternehmerangaben fuer die Plattform vollstaendig (Art. 30 DSA verpflichtet Online-Plattformen, sie vorab einzuholen)

## Pass 5: In-App-Kaeufe, Abos, Widerruf

- [ ] **Vertragspartner geklaert:** Schliesst der Nutzer den Vertrag mit dem App-Anbieter oder mit dem Store-Betreiber? Davon haengt ab, wen die Pflichten aus §§ 312j, 312k, 356a BGB treffen; Store-Vertragsbedingungen anwaltlich pruefen lassen
- [ ] **Button-Loesung** (§ 312j Abs. 3 BGB) bei eigenem Checkout: "zahlungspflichtig bestellen" oder entsprechend eindeutig; sonst kein Vertrag (Abs. 4). Pflichtinformationen unmittelbar davor (Abs. 2), auch auf kleinen Displays, siehe [[themen/button-loesung]]
- [ ] **Paywall:** Gesamtpreis (§ 3 PAngV), Laufzeit, Verlaengerung und Preis nach der Testphase klar erkennbar, siehe [[themen/preisangaben]]
- [ ] **Kuendigungsschaltflaeche** (§ 312k BGB): Eine Smartphone-App ist eine "Webseite" im Sinne der Norm (BGH, Urt. v. 21.10.2026, I ZR 243/25, Leitsatz 1). Hat der Nutzer ein entgeltliches Dauerschuldverhaeltnis und sind Vertraege dieser Art in der App abschliessbar, muss er dort "Vertraege hier kuendigen" mit Bestaetigungsseite und "jetzt kuendigen" staendig verfuegbar vorfinden, auch bei offline geschlossenem Vertrag (Rn. 35). Vor der Buchung muss die App sie grundsaetzlich nicht zeigen (Leitsatz 3); anders als auf einer frei zugaenglichen Website kann der Anbieter anhand der Registrierung erkennen, ob ein Vertrag besteht (Rn. 43). Auf der Website muss sie ohne vorherige Anmeldung erreichbar sein (BT-Drs. 19/30840, S. 18). Severity CRIT, wenn die Schaltflaeche Nutzern mit bestehendem Vertrag fehlt
  - Entgeltlich ist nur eine **Geldzahlung**, nicht die Ueberlassung personenbezogener Daten (Leitsatz 2)
  - **Zeitpunkt:** Die Pflicht entsteht grundsaetzlich erst nach Vertragsschluss (Leitsatz 3, Rn. 32 bis 41). Fehlt die Schaltflaeche registrierten Nutzern ohne Abo, ist das fuer sich kein Verstoss; die Klage des Verbraucherverbands blieb deshalb erfolglos. Eine an den Vertragsstatus gekoppelte Anzeige ist in der App moeglich (Rn. 43, 46). Frei zugaengliche Websites, die Bestandskunden nicht erkennen, gesondert beurteilen (Rn. 43)
- [ ] **Elektronische Widerrufsfunktion** (§ 356a BGB, seit 19.06.2026) bei Fernabsatzvertraegen ueber eine Online-Benutzeroberflaeche; dazu zaehlen laut Erwaegungsgrund 37 der RL (EU) 2023/2673 Websites und Anwendungen. "Vertrag widerrufen", danach "Widerruf bestaetigen", Eingangsbestaetigung mit Datum und Uhrzeit auf dauerhaftem Datentraeger; Severity CRIT, siehe [[themen/widerrufsbelehrung]]
- [ ] **Sofortiger Zugang zu digitalen Inhalten:** Widerrufsrecht erlischt nur bei ausdruecklicher Zustimmung, bestaetigter Kenntnis und den weiteren Voraussetzungen des § 356 Abs. 6 BGB
- [ ] **Aktualisierungen** (§ 327f BGB): Funktions- und Sicherheitsupdates fuer Verbraucher waehrend des Bereitstellungszeitraums; Plan fuer das Ende der Unterstuetzung alter OS-Versionen
- [ ] **Produkthaftung:** Software ist Produkt im Sinne des neuen ProdHaftG (§ 2 Abs. 1 Nr. 3; ausgenommen freie und Open-Source-Software, die ausserhalb einer Geschaeftstaetigkeit entwickelt oder bereitgestellt wird; in Kraft seit 09.12.2026, fuer frueher in Verkehr gebrachte Produkte gilt altes Recht, § 23). Relevant v. a. bei Gesundheits-, Steuerungs- und Datenspeicher-Apps; Haftung nicht zum Nachteil Geschaedigter abdingbar (§ 18)

## Pass 6: Push-Nachrichten und Werbung

- [ ] Funktions- und Werbe-Push als getrennte Kategorien/Kanaele umgesetzt
- [ ] **Werbe-Push nur nach vorheriger ausdruecklicher Einwilligung.** Elektronische Post umfasst nach Art. 2 Buchst. h RL 2002/58/EG jede ueber ein oeffentliches Kommunikationsnetz verschickte Text-, Ton- oder Bildnachricht, die im Netz oder Endgeraet bis zum Abruf gespeichert werden kann. Ob App-Push darunter faellt und ob dazu hoechstrichterliche Rechtsprechung vorliegt, ist hier nicht belegt <<VERIFIKATION AUSSTEHEND>>; vorsorglich § 7 Abs. 2 Nr. 2 UWG anwenden
- [ ] Betriebssystem-Freigabe fuer Mitteilungen nicht als Werbeeinwilligung werten: sie nennt den Werbezweck nicht
- [ ] Abmeldung in der App ohne Umweg; Widerspruch gegen Direktwerbung nach Art. 21 Abs. 2 DSGVO wirkt auch fuer Push
- [ ] Werbung in der App erkennbar, siehe [[themen/werbekennzeichnung]]
- [ ] Siehe [[themen/email-marketing]], [[gesetze/uwg]]

## Pass 7: Kinder und Jugendliche

- [ ] Einwilligung in Datenverarbeitung bei Diensten, die Kindern direkt angeboten werden: unter **16 Jahren** nur durch oder mit Zustimmung der Sorgeberechtigten; angemessene Anstrengungen zur Pruefung (Art. 8 Abs. 1, 2 DSGVO). Andere Mitgliedstaaten koennen die Grenze bis 13 Jahre senken
- [ ] Datenschutzhinweise kindgerecht formuliert (Art. 12 Abs. 1 DSGVO)
- [ ] In-App-Kaeufe Minderjaehriger: ohne Einwilligung der gesetzlichen Vertreter schwebend unwirksam (§§ 107, 108 BGB); Kaufsperre vorsehen
- [ ] Keine unmittelbare Kaufaufforderung an Kinder (Anhang Nr. 28 zu § 3 Abs. 3 UWG), z. B. "Hol dir jetzt die Muenzen!" im Kinderspiel
- [ ] Online-Plattform-Funktionen: geeignete Schutzmassnahmen (Art. 28 Abs. 1 DSA) und keine Profiling-Werbung bei hinreichender Gewissheit der Minderjaehrigkeit (Abs. 2); Kleinst- und Kleinunternehmen ausgenommen (Art. 19 DSA)

## Pass 8: Barrierefreiheit (BFSG)

- [ ] **Anwendungsbereich:** Dienstleistungen im elektronischen Geschaeftsverkehr erfassen ausdruecklich Anwendungen auf Mobilgeraeten im Hinblick auf den Abschluss eines Verbrauchervertrags (§ 2 Nr. 26 BFSG). Kleinstunternehmen sind bei Dienstleistungen ausgenommen (§ 3 Abs. 3 BFSG)
- [ ] App wahrnehmbar, bedienbar, verstaendlich und robust (§ 12 Nr. 3 BFSGV nennt mobile Apps); Login, Sicherheits- und Zahlungsfunktionen ebenso (§ 19 BFSGV)
- [ ] VoiceOver und TalkBack: Labels, Fokusreihenfolge, Statusmeldungen (`accessibilityLabel`, `contentDescription`, `Semantics`)
- [ ] Dynamische Schriftgroesse ohne abgeschnittene Inhalte, Kontrast, ausreichend grosse Ziele, keine reine Gestenbedienung
- [ ] Consent-Dialog und Paywall mit Screenreader bedienbar
- [ ] Informationen zur Barrierefreiheit nach § 14 Abs. 1 Nr. 2 i. V. m. Anlage 3 Nr. 1 BFSG bereitgestellt
- [ ] Bussgeld bis 100.000 EUR in den Faellen des § 37 Abs. 2 BFSG; siehe [[gesetze/bfsg]], [[themen/barrierefreiheit]]

## Pass 9: KI-Funktionen

- [ ] Chatbot oder Sprachassistent: Hinweis auf KI spaetestens bei der ersten Interaktion, klar und barrierefrei (Art. 50 Abs. 1, 5 KI-VO, anwendbar seit 02.08.2026)
- [ ] Bild-, Audio-, Video- oder Textgenerierung: maschinenlesbare Markierung durch den **Anbieter** des KI-Systems (Art. 50 Abs. 2); die Uebergangsfrist fuer vor dem 02.08.2026 in Verkehr gebrachte Systeme endete am 02.12.2026 (Art. 111 Abs. 4)
- [ ] Deepfakes offengelegt (Art. 50 Abs. 4)
- [ ] API-Schluessel des KI-Anbieters nicht im App-Paket; Aufruf ueber eigenes Backend, siehe [[checklisten/audit-api]]
- [ ] Siehe [[themen/ki-transparenz]], [[gesetze/ai-act]]

## Pass 10: Sicherheit, Kontoloeschung, Retention

- [ ] Keine Secrets im App-Paket (extrahierbar); Tokens in Keychain bzw. Keystore, nicht in `AsyncStorage`/`SharedPreferences`
- [ ] TLS erzwungen, keine Ausnahmen in `NSAppTransportSecurity` oder `usesCleartextTraffic`
- [ ] Lokale Datenbank und Backups: sensible Daten verschluesselt bzw. vom Cloud-Backup ausgenommen (Art. 32 DSGVO), siehe [[themen/tom]]
- [ ] **Kontoloeschung** in der App auffindbar; loescht serverseitig und bei Auftragsverarbeitern, nicht nur lokal (Art. 17 DSGVO). Der Verantwortliche hat die Rechteausuebung zu erleichtern (Art. 12 Abs. 2) und innerhalb eines Monats zu informieren (Art. 12 Abs. 3)
- [ ] Kontoloeschung und Abo getrennt erklaert: Loeschen des Kontos beendet ein Store-Abo nicht zwangslaeufig; Weg zur Abo-Kuendigung anzeigen
- [ ] Aufbewahrungspflichtige Daten gesperrt statt geloescht, siehe Pass 8 in [[checklisten/audit-saas]]
- [ ] Datenexport (Art. 15, 20 DSGVO) angeboten
- [ ] Meldeprozess fuer Datenpannen umfasst SDK-Anbieter und verlorene Signaturschluessel, siehe [[themen/meldepflicht-datenpanne]]

## Store-Richtlinien (KEINE Rechtsquelle)

> Die folgenden Punkte sind **private Vertragsbedingungen** von Apple und Google, kein Gesetz. Ein Verstoss fuehrt zu Ablehnung oder Entfernung, nicht zu einem Bussgeld. Umgekehrt bedeutet eine Store-Freigabe keine Rechtskonformitaet. Abgerufen am 2026-12-25.

- **Apple App Review Guidelines** (https://developer.apple.com/app-store/review/guidelines/): Link zur Datenschutzerklaerung in App und Store-Eintrag (5.1.1(i)), Kontoloeschung in der App bei Kontoerstellung (5.1.1(v)), Offenlegung und Erlaubnis vor Weitergabe an Dritte einschliesslich Dritt-KI sowie Tracking nur ueber App Tracking Transparency (5.1.2(i)), Werbe-Push nur nach ausdruecklichem Opt-in (4.5.4)
- **Google Play, Kontoloeschung** (https://support.google.com/googleplay/android-developer/answer/13327111): Loeschweg in der App **und** ueber einen Weblink
- **Google Play, Datensicherheit** (https://support.google.com/googleplay/android-developer/answer/10787469): Formular fuer alle Apps, einschliesslich der durch SDKs erhobenen Daten; Link zur Datenschutzerklaerung

Wird die App abgelehnt oder entfernt, koennen dem Anbieter Rechte aus Art. 4 und 11 P2B-VO zustehen, siehe [[gesetze/p2b-vo]].

## Typische Findings

### CRIT

- Kuendigungsschaltflaeche fehlt in der App fuer Nutzer mit bestehendem kostenpflichtigem Abo (§ 312k BGB; BGH I ZR 243/25, Leitsaetze 1 und 3)
- Widerrufsfunktion fehlt bei Vertragsschluss in der App (§ 356a BGB)
- Werbe- oder Tracking-SDK sendet Werbe-ID vor Einwilligung (§ 25 Abs. 1 TDDDG)
- Impressum fehlt in der App (§ 5 DDG)
- Gesundheitsdaten an Analytics- oder Werbe-SDK uebermittelt (Art. 9 DSGVO)

### HIGH

- Datenschutzerklaerung nennt SDKs nicht oder widerspricht den Store-Angaben
- Werbe-Push ohne gesonderte Einwilligung
- Berechtigungen ohne Funktionsbezug (Kontakte, genauer Standort)
- Kontoloeschung nur per E-Mail oder nur lokal wirksam
- API-Schluessel im App-Paket mit Zugriff auf Kundendaten
- BFSG-pflichtige App nicht mit Screenreader bedienbar
- KI-Chat ohne Hinweis (Art. 50 Abs. 1 KI-VO; Geldbusse nach Art. 99 Abs. 4 Buchst. g)

### MED

- Crash-Reporting mit Nutzer-ID ohne dokumentierte Begruendung
- Impressum oder Datenschutzerklaerung nur nach Login erreichbar

### LOW

- Generische Berechtigungstexte ("App benoetigt Zugriff")
- Store-Eintrag ohne Impressumslink, obwohl in der App vorhanden

## Siehe auch

- [[gesetze/dsgvo]]
- [[gesetze/tdddg]]
- [[gesetze/ddg]]
- [[gesetze/bgb-agb]]
- [[gesetze/uwg]]
- [[gesetze/bfsg]]
- [[gesetze/ai-act]]
- [[gesetze/dsa]]
- [[gesetze/p2b-vo]]
- [[themen/tracking-analytics]]
- [[themen/cookie-consent]]
- [[themen/datenschutzerklaerung]]
- [[themen/impressum]]
- [[themen/button-loesung]]
- [[themen/widerrufsbelehrung]]
- [[themen/drittland-transfer]]
- [[themen/barrierefreiheit]]
- [[themen/ki-transparenz]]
- [[themen/tool-katalog]]
- [[checklisten/audit-saas]]
- [[checklisten/audit-api]]

## Aenderungsvermerk

- **2026-12-26**: Korrekturen aus unabhaengiger Zweitpruefung: § 312k BGB nach BGH I ZR 243/25 (Leitsaetze 1 bis 3 und Rn. 43, Volltext gelesen) und BT-Drs. 19/30840, S. 18, Open-Source-Ausnahme im ProdHaftG, KI-Hinweis auf HIGH, Verifikationsmarker zu Werbe-Push gesetzt; Datei daher nur noch teilverifiziert.
