# Changelog

Alle nennenswerten Aenderungen am Plugin **legal-audit-de** werden in diesem Dokument festgehalten. Format orientiert sich an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionierung nach [Semantic Versioning](https://semver.org/lang/de/).

> **Disclaimer:** Saemtliche KB-Inhalte stellen **keine Rechtsberatung** im Sinne des § 2 RDG dar. Sie dienen der technischen Vorbereitung einer anwaltlichen Pruefung. Eine abschliessende Pruefung durch einen zugelassenen Fachanwalt fuer IT-Recht ist zwingend erforderlich.

---

## [1.6.0] (2026-12-26)

Minor-Release: Hooks arbeiten im installierten Plugin zuverlässig, neun neue KB-Dateien, Release-Gate in der CI.

### Behoben

- **Hooks:** Knowledge Base und Trigger kommen immer aus dem Plugin-Ordner, nie aus dem Projekt des Nutzers. Bisher suchten die Hooks beides unter `CLAUDE_PROJECT_DIR` und fanden im installierten Plugin nichts. Pfade außerhalb der Knowledge Base werden abgewiesen, und keine Umgebungsvariable kann den Plugin-Ordner der Hooks umlenken (`LEGAL_AUDIT_PLUGIN_ROOT` gilt nur für die Skripte).
- **Hook-Ausgabe:** `prompt_submit.py` gibt höchstens 9.000 Zeichen aus (Pfad, Prüfstand und Auszug für bis zu 4 Dateien, weitere Treffer als Pfadliste), `session_start.py` hält den INDEX unter 9.500 Zeichen. Claude Code lagert längere Ausgaben aus und zeigt nur eine Vorschau.
- **`post_write.py`:** Warnungen erreichen Claude jetzt als JSON-Ausgabe; `knowledge/`, `templates/` und `audits/` werden nur in legal-audit-de-Arbeitsumgebungen geprüft. Finding-IDs werden als ganze Tokens verglichen, `F-100` und `F-1000` gelten nicht mehr als doppelt.
- **Befehle, Agents und Skills:** Skripte und Vorlagen werden über `${CLAUDE_PLUGIN_ROOT}` adressiert. Agents nutzen den Modell-Alias `opus` statt fester Modell-IDs.
- **`audit-compare.py`:** vergleicht nur Audits mit exakt demselben Projektnamen und nie mit der Kopie des laufenden Audits; `--exclude <archivordner>` benennt diese Kopie ausdrücklich. Finding-IDs mit mehr als drei Ziffern werden erkannt.
- **`legal-status.py`:** veraltet ist eine Datei, deren `verifiziert-am` älter als 90 Tage ist, fehlt oder ungültig ist (dieselbe Grenze wie in `kb-freshness.py`); Teilverifikationen werden zusätzlich ausgewiesen.
- **Zitatprüfung:** `§§`-Aufzählungen und BGH-Aktenzeichen ohne Senatszahl werden erkannt; leere API-Antworten und HTTP 404 gelten als Fehler. Mehrdeutige Zahlen in `§§`-Listen erhalten den neuen Status `NORM_AMBIGUOUS`: gemeldet, nicht nachgeschlagen, auch unter `--strict` kein Fehler. Ersetzte Aktenzeichen in Korrekturvermerken („statt …“) werden zuverlässiger erkannt.
- **Anwalts-Briefing:** Roh-HTML aus den Audit-Dateien wird gefiltert, die HTML-Datei hat eine Content Security Policy. Links mit Leerzeichen im Pfad bleiben gültig.
- **Pre-Commit-Hook für Zielprojekte:** Das Audit-Alter stammt aus dem Datum im Audit statt aus dem Änderungsdatum der Datei.
- **Codex-Agents:** Der Modellhinweis (`model_note`) erscheint wieder.
- **Ohne Home-Verzeichnis:** `session_start.py` liefert den INDEX auch dann, wenn sich kein Home-Verzeichnis ermitteln lässt; `legal-audit-pro-mode.py` meldet den Fehler verständlich statt mit einem Traceback.

### Neu

- **`scripts/legal_paths.py`:** gemeinsame Pfadlogik; das Audit-Archiv liegt außerhalb des Plugin-Cache (`LEGAL_AUDIT_HOME` als absoluter Pfad, vorhandener Ordner `audits/`, `CLAUDE_PLUGIN_DATA`, sonst `~/.legal-audit-de/audits`).
- **`scripts/kb-freshness.py`** und Workflow `kb-freshness.yml`: meldet wöchentlich KB-Dateien, deren Verifikation fällig ist.
- **Trigger:** 65 Muster, enger gefasst und gegen Fehlalarme getestet; jede KB-Datei ist erreichbar. Hooks sind auch im Clone-Modus registriert und 10 Sekunden lang je Sitzung und Prompt gegen doppelte Ausgaben geschützt; der Ordner für die Markerdateien wird nicht genutzt, wenn er eine Verknüpfung ist oder einem anderen Nutzer gehört. Erkannt werden auch „Kündigungsbutton“, „Kündigungsschaltfläche“, § 312a bis § 312m BGB, „Recht auf Auskunft“, „Haftung für Softwarefehler“ und „API rechtlich prüfen“; das englische Wort „legal“ allein lädt die Checklisten für Mobile App und API nicht mehr.
- **Codebase-Typen:** Mobile App und API/Backend werden erkannt und mit eigener Checkliste geprüft.
- **`/legal-update`** weist im installierten Plugin darauf hin, dass Änderungen im Plugin-Cache landen.
- **CI:** Release-Gate (Tests, Sync-Checks, Tag gleich Version), Actions per Commit-SHA gepinnt, Tests auf Ubuntu und Windows, Job „Plugin im Fremdprojekt“, `.gitattributes` für einheitliche Zeilenenden. Eine unlesbare oder fehlende Knowledge Base lässt den Platzhalter-Scan scheitern.

### Wissensdatenbank

- **Neue Dateien:** `gesetze/cra.md` (VO (EU) 2024/2847), `gesetze/produkthaftung.md` (ProdHaftG 2026), `gesetze/p2b-vo.md` (VO (EU) 2019/1150), `themen/auskunftsanspruch.md`, `themen/automatisierte-entscheidung.md`, `themen/beschaeftigtendatenschutz.md`, `checklisten/audit-mobile-app.md`, `checklisten/audit-api.md` und die englische Kurzübersicht `en/SUMMARY.md`.
- **Rechtsstand 2026-12-25 in 26 Bestandsdateien:** KI-VO-Fristen zum 02.12.2026 als eingetreten gefasst, BGH VI ZR 97/22, EuGH C-655/23 und C-703/25 P, Art. 30 Abs. 5 DSGVO als unterzeichnet und noch nicht im Amtsblatt veröffentlicht (Prüfstand 2026-12-26), tote Links behoben.
- **Weitere Korrekturen:** § 37a BDSG und Wegfall von § 31 BDSG, Fassungsangabe zum BSIG (zuletzt geändert durch BGBl. 2026 I Nr. 364, in Kraft seit 03.12.2026; zwei offene Punkte dazu tragen Verifikationsmarker), Datum der EDSA-Leitlinien 01/2022, Querverweise auf die neuen Dateien.
- **Kündigungsschaltfläche (§ 312k BGB), Korrektur eines Fehlers, der schon in v1.5.1 stand:** Nach BGH I ZR 243/25 (Leitsatz 3) entsteht die Pflicht grundsätzlich erst nach Vertragsschluss. Auf der Website muss die Schaltfläche nach der Gesetzesbegründung (BT-Drs. 19/30840, S. 18) ohne vorherige Anmeldung erreichbar sein. Berichtigt in `themen/button-loesung.md`, `gesetze/bgb-agb.md` und den Checklisten.
- **Weitere Korrekturen aus unabhängiger Zweitprüfung:** CRA (Open-Source-Ausnahme nach Art. 32 Abs. 5, Berichtigungen der deutschen Fassung, Eigenmarken, Verbandsklagen), § 20 Abs. 3 ProdHaftG, BGH VI ZR 97/22, Reichweite des künftigen Art. 30 Abs. 5 DSGVO.
- **Bestand:** 74 Dateien plus `INDEX.md`, 57 offene Verifikationsmarker in 38 Dateien.

### Verhaltensänderungen

- **`/legal-client-test`, Prüfkatalog 2026.12-1:** SHOP-05 (Kündigungsschaltfläche) ergibt höchstens einen Hinweis mit Prüffrage, weil die passive Prüfung nur öffentliche Seiten ohne Anmeldung sieht. Angefangene Läufe mit Katalog 2026.11-1 nimmt das Skript nicht mehr an; bitte neu starten.
- `LEGAL_AUDIT_HOME` wirkt nur als absoluter Pfad; ein relativer wird mit Warnung ignoriert.
- Der UserPromptSubmit-Hook zeigt Auszüge statt ganzer KB-Dateien. Den Volltext lädt Claude per Read oder `/legal-kb`.
- Bilder erscheinen im Anwalts-Briefing als Text.
- Neue Exit-Codes: `verify-citations.py --strict` endet mit 4, wenn Zitate nicht prüfbar waren; `find-placeholders.py` endet mit 1 bei unlesbaren Dateien und mit 2 bei fehlender oder leerer Knowledge Base.
- Die Check-Namen in GitHub tragen bei Jobs mit Matrix den Zusatz des Betriebssystems, etwa `(ubuntu-latest)`. Regeln für geschützte Branches müssen angepasst werden.
- Die Shell-Wrapper der Hooks (`.sh`) sind entfernt.

### Bekannte Grenzen

- In einer echten Sitzung getestet: Claude Code 2.1.358 unter Windows, Plugin per `--plugin-dir` in einem leeren Projekt geladen; SessionStart und UserPromptSubmit liefern Kontext.
- Nicht getestet: die Installation über den Marketplace, echte Sitzungen unter macOS und Linux (die Hook-Tests liefen in einem Linux-Container), die Workflows `release.yml` und `kb-freshness.yml` (`validate.yml` lief im Pull Request auf Ubuntu und Windows grün) und die Zitatprüfung gegen die echten Rechtsprechungs-APIs.
- `/legal-update` schreibt im installierten Plugin in den Plugin-Cache; diese Änderungen gehen beim Update verloren. KB-Pflege gehört in einen Klon des Repos.
- Der Status `NORM_AMBIGUOUS` erfasst auch Listen, in denen eine Zahl bis 99 in keiner Lesart eine gültige Norm ergibt (Beispiel: `§§ 8 Abs. 1, 95 UWG`). Solche Fälle werden gemeldet, aber nicht als Fehler gewertet; v1.5.1 prüfte diese Stellen ebenfalls nicht. Geplant ist, beide Lesarten nachzuschlagen.
- Der Pro-Mode nutzt dasselbe Modell wie der Default und ändert dessen Kontextfenster nicht.
- Drei KB-Dateien gelten als veraltet: `themen/tool-katalog.md` sowie `themen/beschaeftigtendatenschutz.md` und `checklisten/audit-mobile-app.md`, die nur teilverifiziert sind. 70 Dateien sind aktuell, 48 tragen eine Teilverifikation, 57 Verifikationsmarker in 38 Dateien sind offen.

---

## [1.5.1] (2026-12-23)

Patch-Release: Frontmatter der Agents und Befehle, Textkorrekturen.

### Behoben

- **Pro-Agents:** Das YAML-Frontmatter der `-pro`-Varianten war ungültig, weil die Beschreibung ungequotet mit `[Pro-Mode]` begann. Dadurch griff die Werkzeugbeschränkung (`tools`) dieser Agents nicht. `scripts/sync-pro-variants.py` schreibt die Beschreibung jetzt als gequoteten YAML-String; die Varianten und die Codex- und Copilot-Spiegel sind neu erzeugt.
- **Befehle:** Alle Befehle haben gültiges YAML-Frontmatter; die Beschreibungen von `/legal-client-test` und `/legal-doc-check` sind gequotet.
- **`/legal-verify`:** Die Rechenschaftspflicht wird auf Art. 5 Abs. 2 DSGVO gestützt statt auf § 5 Abs. 2 BDSG.
- **Textkorrekturen in Befehlen, Skills, Agents und Berichtsvorlage:** keine festen Modell- und Versionsangaben mehr (die Vorlage nennt die Version aus `plugin.json`), kein Verweis auf das nicht vorhandene Flag `--chunked`, Verweise auf `CLAUDE.md` über `${CLAUDE_PLUGIN_ROOT}`, Hook-Beschreibung richtiggestellt (`post_write.py` prüft nur bestimmte Ordner und warnt bei fehlendem Disclaimer nur), `/legal-status` gibt die Skriptausgabe unverändert wieder.
- **Neutrale Beispiele:** Beispiele mit echt wirkenden Aktenzeichen, Daten und Zahlen sind durch neutrale Platzhalter ersetzt.

---

## [1.5.0] (2026-11-19)

Minor-Release: neuer Befehl `/legal-client-test`.

### Neu

- **`/legal-client-test <url>`:** Website-CheckUp für Agenturen und Freelancer. Briefkopf-Profil, passive Prüfung (Consent und Cookiebanner, Drittanbieter, Sicherheit, Barrierefreiheit, Pflichtangaben; ohne Speed, SEO und GEO) und Report als eigenständiges HTML plus getaggtes PDF über headless Chrome oder Edge. Codex- und Copilot-Adapter werden generiert.
- **`scripts/client-test.py`** mit den Unterbefehlen `check`, `profile`, `tempfile`, `init`, `plan`, `render` und `pdf` (`tempfile` gibt einen Pfad im Temp-Ordner des Plugins für die Profildaten aus, `profile save --consume` löscht die Datei danach); Bibliothek `scripts/client_report/`, nur Standardbibliothek.
- **Vorlage `templates/client-test/`:** Prüfkatalog v1 mit 56 Tests, HTML-Vorlage, CSS, IBM Plex (Lizenz OFL-1.1) und Sperrliste für unzulässige Formulierungen.
- **RDG-Linie:** Der Report nennt Tatsachen und die betroffene Vorschrift zur Prüfung, enthält bei jedem nicht bestandenen Test den Anwaltshinweis sowie Weitergabe-Satz und Start-Hinweis; Rechtsgrundlagen stammen nur aus dem Katalog. Keine Rechtsberatung.
- **Gehärtet:** Eingaben (Quelle der Anwendbarkeitsangaben auf `user`, `detected`, `detected+confirmed` begrenzt, Schemaprüfung), Sperrliste (Teilwort-Treffer, Schreibvarianten) und PDF-Druck (feste Texte der Randboxen aus einer Quelle).

### Behoben

- `/legal-audit-live`: falscher Werkzeugpräfix korrigiert. Unterstützt werden beide Installationsvarianten (`mcp__plugin_chrome-devtools-mcp_chrome-devtools__*` und `mcp__chrome-devtools__*`).

### Wissensdatenbank

- `knowledge/checklisten/audit-ecommerce.md`: Durchführungsverordnung (EU) 2025/1960 (Gewährleistungsmitteilung, GARAN-Label, ab 27.09.2026), Ausnahme für Finanzdienstleistungen bei § 312k BGB und Fundstelle zu § 356a BGB ergänzt.

### Bekannte Grenzen

- Copilot bildet `${CLAUDE_PLUGIN_ROOT}` auf `${GITHUB_WORKSPACE}` ab; `/legal-client-test` läuft dort nur, wenn das Plugin-Repo selbst der Workspace ist.
- chrome-devtools-mcp steht unter Codex und Copilot nur bei eigener MCP-Konfiguration zur Verfügung.
- Das PDF entsteht nur mit installiertem Chrome oder Edge.
- `/legal-client-test` gibt die Shell nicht vorab frei: Claude Code fragt vor jedem Skriptaufruf nach; erlaube nur Aufrufe von client-test.py.
- Unter Codex CLI und GitHub Copilot CLI gibt es für `/legal-client-test` kein vorab freigegebenes Shell-Werkzeug mehr; das Verhalten dort ist ungeprüft.
- Das Inhaltsverzeichnis des PDF hat keine Seitenzahlen (Spike-Ergebnis: kein Paged.js).

---

## [1.4.3] (2026-11-15)

Patch-Release: Plugin-Manifest und Marketplace-Quelle.

### Behoben

- **Claude-Marketplace (`.claude-plugin/marketplace.json`):** Die Plugin-Quelle ist jetzt `{"source":"url","url":"https://github.com/FutureRootsDE/legal-audit-de.git"}` statt `{"source":"github","repo":"FutureRootsDE/legal-audit-de"}`. Bei der `github`-Quelle klont Claude Code das Plugin per SSH (`git@github.com:`); ohne hinterlegten GitHub-SSH-Schluessel brach `claude plugin update legal-audit-de@futureroots-legal` mit `Permission denied (publickey)` ab, obwohl das Repo oeffentlich ist. Die `url`-Quelle klont per HTTPS und bleibt ein Objekt-Discriminator, das Verhalten aus Issue #3 (leerer Marketplace bei `"source": "./"`) kehrt also nicht zurueck. Die Codex-Definition (`.agents/plugins/marketplace.json`) bleibt unveraendert.
- `.claude-plugin/plugin.json` deklariert jetzt die Komponentenpfade (`commands`, `skills`, `agents`). Claude Code sucht Komponenten standardmäßig nur in `commands/`, `skills/` und `agents/` im Plugin-Root; dieses Repo legt sie unter `.claude/` ab. Ohne die Deklaration wurden nach der Marketplace-Installation keine Slash-Befehle, Skills und Agents geladen. Agents werden einzeln als `.md`-Pfade aufgeführt, weil das Feld keine Verzeichnisse akzeptiert.

---

## [1.4.2] (2026-11-15)

Patch-Release: Runde 2 der doppelten unabhängigen Prüfung der Wissensdatenbank. Verifikationsmarker `<<VERIFIKATION AUSSTEHEND>>`: 52 bestehen weiter.

### Wissensdatenbank: Korrekturen aus doppelter unabhängiger Prüfung (Runde 2)

Runde 2 ist für alle acht Gruppen abgeschlossen. Aussagen, die in Runde 1 nur einseitig oder gar nicht geprüft waren, wurden blind nachgeprüft; Differenzen zwischen den beiden Prüfungen wurden an Primärquellen entschieden. Betroffen sind 65 Dateien der Wissensdatenbank.

Wichtigste Korrekturen:

- LG Köln 33 O 376/22: richtig eingeordnet (verurteilt wurde nur wegen der Drittlandübermittlung; der Antrag auf eine gleichwertige Ablehnungsoption auf erster Ebene wurde abgewiesen), das Urteil belegt den Ablehnen-Button nicht mehr.
- Ablehnen-Button: Beleg nach DSK, Orientierungshilfe Digitale Dienste, Rn. 124 f., in Themen und Checklisten vereinheitlicht.
- NIS2: Zuordnung der Sektoren nach den Anlagen 1 und 2 BSIG korrigiert.
- Datenpannen: Meldungen an die BaFin nach DORA nur für die betroffenen Finanzunternehmen.
- Preisangaben: PAngV § 11 sowie §§ 5a, 5b UWG richtig zugeordnet.
- BGH XI ZR 26/20 (Zustimmungsfiktion) korrigiert eingeordnet.
- BGH I ZR 90/20 (Tap-Tags, Erkennbarkeit): Leitsatz präzisiert.
- Neue BGH-Entscheidungen zur Kündigungsschaltfläche nach § 312k BGB: I ZR 161/24, I ZR 200/25, I ZR 243/25.
- Neue BGH-Entscheidungen zur Widerrufsbelehrung: VIII ZR 143/24, VIII ZR 5/25, VIII ZR 62/25 sowie die Vorlage I ZR 192/24.
- Falsch zugeordnete oder nicht auffindbare Aktenzeichen gestrichen oder in Abschnitte „Nicht zitieren“ verschoben.
- Tool-Katalog: Einwilligungsbewertung unter dem Vorbehalt der Einzelfallprüfung; Consent Mode ist keine gesetzliche Pflicht.

### Verifikationsstand und Checklisten

- Verifikationsstand nachgeführt: Dateien ohne Platzhalter tragen `verifiziert-am: 2026-11-15`, Dateien mit Platzhalter `teilverifiziert-am: 2026-11-15` (28 und 37 Dateien).
- Projektbezogene Verweise in zwei Checklisten neutral gefasst.

### Bekannte Grenzen

- 52 Platzhalter `<<VERIFIKATION AUSSTEHEND>>` bestehen weiter.

---

## [1.4.1] (2026-11-15)

Patch-Release: Korrekturen der Wissensdatenbank nach doppelter unabhängiger Prüfung (Runde 1), Entfernung lokaler Dateipfade aus ausgelieferten Dateien und Erweiterungen der Zitatprüfung (EU-Rechtsprechung über den Cellar, Normprüfung, Härtungen). Verifikationsmarker `<<VERIFIKATION AUSSTEHEND>>`: 50 (vorher 53).

### Wissensdatenbank: Korrekturen aus doppelter unabhängiger Prüfung (Runde 1)

Jede Datei der Wissensdatenbank wurde von zwei Prüfern unabhängig gegen Primärquellen gelesen (gesetze-im-internet.de, EUR-Lex, curia, amtliche Veröffentlichungen). Korrigiert wurden 65 Dateien. Wo die beiden Prüfer voneinander abwichen, wurde die Stelle an der Primärquelle entschieden. Geänderte Dateien tragen `aktualisiert: 2026-11-15`. Die Zahl der Platzhalter `<<VERIFIKATION AUSSTEHEND>>` sank von 53 auf 50.

Wichtigste inhaltliche Korrekturen:

- UWG: Mitbewerber können DSGVO-Verstöße als Marktverhaltensverstoß nach § 3a UWG verfolgen (BGH I ZR 223/19, Arzneimittelbestelldaten II); App-Zentrum III (I ZR 186/17) richtig wiedergegeben; § 7 Abs. 2 Nr. 3 UWG statt nicht existierender Nummern.
- E-Mail-Marketing: keine gesetzliche Ein-Klick-Abmeldepflicht; die Abmeldung muss jederzeit möglich sein (Art. 21 Abs. 2 und 3 DSGVO; § 7 Abs. 2 Nr. 3 Buchst. c, Abs. 3 Nr. 4 UWG).
- BfDI: keine Datenschutzaufsicht über private Banken (Zuständigkeit der Länder, § 40 Abs. 1 BDSG).
- EuGH C-252/21 (Meta/Bundeskartellamt): Zusammenfassung an Tenor 5 und Rn. 117 ausgerichtet.
- AI Act: Art. 50 Abs. 2 als Anbieterpflicht, Betreiber nur Art. 50 Abs. 4; Inkrafttreten und gestaffelte Geltung berichtigt; Zuständigkeiten nach dem KI-MIG berichtigt.
- BFSG: Ausnahme für Kleinstunternehmen nur bei Dienstleistungen (§ 2 Nr. 17, § 3 Abs. 3 BFSG); § 3 BFSGV berichtigt.
- Button-Lösung: BGH I ZR 159/24 nur für die endgültige Unwirksamkeit nach § 312j Abs. 4 BGB; § 312k Abs. 4 BGB verlangt „sofort“.
- Preisangaben: 30-Tage-Tiefstpreis mit EuGH C-330/23 und BGH I ZR 183/24 belegt.
- Aufbewahrungsfristen auf 8, 10 und 6 Jahre berichtigt.
- Datenpanne: Mindestinhalt der Meldung nach Art. 33 Abs. 3 DSGVO von zusätzlichen Formularfeldern getrennt.
- Datenschutzbeauftragte: Benennung und Mitteilung nach Art. 37 Abs. 7 DSGVO, Schwelle nach § 38 Abs. 1 BDSG.
- Aktenzeichen: Double-Opt-In mit BGH I ZR 164/09 belegt; Cookie-Einwilligung II ist BGH I ZR 7/16.

### Entfernt

- Lokale Dateipfade aus drei ausgelieferten Dateien.
- Tool-Listen: ein nicht mehr erreichbarer Scanner sowie ungenaue Hersteller- und Preisangaben entfernt oder durch Verweise ersetzt.

### Zitatprüfung (`scripts/verify-citations.py`)

- EU-Rechtsprechung: Aktenzeichen von EuGH und EuG (`C-311/18`, `T-553/23`, mit Suffix `P`, `PPU` oder `R`, verbundene Rechtssachen, alte Nummern ohne Präfix nur mit genanntem Gericht) werden über den SPARQL-Endpunkt des Cellar (Amt für Veröffentlichungen der EU) zu CELEX, ECLI, Datum und Dokumenttyp aufgelöst. Standardmäßig aktiv, abschaltbar mit `--no-eu`; `--write-ecli` trägt auch EU-ECLI ein.
- Neuer Status `PENDING` für anhängige Rechtssachen oder Fundstellen, zu denen nur Schlussanträge oder eine Mitteilung vorliegen. `name_hint` (match, no_match, none) ist ein reiner Hinweis; Titel erscheinen nicht im JSON.
- Normprüfung `--check-norms` (eigener Modus, standardmäßig aus): Normzitate gegen die XML-Gesamtausgaben von gesetze-im-internet.de (Paragraph, Überschrift, Zahl der Absätze, Satz nur wenn zuverlässig zählbar, Stand je Gesetz, Hinweisliste „Gesetz nach verifiziert-am geändert“). BGBl.-Fundstellen gegen recht.bund.de nur mit `--max-bgbl N` und unter Beachtung von robots.txt und Crawl-Delay. Schreibt nie in die Wissensdatenbank.
- Extraktion: Ein Datum in Klammern hinter einem Aktenzeichen bindet nie an das nächste Aktenzeichen; Kurzform-Aufzählungen wie `I ZR 90/20, 125/20 und 126/20` werden aufgelöst; der Gerichts-Fallback in `knowledge/urteile/` greift nur ohne Vorinstanz-Signal und bei passendem BVerwG-Registerzeichen. Neue Option `--today YYYY-MM-DD` für reproduzierbare Läufe.
- Härtungen aus Code- und Security-Review: feste SPARQL-Abfragevorlage mit streng validierten Parametern; XML nur mit Größenlimits, ohne Entity- oder DTD-Deklarationen und nur mit bekanntem DOCTYPE; jede Ausgabe und jeder Cache-Eintrag wird gegen strenge Muster validiert; Netzwerkfehler erscheinen nur als feste Kategorie, nie mit Text aus der Ausnahme; höchstens eine Anfrage pro Sekunde bei Cellar und gesetze-im-internet.de; Grenzwerte-Test für Datei- und Funktionslänge.
- `scripts/legal-status.py`: Frische nach `verifiziert-am` (ersatzweise `aktualisiert`); `teilverifiziert-am` ist ein eigener Zustand und zählt nie als frisch; ungültige oder in der Zukunft liegende Daten sind ein eigener Zustand „ungültiges Datum“. Das Stale-Kriterium ist in `/legal-status`, `/legal-update`, `/legal-audit-de-update`, im Skill `legal-update-sources` und in `docs/knowledge-base.md` vereinheitlicht. JSON bleibt abwärtskompatibel.
- `scripts/find-placeholders.py` und `scripts/legal-status.py` warnen bei abweichenden oder defekten Platzhalter-Formen (gemeinsame Logik in `scripts/placeholder_check.py`); Marker in Backticks zählen nicht.
- Tests: 415 Offline-Tests (7 übersprungen) mit Fixtures aus echten, gekürzten Antworten von Cellar und gesetze-im-internet.de.

### Bekannte Grenzen

- Diese Version enthält nur Korrekturen, die zwei Prüfer übereinstimmend verlangten oder die an der Primärquelle entschieden wurden. Aussagen, die bisher nur ein Prüfer oder keiner geprüft hat, sind noch nicht korrigiert; eine zweite Runde folgt.
- Das Feld `verifiziert-am` wurde deshalb nicht angehoben.
- Die Prüfung fand in praktisch jeder Datei unrichtige oder ungenaue Aussagen. Audit-Ergebnisse sind weiterhin vor Verwendung anwaltlich zu prüfen.
- Die Normprüfung bestätigt Paragraph und Absatz, nicht Nummern und Buchstaben.

---

## [1.4.0] — 2026-11-14

Minor-Release: Zitatpruefung gegen die Rechtsinformations-API des Bundes (`scripts/verify-citations.py` mit Tests und CI-Job), optionale MCP-Integration, eigenstaendige Doku-Site, grosses KB-Update (VO (EU) 2026/1744 AI-Omnibus, § 356a BGB n. F., drei neue Leiturteile) und neue Trigger. Endstand: 65 KB-Dateien plus `INDEX.md`, 53 Verifikationsmarker in 34 Dateien, 35 Trigger-Muster, 196 Tests. Version 1.3.2 (Pro-Mode) wurde nie separat getaggt und ist in diesem Release enthalten; die zuvor fuer v1.4.0 angekuendigte `--chunked`-Ausfuehrung ist weiterhin geplant, aber ohne feste Versionsnummer.

### Hintergrund — Zitatpruefung

Der Bund betreibt eine offene API fuer Rechtsinformationen (`testphase.rechtsinformationen.bund.de`, Testphase, kein Key). Sie liefert zu Aktenzeichen der Bundesgerichte ECLI, Datum und Dokumenttyp und eignet sich als optionale Beschleunigung der Zitat-Verifikation. Grenzen: nur sieben Bundesgerichte (BGH ab etwa 2010), keine Stabilitaetszusage, keine dokumentierte Datenlizenz. "Kein Treffer" ist deshalb nie ein Gegenbeweis; die Tier-1-Kaskade bleibt unveraendert Pflicht-Fallback.

### Added — Zitatpruefung

- **`scripts/verify-citations.py`**: extrahiert Bundesgerichts-Aktenzeichen aus `knowledge/**/*.md` (Datei:Zeile, Gericht, Datum in der Naehe, Marker `<<VERIFIKATION AUSSTEHEND>>` in derselben Zeile), fragt die API gedrosselt (Standard 2 Anfragen pro Sekunde, Timeout, Exponential Backoff, Circuit-Breaker, generischer User-Agent, JSON-Cache pro Nutzer unter `%LOCALAPPDATA%\citation-check\cache` bzw. `$XDG_CACHE_HOME/citation-check`, Modus 0700, nie im gemeinsamen Temp-Verzeichnis; Cache-Eintraege werden als nicht vertrauenswuerdig validiert, `--no-cache` und `--cache-ttl-days` verfuegbar) ab und klassifiziert VERIFIED / DATE_MISMATCH / NOT_IN_DATASET / NOT_COVERED / ERROR. Nur Python-Standardbibliothek. Optionen: `--path`, `--json`, `--offline` (zusaetzlicher Status UNCHECKED bei fehlendem Cache), `--only-pending`, `--rate`, `--cache-dir`, `--timeout`, `--strict`. Aktenzeichen von OLG/LG/OVG/VG/LAG und EU-Gerichten werden als NOT_COVERED ausgewiesen und nicht abgefragt. Exit-Code 0 auch bei API-Ausfall.
- **`--write-ecli`** (Standard aus, Vorschau mit `--dry-run`): fuegt in `knowledge/urteile/*.md` ohne `ecli:` genau diese eine Frontmatter-Zeile ein, wenn das Haupt-Aktenzeichen eindeutig VERIFIED ist (Zeilenenden bleiben erhalten, atomares Schreiben, ECLI muss dem strengen Muster `ECLI:DE:<Gericht>:<Jahr>:<Kennung>` entsprechen; beim Schreiben wird nie der Cache verwendet, sondern frisch abgefragt, daher nicht mit `--offline` kombinierbar). Marker entfernt das Skript nie.
- **`tests/test_*.py`** (unittest, ohne Netzwerk, Fixtures nach echten API-Antworten, je Modul eine Testdatei) und ein CI-Schritt `citation-script-tests` in `.github/workflows/validate.yml`. Das Skript ist ein duenner Einstiegspunkt, die Logik liegt im Paket `scripts/citation_check/` (keine Datei ueber 800, keine Funktion ueber 50 Zeilen).
- **Review-Haertung**: Datum wird nur dem unmittelbar passenden Aktenzeichen zugeordnet (unklar: kein Datum; Zeilen mit "korrigiert/statt/vormals/faelschlich" liefern einen Hinweis statt DATE_MISMATCH), Gericht folgt dem unmittelbar vorangehenden Gerichtsnamen (VG-Aktenzeichen neben BVerwG bleibt NOT_COVERED), BGH-Strafsenate (`5 StR 12/20`) werden erkannt, nur ASCII-Ziffern in Aktenzeichen. `--write-ecli`: Schreibfehler je Datei (Exit 3), Lost-Update-Schutz per Hash, nur reguelaere Dateien ohne Symlinks unterhalb von `urteile/`, ECLI-Gerichtskuerzel muss zum Zitat passen, je Aktenzeichen eine Abfrage. API: unerwartete Antwortstrukturen ergeben ERROR, `Retry-After` wird beachtet, Weiterleitungen nur auf https und denselben Host, Antwort hoechstens 5 MB und Gesamtzeit je Anfrage begrenzt. Ausgabe: Steuerzeichen entfernt, Fehlertexte auf 200 Zeichen gekuerzt, keine Leitsatz-/Kontexttexte im JSON, Felder per Muster validiert; Cache-Treffer als `source: cache` gekennzeichnet (Vorschlaege daraus: UNGEPRUEFT), Windows-Cache nur unterhalb des Nutzerprofils; Eingabegrenzen 2 MB je Datei und 5000 Zeichen je Zeile. CI-Workflow mit `permissions: contents: read`.
- **Review-Nachlauf Zitatpruefung**: kein falsches Entscheidungsdatum mehr aus Vermerken (Daten nach Stand/geprueft/eingelegt/BGBl. und Daten ab dem Lauftag werden ignoriert, der Nachbardatum-Ausweg gilt nur bei Abstand bis 30 Zeichen ohne Vermerkwort; im Zweifel VERIFIED ohne Datumsvergleich statt DATE_MISMATCH). API-Fehler zeigen nur `HTTP <status>` und Fehler-Codes eines engen Musters, nie Freitext. `--write-ecli`: Hash-, Symlink- und Pfadpruefung unmittelbar vor `os.replace`. Antwort-Lesen mit `read1` in kleinen Bloecken und Fristpruefung je Block (Socket-Timeout hoechstens 5 s). Keine stillen `except: pass` mehr (Warnhinweise im Bericht), Warnungen auf 300 Zeichen gekuerzt und von Steuerzeichen befreit. BVerwG-Aktenzeichen in `knowledge/urteile/` werden ueber Gericht-Zeile, Frontmatter, Dateiname oder Ueberschrift erkannt. Dokumentierte Grenze: Kurzform-Aufzaehlungen (`I ZR 90/20, 125/20`) werden nicht aufgeloest.
- **`legal-researcher`**: neuer Abschnitt "Rechtsinformations-API des Bundes (optional, Testphase)" inklusive Log-Konvention `VERIFIED api:rechtsinformationen ecli:...`; Pro-Variante und Codex/Copilot-Adapter neu generiert.

### Hintergrund — Doku-Site

Eigenstaendige Documentation-Site unter `docs/` fuer GitHub Pages, statt READMEs als alleinige Quelle. Mehrseitige Navigation (Startseite, Setup, Commands, KB-Uebersicht, MCP-Integration) mit just-the-docs als Remote-Theme. Voraussetzung: GitHub Pages muss im Repo unter Settings → Pages → Source = `main` Branch, Folder = `/docs` aktiviert werden. Diese Aktivierung kann nur durch einen Repo-Maintainer mit Admin-Rechten erfolgen.

### Added — Doku-Site

- **`docs/_config.yml`** mit `remote_theme: just-the-docs/just-the-docs`, deutscher Beschreibung, Suche, Callouts (warning / note / tipp), Footer mit Disclaimer-Hinweis.
- **`docs/index.md`** Landing-Page mit Hero, Scope-Tabelle, Schnellstart fuer Claude Code, Verweisen auf alle Unterseiten.
- **`docs/setup.md`** Installation fuer alle drei CLIs (Claude Code, Codex CLI, Copilot CLI), Pro-Mode-Toggle, optionale Hilfs-MCPs (`chrome-devtools-mcp`, `rechtsinformationen-bund-de-mcp`).
- **`docs/commands.md`** Vollstaendige Slash-Befehlsreferenz mit Optionen, Severity-Matrix, Hilfsskript-Tabelle.
- **`docs/knowledge-base.md`** Aufbau der KB, Quellen-Hierarchie (Tier 1/2/3), Gesetzes-Tabelle, Schluesselurteile, Trigger-Beispiele, Frontmatter-Konvention inkl. der seit dem MCP-Patch optionalen `eli`- und `ecli`-Felder.
- **`docs/mcp-integration.md`** Vollanleitung fuer den optionalen `rechtsinformationen`-MCP-Server: drei Installationsvarianten, drei Registrierungs-Scopes, Tool-Praeferenz-Tabelle, Anti-Fallen, Troubleshooting.

### Hintergrund — Optionale MCP-Integration

Optionale Anbindung an den MCP-Server [`wolfgangihloff/rechtsinformationen-bund-de-mcp`](https://github.com/wolfgangihloff/rechtsinformationen-bund-de-mcp), der das offizielle Bundes-Portal [`rechtsinformationen.bund.de`](https://docs.rechtsinformationen.bund.de) ueber das Model Context Protocol erschliesst. Tip vom Community-Feedback nach dem v1.3.x-Release: strukturierter Zugriff mit ELI/ECLI-Identifiern statt HTML-Scraping per WebFetch macht Zitat-Verifikation robuster, insbesondere bei Re-Releases des Portals. Die Integration ist bewusst **opt-in** — der MCP-Server haengt von einem lokalen Node.js-Build des Drittautors ab und nutzt eine API, die selbst noch "testphase" ist; das Default-Setup des Plugins soll ohne diese Abhaengigkeit lauffaehig bleiben.

### Added — Opt-in MCP-Integration

- **Opt-in MCP-Integration**: `templates/mcp/` mit `rechtsinformationen.mcp.json.example` (Beispiel-Konfiguration fuer projekt- oder user-scoped `.mcp.json`) und ausfuehrlicher Setup-Doku (`templates/mcp/README.md`) inklusive drei Installationsoptionen (Upstream-Build, npm-Third-Party-Wrapper, Skip), drei Registrierungs-Scopes (Projekt, User, Plugin) und Troubleshooting-Tabelle. **Kein** `.mcp.json` im Plugin-Root, damit Default-Installs ohne Node.js-Setup nicht brechen.
- **Optionale `eli:` / `ecli:` Frontmatter-Felder** in der KB-Datei-Struktur (dokumentiert in `legal-researcher.md`). Stabile, kanonische Identifier nach den Standards [ELI](http://publications.europa.eu/eli) und [ECLI](https://e-justice.europa.eu/ecli) ueberleben URL-Reshuffles. Bestehende KB-Dateien bleiben unveraendert; Felder sind nicht verpflichtend.

### Changed — MCP-Integration (Agents und Hook)

- **`legal-researcher.md` und `legal-researcher-pro.md` (beide 1M und Pro-Mode, Claude/Codex/Copilot)**: neuer Abschnitt "Optional: MCP-beschleunigte Verifikation". Der Agent bevorzugt `mcp__rechtsinformationen__*`-Tools, wenn vorhanden, und faellt sonst still auf WebFetch zurueck. Anti-Fallen explizit dokumentiert: historische Gesetzesfassungen, Aenderungsgesetze (TMG→DDG, TTDSG→TDDDG) und leere/fehlgeformte Responses triggern Fallback. Log-Konvention erweitert: `VERIFIED mcp:rechtsinformationen eli:...`.
- **`post_write.py`-Hook**: Disclaimer-Ausnahme-Liste fuer Meta-Dateien (`README*.md`, `INDEX.md`, `tool-katalog.md`) ergaenzt. Spiegelt das `grep -v`-Filter aus `.github/workflows/validate.yml:disclaimer-check` — vorher haben PostToolUse-Warnungen auf juristisch nicht-substantielle Meta-Dateien geschossen, was bei der neuen `templates/mcp/README.md` aufgefallen waere.

### Changed — KB-Update 2026-11-14 (stale-only)

Abschlusslauf des `/legal-update --stale-only`-Zyklus. Themen- und Checklisten-Batches waren an den Vortagen bereits aktualisiert worden; dieser Abschlusslauf stellt KB-Konsistenz, Marker-Normierung und drei gezielte Rechts-Updates sicher.

- **knowledge/gesetze/ai-act.md** (bereits im Batch D aktualisiert): Grundfassung VO (EU) 2024/1689 i. d. F. **VO (EU) 2026/1744** "Digital Omnibus on AI" seit 27.07.2026. Art. 4 KI-Kompetenz als Verhaltenspflicht ohne Garantie-Erfolg (Art. 4 Abs. 1 Satz 2 n. F.); neue Verbote Art. 5 Abs. 1 Buchst. ba/bb (NCII, CSAM) ab 02.12.2026; Art. 50 Transparenz anwendbar seit 02.08.2026, Altbestand bis 02.12.2026 (Art. 111 Abs. 4); Hochrisiko Anhang III verschoben auf 02.12.2027, Anhang I auf 02.08.2028; neue Durchsetzungsbefugnisse des Bueros fuer Kuenstliche Intelligenz nach Art. 75a bis 75d gegenueber den **Akteuren nach Art. 75 Abs. 1** (nicht pauschal alle GPAI-Anbieter).
- **knowledge/checklisten/** (alle sechs Dateien): KI-Kompetenz-Pruefpunkt an Art. 4 KI-VO n. F. angeglichen ("Massnahmen ergreifen", keine Garantie-Pflicht). `audit-n8n.md` Pass 5 (GPAI-Provider) um Klarstellung ergaenzt, dass die Art. 75a bis 75d-Durchsetzung nur Akteure nach Art. 75 Abs. 1 trifft, nicht pauschal alle GPAI-Anbieter.
- **ODR-Plattform-Marker aufgeloest**: `knowledge/checklisten/general-pre-launch.md`, `knowledge/checklisten/audit-ecommerce.md`, `knowledge/themen/impressum.md` und `knowledge/anwaelte-tools/tools-aufsichtsbehoerden.md` ziehen jetzt einheitlich **VO (EU) 2024/3228 vom 19.12.2024, Art. 1** (CELEX 32024R3228; Cellar-Volltext am 2026-11-14 verifiziert) als Primaerbeleg fuer die Einstellung der EU-OS-Plattform am 20.07.2025 und die Aufhebung der VO (EU) 524/2013.
- **Aktenzeichen-Konsistenz** (Teil B): strittige Zitate einheitlich markiert bzw. Markup-Fehler repariert — OLG Muenchen 29 U 3698/20 (ergaenzt in `gesetze/ddg.md`), BGH VIII ZR 63/15 (ergaenzt in `themen/button-loesung.md`), BGH I ZR 173/16 und I ZR 143/19 (ergaenzt in `gesetze/pangv.md`), BGH I ZR 85/21 Marker-Markup repariert (`themen/preisangaben.md`), Marker-Markup repariert in `themen/impressum.md`. Live-Primaercheck zu BGH VIII ZR 63/15 und BGH I ZR 173/16 ergab keine Treffer, Marker bleiben.

### Changed — KB-Housekeeping

- `knowledge/INDEX.md` — Stand-Zeile auf 2026-11-14, Platzhalter-Angabe nach zweitem Review-Korrekturlauf PR #14 aktualisiert (Endstand dieses Releases: **53 Marker in 34 Dateien**) (Selbst-Referenzen auf die Marker-Schreibweise in Aenderungsvermerken wurden entfernt und zaehlen nicht mehr mit). Kurzbeschreibungen fuer `ai-act`, `uwg`, `pangv`, `widerrufsbelehrung`, `button-loesung` um die neuen Schwerpunkte ergaenzt.
- **Review-Korrekturlauf PR #14 (2026-11-14, dieser Commit)** zusaetzlich umgesetzt: AI-Act-Fristen am Volltext der **VO (EU) 2026/1744** (Cellar CELEX:32026R1744) ausgerichtet (Hochrisiko Anhang III ab 02.12.2027, Anhang I ab 02.08.2028 nach Art. 113 Abs. 3 Buchst. c KI-VO n. F.); Data-Act-Staffelung in Checklisten an Art. 50 VO (EU) 2023/2854 angeglichen (Kapitel VI seit 12.09.2025, Art. 29 Wechselentgelt-Verbot ab 12.01.2027, Kapitel IV fuer Altvertraege ab 12.09.2027); § 356a BGB n. F. ueber das Umsetzungsgesetz vom 03.02.2026, **BGBl. 2026 Teil I Nr. 28** vom 05.02.2026 (recht.bund.de) primaer belegt; EmpCo-UWG-Regel zur zukunftsbezogenen Umweltaussage (Art. 1 Nr. 2 Buchst. b der RL (EU) 2024/825) am Richtlinien-Wortlaut geschaerft; Aufsicht ueber GPAI-Modelle in `themen/ki-content.md` auf **Art. 88 KI-VO** (ausschliessliche Kommissionsbefugnis) korrigiert; "Schrems III"-Formulierung durch den belegten Stand (EuG T-553/23, 03.09.2025; Rechtsmittel C-703/25 P, ABl. C/2025/6610) ersetzt; BGH VI ZR 109/23 (28.01.2025, ECLI:DE:BGH:2025:280125UVIZR109.23.0) primaer belegt; BGH I ZR 7/16 und BGH I ZR 25/19 ueber die Rechtsinformations-API des Bundes bestaetigt; BGH I ZR 173/16 und I ZR 143/19 ueber dieselbe API gegenverifiziert, Zuordnung zum Preisangabenrecht bestaetigt sich dort nicht (Marker mit Erlaeuterung belassen).
- Verweise auf lokale, nicht versionierte Log-Dateien unter `.claude/logs/` beschreiben die Arbeitslogs des Verifikationslaufs; die Dateien sind projekt-lokal und nicht Bestandteil des Repos.

### Changed — KB-Update 2026-11-14 (zweiter Review-Korrekturlauf PR #14)

- **§ 356a BGB n. F. als belegt gefuehrt**: Die konsolidierte Fassung auf
  `gesetze-im-internet.de/bgb/__356a.html` zeigt mittlerweile die neue
  Paragraphenueberschrift ("Elektronische Widerrufsfunktion bei Fernabsatz-
  vertraegen") samt vollstaendigem Absatztext. Marker in
  `themen/widerrufsbelehrung.md` (§ 356a-Wortlaut + Anpassung Anlage 1 EGBGB)
  und `themen/button-loesung.md` (§ 356a-Wortlaut) aufgeloest; Fundstellen
  BGBl. 2026 I Nr. 28 vom 05.02.2026 Art. 1 Nr. 8 (§ 356a BGB) und Art. 2
  Nr. 7 Buchst. a (Gestaltungshinweis 33 Anlage 1 EGBGB) ergaenzt.
- **Paragraphenverschiebung dokumentiert**: Teilzeit-Wohnrechte stehen nun in
  § 356c BGB, Ratenlieferung in § 356d BGB, Verbraucherbauvertrag in
  § 356e BGB, unentgeltliches Darlehen in § 356f BGB; § 356b BGB
  (Verbraucherdarlehen) unveraendert. Vermerkt in `themen/button-loesung.md`,
  `themen/widerrufsbelehrung.md`, `themen/agb-muster.md` und `INDEX.md`.
- **Checklisten**: Schaltflaechen-Texte des § 356a-Pruefpunkts in
  `audit-ecommerce.md`, `audit-saas.md`, `audit-landingpage.md` und
  `general-pre-launch.md` um den Zusatz "oder [eine] andere gleichbedeutende
  eindeutige Formulierung" vervollstaendigt.
- **DSFA**: `themen/dsfa.md` — Fliesstext zum SaaS-KI-Scoring konkretisiert
  (Art. 50 KI-VO seit 02.08.2026; Hochrisiko-Pflichten Anhang III ab
  02.12.2027, Anhang I ab 02.08.2028 nach Art. 113 Abs. 3 KI-VO i. d. F. der
  VO (EU) 2026/1744; Art. 27 KI-VO Grundrechte-Folgenabschaetzung erst mit
  den Hochrisiko-Pflichten).
- **Schrems/DPF**: `urteile/eugh-schrems-ii.md` — falsche Aussage
  "T-553/23 und C-703/25 P beide beim EuGH anhaengig" korrigiert. T-553/23
  hat das EuG am 03.09.2025 entschieden (Klage abgewiesen); anhaengig beim
  EuGH ist allein das Rechtsmittel C-703/25 P (ABl. C/2025/6610, eingelegt
  31.10.2025). Wortlaut mit `themen/drittland-transfer.md` abgeglichen.
- **Preisangaben-Fehlzitate**: BGH I ZR 173/16 ("ÖKO-TEST I", 12.12.2019,
  Markenrecht) und BGH I ZR 143/19 ("Knuspermüsli II", 07.04.2022, LMIV)
  aus "Zitierbare Urteile" in `themen/preisangaben.md` herausgenommen und
  stattdessen in einen Hinweisblock "Nicht zitieren — nachweislich falsch
  zugeordnet" ueberfuehrt. Spiegelbildliche Marker in `gesetze/pangv.md`
  entfernt; Befund dort als geklaert vermerkt.
- **Data Act (Art. 50 VO (EU) 2023/2854)**: `checklisten/audit-saas.md` und
  `checklisten/audit-n8n.md` — Kapitel-IV-Staffelung sprachlich an den
  Wortlaut von Art. 50 angeglichen ("Vertraege, die nach dem 12. September
  2025 geschlossen wurden"; Altvertraege unter den dort genannten
  Voraussetzungen ab 12. September 2027).
- **Platzhalter-Stand**: `knowledge/INDEX.md` und CHANGELOG auf
  **53 Marker in 34 Dateien** (Endstand dieses Releases) aktualisiert.
- **KB-Nachlauf (Urteile, Trigger, Datumsabweichungen)**: drei neue
  Urteils-Dateien in `knowledge/urteile/` ergaenzt — BGH VI ZR 10/24
  vom 18.11.2024 (Kontrollverlust als immaterieller Schaden nach
  Art. 82 DSGVO, Facebook-Scraping; Groessenordnung rund 100 EUR),
  EuG T-553/23 „Latombe" vom 03.09.2025 (DPF-Angemessenheitsbeschluss
  erstinstanzlich bestaetigt; Rechtsmittel C-703/25 P anhaengig),
  EuGH C-654/25 (anhaengig; BGH-Vorlagebeschluss vom 28.08.2025,
  VI ZR 258/24, zu Google Fonts und dynamischer IP-Adresse). Je neue
  Datei Querverweise aus `urteile/bgh-google-fonts.md`,
  `urteile/eugh-schrems-ii.md`, `themen/drittland-transfer.md`,
  `themen/tracking-analytics.md`, `themen/datenschutzerklaerung.md`,
  `themen/meldepflicht-datenpanne.md` und `themen/tom.md`.
  Datumsabweichungen aus `scripts/verify-citations.py` geklaert: BGH
  I ZR 7/16 in `checklisten/general-pre-launch.md` und
  `checklisten/audit-saas.md` um das Datum 28.05.2020 ("Cookie-
  Einwilligung II") disambiguiert; sieben Aktenzeichen sind nach
  API-Gegenprobe nicht zuordnungsgleich und wurden in Hinweisbloecke
  "Nicht zitieren: falsch zugeordnete Aktenzeichen" verschoben, die
  tragende Aussage jeweils mit Verifikationsmarker belassen
  (BAG 2 AZR 133/18 — Aktenzeichen auf **BAG 2 AZR 681/16**
  korrigiert, Datum 27.07.2017 primaer belegt; BAG 8 AZR 253/20,
  BGH I ZR 228/14, VIII ZR 21/19, VIII ZR 6/10, I ZR 61/20,
  I ZR 118/12, I ZR 102/10). ECLI-Backfill ueber
  `scripts/verify-citations.py --write-ecli`: `knowledge/urteile/bgh-inbox-werbung.md`
  erhaelt `ecli: ECLI:DE:BGH:2022:130122UIZR25.19.0`. Neue Trigger in
  `.claude/hooks/triggers.json` fuer Widerrufsbutton/§ 356a, EmpCo/
  Greenwashing, Preisangabengesetz, Data Act, Produktsicherheit
  (GPSR), Omnibus, Kontrollverlust/Art. 82 DSGVO, DPF/Latombe und
  Google Fonts. Platzhalter-Stand entsprechend auf **53 Marker** in
  `knowledge/INDEX.md` neu gezaehlt (nach Entfernen der Selbst-
  Referenz auf die Marker-Schreibweise in INDEX.md Zeile 89 im
  Review-Korrekturlauf PR #17).

### Removed — KB (anwaelte-tools)

- **anwaelte-tools/** — drei nicht mehr belegbare Eintraege entfernt (die Gruende sind jeweils im Datei-Aenderungsvermerk dokumentiert): Prolinkia/PROLIV (Kanzlei nicht mehr auffindbar), externer-datenschutzbeauftragter.com (Anbieter ohne verlaessliche Primaerquelle) sowie Eckert Rechtsanwaelte (Zuordnung zum IT-/Datenschutz-Schwerpunkt nicht mehr belegbar). Uebrige Markt-Indikationen und Scanner-Status-Marker aus Batch E unberuehrt uebernommen.

### Fixed — KB-Review-Korrekturlauf PR #17 (2026-11-14)

- `knowledge/gesetze/bdsg.md` — verbleibende Erwaehnung von "BAG 2 AZR 133/18 zu Keylogger" in "Typische Fallstricke" durch das korrekte Aktenzeichen **BAG 2 AZR 681/16 vom 27.07.2017** inkl. ECLI ersetzt (primaer ueber die Rechtsinformations-API des Bundes belegt).
- `knowledge/urteile/eugh-c-654-25-google-fonts-vorlage.md` — Abschnitt zum Vorlagebeschluss am Volltext neu gefasst: die unbelegte Anknuepfung an die vom EuG bestaetigte DPF-Angemessenheit entfernt (der Beschluss datiert vom 28.08.2025, vor dem EuG-Urteil vom 03.09.2025, und enthaelt keine DPF-Aussage). Rn. 30 zitiert nun die tatsaechliche Senats-Aussage; Arnsberg-Querverweis von Rn. 43 auf Rn. 42 korrigiert (C-526/24, AG Arnsberg 31.07.2024, ECLI:DE:AGAR:2024:0731.42C434.23.0, Frage 7).
- `knowledge/urteile/bgh-vi-zr-10-24-kontrollverlust.md` — Randnummern nachgezogen: Darlegungsanforderungen auf **Rn. 35 f.** praezisiert; die Ausgleichsfunktions-Aussage mit Verweis auf **Rn. 18 und Rn. 25** sowie die zitierte EuGH-Entscheidung **C-741/21, NJW 2024, 1561 Rn. 59 f., 64 f.** gefuellt.
- `knowledge/themen/email-marketing.md` — Influencer-Rechtsprechungstrio (BGH I ZR 90/20, I ZR 125/20, I ZR 126/20 vom 09.09.2021) in "Zitierbare Urteile" mit ECLI-Ketten belegt, Verifikationsmarker dort entfernt. Belege primaer ueber die Rechtsinformations-API des Bundes.
- `knowledge/themen/agb-muster.md`, `knowledge/themen/widerrufsbelehrung.md` — Hinweisblock zu BGH VIII ZR 21/19 richtiggestellt: ECLI `…UVIIIZR21.19.0` (Mieterhoehungs-Urteil 09.10.2019); der zuvor miteinsortierte Abgasskandal-Beschluss vom 26.04.2022 (`…BVIIIZR19.21.0`) gehoert zu **BGH VIII ZR 19/21**.
- `.claude/hooks/triggers.json` — zu breite Muster eingeengt: `omnibus` nur im Rechtskontext (digital/ki/ai + Verordnung/Paket/VO), Art. 82 nur mit DSGVO/GDPR-Bezug (plus `immaterielle[rn]? Schaden|Kontrollverlust`), `data act` mit Wortgrenzen, `empco` ebenfalls mit Wortgrenzen; der zuvor getrennte Widerrufsbutton-Eintrag wurde in den `widerruf`-Eintrag integriert (keine Reihenfolgen-Abhaengigkeit mehr).
- `knowledge/INDEX.md` — Platzhalter-Angabe auf **53** nachgezogen (`git grep -c "<<VERIFIKATION AUSSTEHEND>>" -- knowledge/`).
- `knowledge/themen/email-marketing.md`, `knowledge/themen/werbekennzeichnung.md`, `knowledge/gesetze/uwg.md` — Darstellung der BGH-Influencer-Rechtsprechung und § 5a Abs. 4 UWG wortgleich am Gesetzeswortlaut (§ 5a Abs. 4 Saetze 2 und 3 UWG) und an den Leitsaetzen (I ZR 90/20 Leitsaetze 4 und 5; I ZR 125/20 Leitsaetze 1 und 2; I ZR 35/21 "Influencer III" vom 13.01.2022) ausgerichtet; unbelegte UGP-Richtlinien-Aussage gestrichen, Fehlzuordnung "Influencer III = I ZR 126/20" beseitigt.
- `knowledge/themen/email-marketing.md`, `knowledge/themen/werbekennzeichnung.md` — Nachzug Review: Eigenwerbung-Beleg getrennt (I ZR 90/20 Leitsatz 2 / I ZR 125/20 Leitsatz 2), Vermutung der Gegenleistung auf § 5a Abs. 4 Satz 3 UWG gestellt, Formulierungen am Gesetzeswortlaut ausgerichtet.

### Architektur-Hinweise

- **Kein Plugin-Root-`.mcp.json`** — wuerde Plugin-Enable bei jedem User triggern, der den Upstream-Server nicht installiert hat. Daher template-only.
- **Sync-Generatoren unveraendert.** `sync-pro-variants.py --apply` und `sync-platforms.py --apply` haben die MCP-Erweiterung deterministisch in alle sechs Researcher-Varianten propagiert (Claude/Codex/Copilot je 1M + Pro).
- **Quellen-Hierarchie unveraendert.** MCP-Server ist Tier-1-Werkzeug (Quelle = `rechtsinformationen.bund.de` ist das selbe BMJ-Datenbestand wie `gesetze-im-internet.de`), aber keine eigene Tier-Stufe; bleibt als Verifikations-Beschleuniger eingeordnet.

### Bewusst NICHT enthalten

- **Auto-Install des MCP-Servers** (z.B. via `npx -y` im Plugin-Root-`.mcp.json`). Begruendung: der einzige npm-Wrapper ist von einem Drittautor (`@iflow-mcp/...`), aktuell ca. 23 monatliche Downloads — Supply-Chain-Risiko nicht zumutbar in einem rechts-relevanten Tooling-Stack.
- **Backfill bestehender KB-Dateien mit ELI/ECLI**. Wird in einem separaten `/legal-update --add-identifiers`-Lauf nachgezogen (eigene Spec, eigener PR), damit dieser PR rein additiv und reviewbar bleibt.

---

## [1.3.2] — 2026-05-24

### Hintergrund

Schliesst die Pro-Abo-Sperre fuer Claude-Pro-Abonnenten (20 USD/mo). v1.3.0/1.3.1 pinnten alle drei `legal-*`-Agents fest auf `model: claude-opus-4-7[1m]` — Pro-User trafen beim ersten Dispatch den Fehler `1M context requires usage credits or Max plan` und konnten das Plugin gar nicht nutzen. v1.3.2 fuehrt einen sauberen, atomaren, dokumentations-konformen Pro-Mode ein, **ohne** die bestehenden 1M-Agents zu mutieren.

### Added

- **`/legal-pro-mode enable|disable|status`** — neuer Slash-Command. Setzt einen atomaren Marker in `${CLAUDE_PLUGIN_DATA}/pro-mode.json` (per [plugins-reference.md](https://code.claude.com/docs/en/plugins-reference) als "persistent directory for plugin state that survives updates" dokumentiert). Plattform-Fallbacks: `~/.claude/legal-audit-de-pro-mode.json`, `~/.codex/legal-audit-de-pro-mode.json`, `~/.copilot/legal-audit-de-pro-mode.json`.
- **Drei `-pro`-Agent-Varianten:** `.claude/agents/legal-auditor-pro.md`, `legal-researcher-pro.md`, `legal-text-writer-pro.md`. Identischer Prompt-Body wie die 1M-Pendants, nur `model: claude-opus-4-7` (Standard-Kontext) und ein vorangestellter Pro-Mode-Protokoll-Block.
- **`scripts/legal-audit-pro-mode.py`** — CLI-Tool fuer den Toggle (atomares `os.replace` Write, exit code 2 bei plattformuebergreifender Inkonsistenz statt 1 wegen `set -e`-Kompatibilitaet).
- **`scripts/sync-pro-variants.py`** — Generator, der die drei `-pro`-Varianten deterministisch aus den 1M-Varianten ableitet (Single-Source-of-Truth fuer den Prompt-Body). Modi `--check` (CI) und `--apply` (Maintainer).
- **SessionStart-Hook erweitert** (`.claude/hooks/session_start.py`): liest den Pro-Mode-Marker und ergaenzt bei aktiver Aktivierung einen System-Reminder im `additionalContext`, der den Orchestrator anweist, die `-pro`-Varianten zu dispatchen.
- **Auto-Routing-Block fuer Codex/Copilot** (`scripts/sync-platforms.py:AUTO_ROUTING_BLOCK_DE`): Pro-Mode-Erkennung in jedem generierten `*/skills/*/SKILL.md`, da diese Plattformen keinen SessionStart-Hook haben.
- **`legal-status`-Erweiterung:** neuer `pro_mode`-Block im JSON-Output und ein eigener Block im Text-Output mit Marker-Pfad, Set-Datum und Vollstaendigkeits-Check der Agent-Varianten.
- **Vier Commands Pro-Mode-aware:** `/legal-audit`, `/legal-doc-check`, `/legal-update`, `/legal-audit-de-update` enthalten jetzt eine "Pro-Mode-Awareness"-Sektion (vor dem Pflichtablauf) plus eine Agent-Marker-Tabelle (am Ende), die Default- und Pro-Mode-Dispatch-Namen gegenueberstellt.

### Fixed

- **Codex-Marketplace (`.agents/plugins/marketplace.json`)** verwendet jetzt `{"source":"github","repo":"FutureRootsDE/legal-audit-de"}` statt `{"source":"local","path":"./"}`. Das Discriminator-Schema ist per [plugin-marketplaces.md](https://code.claude.com/docs/en/plugin-marketplaces) korrekt; der bisherige `local`-Wert hat den `codex plugin marketplace add FutureRootsDE/legal-audit-de`-Workflow gebrochen (resolves den Codex-Anteil von Issue #3, das bisher nur auf Claude-Seite gefixt war).
- **Claude-Marketplace (`.claude-plugin/marketplace.json`)** auf das gleiche Schema umgestellt: `{"source":"github","repo":"FutureRootsDE/legal-audit-de"}` (statt `"source": "./"`). Konsistente Discriminator-Form auf beiden Plattformen.

### Architektur-Hinweise

- **Pro-Mode ist nicht-destruktiv:** Toggle veraendert **keine** Agent-Files, sondern setzt nur Marker im user-scope-Persistenz-Verzeichnis. Damit ueberlebt der Pro-Mode-Status `/plugin install`, Marketplace-Refresh und `/legal-audit-de-update`.
- **Atomicity:** Marker-Writes nutzen `tempfile.mkstemp` + `os.replace`, was unter POSIX atomar ist. Halbe Marker-States koennen nicht entstehen.
- **Drift-Schutz:** CI (`validate.yml`) prueft sowohl `sync-platforms.py --check` als auch `sync-pro-variants.py --check`. Aenderungen am 1M-Agent-Body propagieren via `sync-pro-variants.py --apply` in die `-pro`-Varianten.

### Bewusst NICHT enthalten (geplant, ohne feste Versionsnummer)

- **`--chunked`-Flag** fuer `/legal-audit` (sequentielle Multi-Pass-Ausfuehrung fuer Codebases > ~150 KB). Saubere Trennung von Concerns: Pro-Mode = Modell-Swap; `--chunked` = Execution-Strategie (auch fuer Max/Team-User nuetzlich). Eigenes Spec, eigener PR.

---

## [1.3.1] — 2026-05-09

### Hintergrund

Schliesst die Codex-spezifischen Luecken aus v1.3.0. Diese Version geht zu **100 %** auf den ersten externen Community-Beitrag zum Repo zurueck — herzlichen Dank an [@AllstarGER](https://github.com/AllstarGER) fuer PR [#1](https://github.com/FutureRootsDE/legal-audit-de/pull/1), der nicht nur die Codex-spezifischen Plugin-Metadaten beigesteuert, sondern auch einen kritischen Frontmatter-Order-Bug aus v1.3.0 gefixt und das Ergebnis tatsaechlich gegen die echte Codex CLI verifiziert hat (`HOME=/tmp/... codex plugin marketplace add /tmp/legal-audit-de`). Squash-merged in Commit `5b1b212`.

### Added

- **Native Codex plugin metadata:** `.codex-plugin/plugin.json` (mit `interface`-Block: `displayName`, `category: "Compliance"`, `capabilities: ["Interactive", "Write"]`, `defaultPrompt`, `brandColor`) und `.agents/plugins/marketplace.json` (mit `policy.installation`/`policy.authentication`), beide generiert von `scripts/sync-platforms.py`. Damit ist das Repo erstmals via `codex plugin marketplace add FutureRootsDE/legal-audit-de` direkt als Codex-Plugin installierbar — analog zu `.claude-plugin/plugin.json` fuer Claude Code.
- **`validate_frontmatter_start()`** in `scripts/sync-platforms.py` — prueft nach jedem `sync()`-Lauf, dass jede generierte Adapter-Datei mit `---\n` an Byte 0 startet. Exit 1 bei Verletzung.

### Changed

- **Frontmatter-Order-Fix:** generierte Codex- und Copilot-Adapter (`*/agents/*.md`, `*/prompts/*.md`, `*/skills/*/SKILL.md`) hatten in v1.3.0 den `<!-- AUTO-GENERATED -->`-Kommentar VOR dem YAML-Frontmatter. Damit stand `---` nicht an Byte 0 — viele Markdown-Plugin-Loader (inkl. Codex) erkennen Frontmatter nur an Position 0. Die Reihenfolge ist jetzt: Frontmatter → Auto-Generated-Kommentar → Body.
- **`python` → `python3`** in README.md, README.en.md, AGENTS.md, CONTRIBUTING.md, PORT_HEADER (sync-platforms.py). Portabler auf Ubuntu-CI und Linux ohne `python`-Symlink.
- **DRY-Refactor** in `scripts/sync-platforms.py`: gemeinsamer Helper `render_ported_markdown()` ersetzt drei dupliziert geschriebene Render-Bloecke in `port_command`/`port_agent`/`port_skill`.

---

## [1.3.0] — 2026-05-09

### Hintergrund

Erstes plattform-uebergreifendes Release. `legal-audit-de` ist ab v1.3.0 zusaetzlich zu Claude Code auch auf **OpenAI Codex CLI** und **GitHub Copilot CLI** lauffaehig — unter Beibehaltung von `.claude/` als Source of Truth. Adapter werden via Generator (`scripts/sync-platforms.py`) deterministisch erzeugt; CI blockt PRs bei Drift.

### Added

- **Multi-Platform-Support:**
  - Neues Verzeichnis `.codex/` mit `config.toml`, `prompts/` (8 Prompts), `agents/` (3 Agents), `skills/` (4 Skills mit Auto-Routing).
  - Neues Verzeichnis `.github/prompts/`, `.github/agents/`, `.github/skills/` fuer GitHub Copilot CLI.
  - `AGENTS.md` (Top-Level) als plattform-uebergreifender Eintrittspunkt — wird von Codex automatisch geladen.
  - `.github/copilot-instructions.md` als Copilot-CLI-Top-Level-Instructions.
- **Sync-Tooling:** `scripts/sync-platforms.py` mit `--check` (CI), `--apply` (Maintainer), `--verbose`. Erzeugt aus `.claude/`-Source deterministisch alle Plattform-Adapter, ersetzt Tool-Namen und Pfad-Variablen, injiziert Auto-Routing-Block in Skills.
- **GitHub Actions:**
  - `.github/workflows/validate.yml` — bei jedem Push/PR: Sync-Check, Disclaimer-Check (Knowledge Base + Templates), Platzhalter-Scan, Markdown-Lint.
  - `.github/workflows/release.yml` — bei Tag-Push (`v*.*.*`): Pre-Release-Validation, Bundle-Build pro Plattform (Claude/Codex/Copilot ZIPs), automatische GH-Release-Erstellung mit aus CHANGELOG extrahierten Notes.
- **Pre-Write-Disclaimer-Check** im `legal-text-writer`-Agent — schliesst die Luecke auf Codex/Copilot, wo der `PostToolUse`-Hook fehlt.

### Changed

- **README.md / README.en.md:** Neuer "Installation"-Abschnitt mit getrennten Sektionen fuer Claude Code, Codex CLI und Copilot CLI; Tagline und Badges um Multi-Platform-Hinweis erweitert; Architektur-Tree zeigt Source-of-Truth- und Generator-Markierungen; Roadmap aktualisiert.
- **`legal-text-writer`-Agent** (`.claude/agents/legal-text-writer.md`): neue Sektion "Pre-Write-Disclaimer-Check (Plattform-uebergreifend)" mit explizitem Vorgehen vor jedem Write/create. In Claude Code redundant (Hook validiert ohnehin), auf Codex/Copilot die einzige Sicherung.
- **Auto-Routing in Skills** (Codex/Copilot-Versionen): jedes generierte `SKILL.md` enthaelt einen Auto-Routing-Block, der erklaert, wie das Skill `knowledge/INDEX.md` selbst liest und passende KB-Chunks zieht — Ersatz fuer fehlende SessionStart-/UserPromptSubmit-Hooks. Source-Skills in `.claude/skills/` bleiben unveraendert (Hooks decken das dort ab).

### Fixed

- v1.2.0 retroaktiv getaggt (Commit `c832bcb`), damit das Tag-zu-Commit-Mapping konsistent bleibt fuer den Release-Workflow.

### Limitations (dokumentiert)

- **Kein WebSearch** in Codex/Copilot — Tier-1-Verifikation laeuft nur via WebFetch/`http.get` auf der Whitelist-Domain-Liste.
- **chrome-devtools-mcp** fuer `/legal-audit-live` benoetigt MCP-Server-Konfiguration auf Codex/Copilot; in Claude Code direkt verfuegbar.
- **`model:`-Felder** in Custom Agents werden auf Copilot CLI ignoriert; Codex-User waehlen aequivalentes Modell mit grossem Kontext.

---

## [1.2.0] — 2026-05-08

### Hintergrund

Erstmaliger Vollzug von `/legal-update --all` ueber die gesamte KB (63 Dateien) durch sieben parallele `legal-researcher`-Subagenten (Claude Opus 4.7 [1M]). Tier-1-Verifikation gegen `eur-lex.europa.eu`, `gesetze-im-internet.de`, `curia.europa.eu`, `bundesgerichtshof.de`, `rechtsprechung-im-internet.de`, `edpb.europa.eu`, `datenschutzkonferenz-online.de`, `bfdi.bund.de` sowie alle 16 Landesdatenschutzbehoerden. Hybrid-Verifikation via dejure.org/rewis.io/openjur.de wo direkter Tier-1-Fetch nicht verfuegbar.

### Fixed (kritische Aktenzeichen-Korrekturen, Tier-1-verifiziert)

- **`urteile/bgh-inbox-werbung.md`, `gesetze/uwg.md`, `themen/email-marketing.md`, `checklisten/audit-content-blog.md`:** Aktenzeichen "Inbox-Werbung II" korrigiert von `BGH I ZR 186/17` (= App-Zentrum-Verfahren) auf **`BGH I ZR 25/19, 13.01.2022`**.
- **`themen/siegel-werbung.md`:** Aktenzeichen "Testsiegel" korrigiert von `BGH I ZR 93/20` auf **`BGH I ZR 134/20, 15.04.2021`** (Testsiegel auf Produktabbildung).
- **`themen/impressum.md`:** Aktenzeichen "Zwei-Klick-Regel" korrigiert von `BGH I ZR 151/02` (= Markenrechtsfall "Jeans I/II") auf **`BGH I ZR 228/03, 20.07.2006`**.
- **`themen/fotos-dritter-kug.md`:** Aktenzeichen OLG Koeln (KUG/DSGVO) korrigiert von `15 U 66/18` auf **`15 U 110/18, 08.10.2018`**.
- **`themen/verarbeitungsverzeichnis.md`:** Falsche Tenor-Zuordnung korrigiert: `LG Mainz 3 O 12/20` ist **5.000 EUR Schadensersatz wegen rechtswidriger SCHUFA-Meldung (Art. 82 DSGVO)**, nicht "1,24 Mio Bussgeld VVT-Maengel".
- **`gesetze/pangv.md`:** Aktenzeichen OLG Hamburg korrigiert von `3 U 37/22` auf **`3 W 38/22, 12.12.2022`**.
- **`gesetze/uwg.md`, `themen/email-marketing.md`, `themen/tool-katalog.md`:** Falscher Verweis auf "§ 7 Abs. 4 UWG" entfernt — dieser Absatz existiert nicht. Korrektur auf Abs. 2 (telefonisch) bzw. Abs. 3 (Email-Bestandskunden-Ausnahme).
- **`themen/werbekennzeichnung.md`:** Pamela-Reif-Verwechslung behoben — `BGH I ZR 90/20` betraf tatsaechlich Luisa-Maxime Huss; Pamela-Reif-Verfahren (OLG Karlsruhe 6 U 38/19) wurde in Revision zurueckgenommen.
- **`themen/tool-katalog.md`:** § 7 Abs. 2 Nr. 3 UWG (Newsletter) korrigiert auf Nr. 2.

### Added (neue Tier-1-Urteile seit letztem KB-Stand)

- **`gesetze/bgb-agb.md`, `themen/button-loesung.md`, `checklisten/audit-saas.md`, `audit-ecommerce.md`, `general-pre-launch.md`:** **`BGH I ZR 159/24, 09.10.2025`** (Online-Maklervertrag) — Bereicherungsanspruch ausgeschlossen bei fehlender Button-Loesung.
- **`themen/preisangaben.md`, `checklisten/audit-ecommerce.md`, `general-pre-launch.md`:** **`BGH I ZR 183/24, 09.10.2025`** (Streichpreis-Werbung) — verschaerfte Anforderungen § 11 PAngV.
- **`themen/ki-content.md`:** **`OLG Hamburg 5 U 104/24, 10.12.2025`** (LAION-Berufung) — KI-Training auf Fotos urheberrechtlich erlaubt, Revision zugelassen.
- **`themen/cookie-consent.md`:** **`EuGH C-604/22, 07.03.2024`** (IAB Europe) — TC String ist personenbezogenes Datum.
- **`urteile/bgh-google-fonts.md`, `urteile/eugh-schrems-ii.md`:** **`EuGH C-340/21, 14.12.2023`** als Folgeentscheidung Schrems II.
- **`themen/werbekennzeichnung.md`:** **`BGH I ZR 35/21, 13.01.2022`** (Influencer III) — Kennzeichnungspflicht bei Eigen-Werbung.
- **`themen/social-media-datenschutz.md`:** **`OVG SH 4 LB 20/13, 25.11.2021`** (Facebook-Fanpage-Deaktivierung).
- **`urteile/eugh-meta-bundeskartellamt.md`:** Folge-Verfahrensende OLG Duesseldorf 10.10.2024.
- **`urteile/eugh-schrems-ii.md`:** DPF-Beschluss 10.07.2023 (CELEX 32023D1795) verifiziert.

### Changed (strukturelle Updates)

- **AI Act-Stufenplan einheitlich** in allen 6 Checklisten + `themen/ki-content.md` + `ki-transparenz.md`: 02.02.2025 (verbotene Praktiken + KI-Kompetenz Art. 4) / 02.08.2025 (GPAI-Pflichten) / 02.08.2026 (Vollanwendung Hochrisiko-Pflichten + Wasserzeichen).
- **BFSG-Pruefpunkte ergaenzt** in `audit-saas.md`, `audit-ecommerce.md`, `audit-landingpage.md`, `general-pre-launch.md` (anwendbar seit 28.06.2025).
- **DDG-Cross-Refs** korrigiert in `themen/impressum.md`, `themen/social-media-datenschutz.md` — § 5 DDG (Impressum), § 33 DDG (Bussgelder).
- **TDDDG URL-Korrektur:** `gesetze-im-internet.de/tdddg/` liefert HTTP 404; `/ttdsg/` bleibt offizieller Pfad.
- **Behoerden-Daten verifiziert:** Alle 16 Landesdatenschutzbehoerden + BfDI gegen offizielle Webseiten gegengeprueft. BayLDA-Praesident Michael Will (ernannt 01.02.2025), BlnBDI Meike Kamp, LDI NRW Postfach 20 04 44 (40102 Duesseldorf), BfDI-Status (Specht-Riemenschneider, Ruecktritt 17.03.2026 dokumentiert, Nachfolge-Wahl noch offen).
- **DSK-Beschluss-Liste** in `behoerden/dsk-beschluesse.md` mit 8 neuen Beschluessen 2024-2025 ergaenzt.
- **EDSA-Guidelines** in `behoerden/edsa-leitlinien.md` mit 9 neuen Guidelines/Recommendations 2024-2026 ergaenzt; Consent-or-Pay als Opinion 08/2024 praezisiert.
- **CMP-Pricing aktualisiert** in `anwaelte-tools/tools-consent-mgmt.md` (Stand 2026-05-08): Usercentrics, Cookiebot, Borlabs Cookie, Klaro, Osano.
- **Generator-Pricing aktualisiert** in `anwaelte-tools/tools-generatoren.md`: eRecht24 (Basic 30/Business 80/Enterprise 180/Ultimate 1600 EUR mtl.), IT-Recht-Kanzlei, datenschutz-generator.de.
- **Klarstellung Fachanwalts-Bezeichnung:** "Fachanwalt fuer Datenschutzrecht" existiert nicht — siehe `anwaelte-tools/fachanwaelte-it-recht.md`.

### Removed

- **ODR-Plattform-Pflicht** entfernt aus `checklisten/audit-ecommerce.md`, `general-pre-launch.md`, `anwaelte-tools/tools-aufsichtsbehoerden.md` (Plattform abgeschaltet 20.07.2025 via VO (EU) 2024/3228).
- **NetzDG-Bezug** in `checklisten/audit-content-blog.md` ersetzt durch DSA (DSA voll anwendbar seit 17.02.2024, NetzDG durch DDG-Begleitgesetz aufgehoben).

### Statistik

- **Verarbeitete Dateien:** 63 (alle KB-Dateien).
- **Frontmatter-Updates** auf `aktualisiert: 2026-05-08`: 62.
- **Substantielle Inhalts-Edits:** 36 Dateien.
- **Platzhalter:** 42 → 18 (24 aufgeloest, 57% Reduktion).
- **Tier-1-Verifikations-Aufrufe:** ~85 WebFetch + ~48 WebSearch.
- **KB-Version:** 1.1 → 1.2.

### Hinweise fuer Anwender

- **EUR-Lex und curia.europa.eu liefern via WebFetch oft leere Antworten** (JS-Rendering). Bei produktiver Nutzung der KB jeden Aktenzeichen-Eintrag manuell im Browser auf eur-lex/curia/rechtsprechung-im-internet.de oeffnen.
- **Pricing-Werte** in `anwaelte-tools/tools-consent-mgmt.md` und `tools-generatoren.md` haben Tageswert 2026-05-08 — Anbieter passen Tarife oft an. Alle Werte tragen explizites Datum.
- **Eckert Rechtsanwaelte** (`eckert-rechtsanwaelte.de`) leitet auf `knolle.de` (KNOLLE SOCIETAeT, Offenbach) um — Profil passt nicht. Empfehlung: Eintrag beim naechsten Update entfernen.
- **DPF-Periodenueberpruefung** der EU-Kommission noch offen — bei Veroeffentlichung Update.
- **Verbleibende 18 Platzhalter** in 16 Dateien: bewusst belassen weil Tier-1-Quelle aktuell nicht aufloesbar oder Information noch nicht oeffentlich (z.B. KI-Marktueberwachungsgesetz-Status, erste BSI-NIS2-Bussgelder, BFSG-Erstrechtsprechung). Naechster `/legal-update --fix-pending` empfohlen Q3-2026.

---

## [1.1.0] — 2026-04-21

### Added

- Marketplace-Konfiguration fuer Claude-Code-Plugin-Distribution.
- `/legal-audit-de-update`-Skill fuer KB-Aktualisierung.

---

## [1.0.0] — 2026-04-21

### Added

- Initiales Open-Source-Release.
- Vollstaendige Knowledge Base fuer DE/EU-Rechtsaudits (DSGVO, BDSG, TDDDG, UWG, BGB/AGB, DDG, DSA, DMA, AI Act, BFSG, UrhG, MarkenG, NIS2-BSIG, PAngV).
- Sieben Slash-Commands (`/legal-audit`, `/legal-audit-live`, `/legal-doc-check`, `/legal-kb`, `/legal-verify`, `/legal-update`, `/legal-status`).
- Drei Custom-Agents auf Claude Opus 4.7 [1M]: `legal-auditor`, `legal-researcher`, `legal-text-writer`.
- Hook-System fuer kontextschonendes On-Demand-Loading der KB.
- Audit-Templates und Clean-Versionen pro Finding.

---

[1.2.0]: https://github.com/FutureRootsDE/legal-audit-de/releases/tag/v1.2.0
[1.1.0]: https://github.com/FutureRootsDE/legal-audit-de/releases/tag/v1.1.0
[1.0.0]: https://github.com/FutureRootsDE/legal-audit-de/releases/tag/v1.0.0
