---
aktualisiert: 2026-12-25
quelle-primaer: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
gilt-fuer: n8n-Workflow-Exports (JSON), self-hosted und Cloud
verifiziert-am: 2026-11-15
teilverifiziert-am: 2026-12-25
geltungsbereich: [DE, EU]
---
> **Haftungsausschluss — Keine Rechtsberatung**
>
> Dieses Dokument wurde von einer KI (Claude, Anthropic) erstellt. Es ist
> **keine Rechtsberatung** im Sinne des § 2 RDG. n8n-Workflows sind oft
> "schattenhafte" Datenverarbeitung, die in Verarbeitungsverzeichnissen und
> Datenschutzerklaerungen fehlt. Vor jeder Produktiv-Nutzung pruefen.
>
> **Stand:** 2026-11-14

# Audit-Checkliste: n8n-Workflows

## Kurz-Ueberblick

n8n-Workflows orchestrieren Datenfluesse zwischen Systemen (APIs, Datenbanken, Webhooks). DSGVO-Risiko entsteht durch:
1. **Versteckte Drittanbieter-Aufrufe** (oft US-APIs in `httpRequest`-Nodes ohne AVV)
2. **PII in Execution-Logs** (n8n speichert vollstaendige Payloads; Standard-Pruning nach 336 Stunden bzw. 10.000 Executions, pruefen, ob ueberschrieben)
3. **Webhook-Endpunkte ohne Auth** (DSGVO Art. 32 — Integritaet/Vertraulichkeit)
4. **Cron-gesteuerte Batch-Verarbeitung** ohne Fehler-Alerting

## Vorab: Workflow-JSON besorgen

```bash
# n8n REST API
curl -H "X-N8N-API-KEY: $N8N_API_KEY" \
  https://n8n.example.com/api/v1/workflows/WORKFLOW_ID > workflow.json
```

Oder Export ueber n8n-UI (Einstellungen → Export JSON).

## Pass 1: PII-Identifikation im Workflow

Ziel: jeder Node und jede Expression identifizieren, die mit PII arbeitet.

- [ ] **Trigger-Nodes** — wo kommen Daten rein?
  - `webhook` — was postet der Webhook? Welches externe System?
  - `scheduleTrigger` / `cron` — welche Quelle wird abgefragt?
  - `emailImap` — liest E-Mails mit? Dann PII im Payload!
- [ ] **Code-Nodes** (`code`, `function`) — Custom JavaScript/Python, das PII verarbeiten kann
  - Werden Daten geloggt via `console.log`? → landet in Execution-Log
  - Werden Daten transformiert oder aus dem Workflow weitergegeben?
- [ ] **HTTP-Request-Nodes** (`httpRequest`) — API-Calls
  - Target-URL auf US-Hosts pruefen (openai.com, api.anthropic.com, api.elevenlabs.io, fal.ai, api.mistral.ai)
  - Headers enthalten Auth-Token? → Credential-Pruefung
  - Body enthaelt PII?
- [ ] **Datenbank-Nodes** (`postgres`, `mysql`, `mongoDb`) — was wird gelesen/geschrieben?
- [ ] **File-Nodes** — lokale Dateien mit PII (Downloads, Uploads)
- [ ] **Email-Nodes** (`emailSend`, `gmail`) — Empfaenger + Inhalte

### Ergebnis: Provider-Matrix aufstellen

| Node-Typ | Anzahl | Provider | Drittland? | AVV? | Rechtsgrundlage (Art. 6 Abs. 1)? | Drittlandmechanismus (Kap. V)? |
|----------|--------|----------|-----------|------|----------------------------------|--------------------------------|
| httpRequest → OpenAI | z.B. 3 | OpenAI Inc. | USA | ? | Art. 6 Abs. 1 lit. f | DPF-Status am Audittag pruefen, sonst SCC mit Transferpruefung |
| httpRequest → Anthropic | 2 | Anthropic PBC | USA | ? | Art. 6 Abs. 1 lit. f | DPF-Status am Audittag pruefen, sonst SCC mit Transferpruefung |
| httpRequest → FAL.ai | 1 | FAL Labs | USA | ? | Art. 6 Abs. 1 festlegen | DPF-Status am Audittag pruefen, sonst SCC mit Transferpruefung |
| httpRequest → ElevenLabs | 1 | ElevenLabs Inc. | USA | ? | Art. 6 Abs. 1 festlegen | DPF-Status am Audittag pruefen, sonst SCC mit Transferpruefung |
| postgres | 2 | Eigene DB (Hetzner) | DE | n/a | n/a | n/a |

## Pass 2: Drittland-/Drittanbieter-Transfers

- [ ] Fuer JEDEN externen Provider: existiert AVV? (Tier-1-Pflicht)
- [ ] US-Provider: DPF-Status pruefen (dataprivacyframework.gov → Unternehmenssuche)
- [ ] Nicht-DPF-Provider: SCCs unterzeichnet?
- [ ] TIA dokumentiert bei sensitiven Daten (Art. 46 DSGVO + Schrems II)
- [ ] Provider in Datenschutzerklaerung des Verantwortlichen aufgelistet?
- [ ] Sub-Prozessor-Changes monitoren (Provider-Vendor-Seiten abonnieren)

### Typische Provider in n8n-Workflows (AI-Content-Stack)

| Provider | Land | Typische AVV | Besonderheit |
|----------|------|-------------|--------------|
| OpenAI | USA | ja (DPA) | DPF-Status am Audittag pruefen (dataprivacyframework.gov) |
| Anthropic | USA | ja (DPA) | Vertragsunterlagen und DPF-Status am Audittag pruefen |
| Mistral | FR | ja | Sitz und Vertragsunterlagen am Audittag pruefen |
| ElevenLabs | USA | ja | DPF-Status am Audittag pruefen; ohne Angemessenheitsgrundlage geeignete Garantien (Art. 46 DSGVO, i. d. R. SCC) |
| FAL.ai | USA | ja | DPF-Status am Audittag pruefen; ohne Angemessenheitsgrundlage geeignete Garantien (Art. 46 DSGVO, i. d. R. SCC) |
| Stability AI | UK/USA | ja | SCC/Ade-Abkommen UK |
| Google Cloud (Vertex AI) | EU-Region waehlen | ja | DPF-Status am Audittag pruefen; bei DPF keine SCC erforderlich |
| Azure OpenAI | EU-Region waehlen | ja | Vertragsunterlagen und DPF-Status am Audittag pruefen |

## Pass 3: n8n-spezifische Datenpersistenz

n8n speichert Workflow-Executions in PostgreSQL — **jede Execution enthaelt die vollstaendigen Payloads**.

- [ ] **Execution-Data-Retention** konfiguriert?
  - Environment: `EXECUTIONS_DATA_PRUNE=true`
  - `EXECUTIONS_DATA_MAX_AGE=336` (Stunden, z.B. 14 Tage)
  - Standard n8n: Pruning aktiv, 336 Stunden bzw. 10.000 Executions; pruefen, ob diese Werte ueberschrieben (z. B. Pruning abgeschaltet) wurden
- [ ] **Execution-Data-Save-On-Success** — bei erfolgreichen Durchlaeufen: Full / Minimal / None
- [ ] **Execution-Data-Save-On-Error** — bei Fehlern: Full empfohlen fuer Debug, aber Retention kurz halten
- [ ] **Execution-Data-Save-Manual-Executions** — Dev-Runs im Produktiv-DB: abschalten
- [ ] **Binary-Data-Storage**: FS / S3 — Retention-Job noetig
- [ ] **Credentials**: verschluesselt mit `N8N_ENCRYPTION_KEY` (laut n8n-Doku zufaelliger Schluessel in ~/.n8n, Stand 2026-11-14; Schluessel getrennt vom DB-Backup sichern)
- [ ] **PostgreSQL-Backups**: verschluesselt (Art. 32 Abs. 1 lit. a DSGVO); Aufbewahrungsdauer nach Erforderlichkeit festlegen und begruenden (Art. 5 Abs. 1 lit. e); 30 Tage als Praxiswert

### PostgreSQL-Query fuer Execution-Payloads (Audit)

```sql
-- Alte Executions mit PII finden
SELECT id, "workflowId", "startedAt", mode, status, LENGTH(data::text) AS payload_size
FROM execution_entity
WHERE "startedAt" < NOW() - INTERVAL '14 days'
ORDER BY "startedAt" DESC
LIMIT 100;

-- Anzahl Executions pro Workflow (last 30d)
SELECT "workflowId", COUNT(*) AS exec_count
FROM execution_entity
WHERE "startedAt" > NOW() - INTERVAL '30 days'
GROUP BY "workflowId"
ORDER BY exec_count DESC;
```

## Pass 4: Webhook-Security

Webhook-Endpunkte sind oeffentlich erreichbar und oft das schwaechste Glied.

- [ ] **Auth-Header** konfiguriert (`X-API-Key` oder HMAC-Signatur)?
- [ ] **Rate-Limiting** vor n8n (Traefik / Cloudflare)?
- [ ] **TLS** zwingend (kein HTTP, kein self-signed)?
- [ ] **IP-Whitelisting** moeglich? (bei B2B oft ja)
- [ ] **CORS-Konfiguration** streng?
- [ ] **HMAC-Verification** im Workflow (Code-Node, das Signatur vs. Shared Secret prueft)?
- [ ] **Webhook-URL** nicht geleakt in Repo/README (Geheim halten)?

## Pass 5: KI-Spezifisch (AI Act-Stufung)

Anwendbarkeit (Stand 2026-12-25, inkl. VO (EU) 2026/1744 Digital Omnibus on AI): Verbotene Praktiken (Art. 5) seit **02.02.2025** (neue NCII/CSAM-Verbote seit 02.12.2026), **KI-Kompetenz** (Art. 4) seit **02.02.2025** (seit 27.07.2026 Verhaltenspflicht), GPAI-Pflichten seit **02.08.2025**, **Art. 50 Transparenz seit 02.08.2026 anwendbar** (auch fuer Altbestand: Uebergangsfrist fuer die Markierung nach Art. 111 Abs. 4 am 02.12.2026 abgelaufen), Hochrisiko Anhang III ab 02.12.2027, Anhang I ab 02.08.2028. n8n-Workflows mit KI-Nodes: das **Unternehmen** ist Betreiber/Bereitsteller, nicht n8n — Abgrenzung Anbieter/Betreiber pro Workflow dokumentieren.

Bei KI-lastigen Workflows (Claude/GPT fuer Content-Generierung, Flux/Ideogram fuer Bilder, ElevenLabs fuer TTS):

- [ ] **KI-Kompetenz** Art. 4 KI-VO n. F. (seit 27.07.2026 i. d. F. VO (EU) 2026/1744): Anbieter und Betreiber ergreifen **Massnahmen zur Unterstuetzung** der KI-Kompetenz — keine Pflicht, ein bestimmtes Kompetenzniveau zu **garantieren** (Art. 4 Abs. 1 Satz 2 n. F.); Workflow-Entwickler / Operatoren trotzdem geschult/sensibilisiert und Nachweis dokumentieren
- [ ] **Prompt-Inhalte** ohne PII (oder mit Consent)
- [ ] **Output-Verantwortlichkeit**: KI-Halluzinationen erkennen, manueller Review-Schritt
- [ ] **Bias in AI-Entscheidungen** bei Klassifikation (z.B. Content-Kategorisierung)
- [ ] **Kennzeichnung** bei KI-generiertem Output: Die maschinenlesbare Markierung nach Art. 50 Abs. 2 AI Act (seit Fristablauf am 02.12.2026 auch fuer Altbestand, Art. 111 Abs. 4 i.d.F. VO (EU) 2026/1744) trifft den Anbieter des KI-Systems. Der Workflow-Betreiber hat die Pflichten nach Art. 50 Abs. 4 AI Act (Deepfakes; Texte zu Angelegenheiten von oeffentlichem Interesse ohne menschliche Ueberpruefung und redaktionelle Verantwortung). Eigene Anbieterrolle nur, wenn ein eigenes KI-System unter eigenem Namen bereitgestellt wird
- [ ] Bei Chatbot-artigen Workflows (n8n Bot auf Social/Discord/Slack mit Nutzerinteraktion): **Art. 50 Abs. 1** Chatbot-Hinweis sicherstellen
- [ ] **Verbotene Praktiken** Art. 5 AI Act ausgeschlossen (Social Scoring, Subliminal-Manipulation in Marketing-Workflows!)
- [ ] **DSFA** bei systematischer und umfassender Bewertung persoenlicher Aspekte natuerlicher Personen auf Grundlage automatisierter Verarbeitung einschliesslich Profiling, die als Grundlage fuer Entscheidungen mit Rechtswirkung oder aehnlich erheblicher Beeintraechtigung dient (Art. 35 Abs. 3 lit. a DSGVO)
- [ ] **Training auf Nutzerdaten** bei Provider ausschalten: Trainingseinstellung im Anbietervertrag/Konto pruefen
- [ ] **GPAI-Modell-Provider-Compliance**: Pruefen, dass Anbieter (OpenAI, Anthropic, Mistral, Google) GPAI-Pflichten Art. 53 ff. erfuellen (Trainings-Daten-Summary, Copyright-Konformitaet). Hinweis: Die direkten Durchsetzungsbefugnisse des **Bueros fuer Kuenstliche Intelligenz** nach Art. 75a bis 75d KI-VO n. F. treffen **nicht pauschal alle GPAI-Anbieter**, sondern **nur Akteure nach Art. 75 Abs. 1 KI-VO n. F.** (Anbieter bestimmter GPAI-basierter KI-Systeme, bei denen Modell und System aus derselben Hand stammen, sowie KI-Systeme, die eine VLOP/VLOSE i. S. v. VO (EU) 2022/2065 bilden oder darin integriert sind). Die Pflichten der Anbieter von KI-Modellen mit allgemeinem Verwendungszweck (Art. 53 ff.) beaufsichtigt ausschliesslich die Kommission ueber das Buero fuer Kuenstliche Intelligenz (Art. 88 Abs. 1 KI-VO); Art. 75 Abs. 1 n. F. betrifft KI-Systeme, im Uebrigen die nationalen Marktueberwachungsbehoerden.
- [ ] [[gesetze/ai-act]], [[themen/ki-transparenz]]

## Pass 6: Barrierefreiheit

n8n-Workflows sind Backend — keine direkte WCAG-Pruefung. Aber:

- [ ] Generierte Content-Outputs (Blog-Posts, Podcasts) auf Barrierefreiheit pruefen
- [ ] Untertitel bei generierten Videos (Audio-Beschreibungen fuer Hoerbeeintraechtigte)
- [ ] Alt-Texte bei generierten Bildern (KI kann das automatisch)

## Pass 7: Urheber / Marken

- [ ] **Scraping-Nodes** (WebScraper, HTTP-Scraper) — Robots.txt respektieren, Nutzungsbedingungen der Quelle
- [ ] **RSS-Feeds** — meist erlaubt, aber keine massive Content-Uebernahme ohne Quellenangabe
- [ ] **Stock-API-Nodes** (Unsplash API, Pexels) — Lizenzbedingungen im Workflow-Output dokumentieren
- [ ] **KI-Output-Rechte**: OpenAI/Anthropic-ToS pruefen zu Nutzungsrecht an generierten Inhalten
- [ ] **Markenrecht** bei automatisierten Social-Posts (keine Brand-Jacking)

## Pass 8: Logs / Retention / Monitoring

- [ ] n8n-Container-Logs (docker logs) — Rotation konfiguriert
- [ ] **Fehler-Alerting**: bei Cron-Job-Fehler Admin-Benachrichtigung (Slack, E-Mail, Discord)
  - Typisches Anti-Pattern: "stille" Cron-Fehler sind DSGVO-relevant (Art. 32 DSGVO Integritaet/Verfuegbarkeit)
- [ ] **Workflow-Audit-Log** wer hat welchen Workflow geaendert, als risikoangemessene Massnahme (Art. 32 Abs. 1 lit. b) und zur regelmaessigen Ueberpruefung (lit. d); n8n-User-Management mit Rollen bei mehreren Entwicklern empfohlen
- [ ] **Execution-Limits** (Timeout, Memory) konfiguriert — verhindert DoS
- [ ] **Disaster Recovery**: regelmaessiger PostgreSQL-Restore-Test (Art. 32 Abs. 1 lit. c und d DSGVO); Intervall risikobasiert festlegen (interne Vorgabe z. B. quartalsweise)
- [ ] **Datenpannen-Meldepflicht** (Art. 33 DSGVO 72h): Eskalations-Plan dokumentiert — siehe [[themen/meldepflicht-datenpanne]]
- [ ] **NIS2-Bezug**: bei besonders wichtiger oder wichtiger Einrichtung (§ 28 BSIG) n8n-Infrastruktur als IT-Asset im NIS2-Risiko-Management — siehe [[gesetze/nis2-bsig]]
- [ ] **Data Act (EU) 2023/2854** — zeitliche Staffelung pruefen (Art. 50, per Cellar CELEX:32023R2854 verifiziert):
  - **Kapitel VI** (Art. 23 ff., Wechsel zwischen Datenverarbeitungsdiensten) **gilt seit 12.09.2025**. Bei n8n-Cloud oder sonstigen Datenverarbeitungsdiensten pruefen, ob Portabilitaets-, Kuendigungs- und Uebergangspflichten greifen. Bietet der Betreiber seine n8n-Automatisierung Kunden als Dienst an, kann er selbst Anbieter eines Datenverarbeitungsdienstes sein (Art. 2 Nr. 8 Data Act; Pflichten Art. 23 ff.).
  - **Art. 29** (Wechselentgelte): vom 11.01.2024 bis **12.01.2027** nur ermaessigte Wechselentgelte (max. Selbstkosten); **ab 12.01.2027** vollstaendig verboten.
  - **Kapitel IV** (Art. 13, missbraeuchliche B2B-Vertragsklauseln): fuer Vertraege, die **nach dem 12. September 2025** geschlossen wurden, unmittelbar; fuer Altvertraege, die am oder vor dem 12. September 2025 geschlossen wurden, **ab 12. September 2027** unter der in Art. 50 genannten Voraussetzung (Vertrag unbefristet oder Laufzeitende fruehestens zehn Jahre nach dem 11. Januar 2024).
  - Severity MED

## Typ-spezifische Besonderheiten

- **n8n Cloud** (n8n.io SaaS) — Vertragspartner laut aktuellem n8n-DPA pruefen, AVV anfordern
- **Self-hosted** (eigener Server oder VPS): AVV mit dem Hoster abschliessen, volle Kontrolle ueber Logs/Retention
- **n8n auf Vercel/AWS** — Drittland-Pruefung Hosting-Provider zusaetzlich
- **Mehrere Workflows als Sub-Workflows**: Datenfluesse zwischen Workflows dokumentieren (ein Workflow-Aufruf = interne Verarbeitung, kein neuer Drittanbieter-Transfer)

## Typische Findings (Next.js-SaaS mit Automatisierung und n8n-Content-Pipelines)

### CRIT

- `N8N_ENCRYPTION_KEY` nicht getrennt vom DB-Backup gesichert (Credentials-Leak-Risiko bei Backup-Kompromiss)
- Webhook-Endpunkt ohne Auth mit PII-Payload
- httpRequest-Node sendet PII an US-API ohne AVV/SCC
- DB-Credentials im Klartext in Code-Node (nicht als Credential-Referenz)

### HIGH

- Cron-Fehler-Alerting fehlt → Datenverarbeitung kann stillschweigend stehen bleiben
- Workflow nicht im Verarbeitungsverzeichnis (Art. 30) gelistet
- KI-Provider-Aufruf ohne Hinweis in Datenschutzerklaerung des Verantwortlichen
- Kein Test-/Staging-Trennung (Entwickler testen an Produktiv-Daten)
- n8n-User-Management nicht aktiv (alle Nutzer mit Admin-Rechten)

### MED

- Pruning-Einstellungen pruefen (laut n8n-Doku Standard: Pruning an, Stand 2026-11-14)
- Execution-Data enthaelt vollstaendige E-Mail-Inhalte (PII-Minimisierung bei Save-Mode "Full")
- Code-Node macht `console.log(item)` mit PII → Container-Logs wachsen unkontrolliert
- Workflow-Versionskontrolle (Export zu Git) fehlt
- Credentials-Namen enthalten PII ("stripe_kunde_meier.com" statt "stripe_prod")

### LOW

- Workflow-Beschreibung / Node-Notes fehlen (Rechenschaftspflicht, Art. 5 Abs. 2 DSGVO)

## Empfohlene Workflow-Scans (halbautomatisch)

Beim Audit: JSON extrahieren und per Skript pruefen:

```bash
# Grep nach US-API-Calls im Workflow-JSON
grep -oE '"url": "https://[^"]+"' workflow.json | sort -u

# Suche nach unverschluesselten Credentials im JSON (sollte NIE sichtbar sein)
grep -iE '(apiKey|token|secret)":\s*"[^"]{8,}' workflow.json

# Webhook-Nodes ohne Auth-Header
jq '.nodes[] | select(.type == "n8n-nodes-base.webhook") | .parameters' workflow.json
```

## Siehe auch

- [[gesetze/dsgvo]] — Art. 30, 32, 33, 35, 46
- [[gesetze/bdsg]]
- [[gesetze/ai-act]]
- [[gesetze/nis2-bsig]]
- [[themen/avv-muster]]
- [[themen/drittland-transfer]]
- [[themen/verarbeitungsverzeichnis]]
- [[themen/tom]] — TOM-Kategorien fuer n8n-Infrastruktur
- [[themen/ki-transparenz]]
- [[themen/ki-content]]
- [[themen/meldepflicht-datenpanne]]
- [[urteile/eugh-schrems-ii]]
- [[checklisten/audit-saas]]
- [[anwaelte-tools/tools-scanner]]
- [[themen/beschaeftigtendatenschutz]]

---

## Aenderungsvermerk (2026-11-14, Batch F stale-only)

- Frontmatter und Disclaimer-Stand auf 2026-11-14 aktualisiert.
- Pass 8 (Data Act): Darstellung an Art. 50 VO (EU) 2023/2854 (Cellar CELEX:32023R2854, am 2026-11-14 geprueft) angeglichen — Kapitel VI gilt seit 12.09.2025, Art. 29 reduziert bis 12.01.2027 und ab 12.01.2027 Wechselentgelt-Verbot, Kapitel IV fuer Neuvertraege seit 12.09.2025 und fuer bestimmte Altvertraege ab 12.09.2027. Die zuvor Kapitel VI zugeordnete Altvertrags-Frist war falsch zugeordnet.
- Bestandspruefung (ausserhalb Pass 5): Normzitate durchgesehen; in der Datei zitiert werden Art. 5 Abs. 2, 6, 30, 32, 33, 35, 46 DSGVO sowie EuGH C-311/18 (Schrems II); "Art. 13" in Pass 8 meint den Data Act. Berichtigt am 2026-11-15: Die fruehere Aussage "alle Pflicht-Normzitate bestaetigt" und die Nennung von Art. 26, 28 DSGVO, § 59 UrhG und § 38 BDSG trafen nicht zu (im Text nicht verwendet). Keine Aktenzeichen ausserhalb bestehender KB-Belege. Pass 5 unberuehrt.
- Pass 5 (KI) wurde am selben Tag von einem anderen Agent aktualisiert; hier nicht angetastet.

## Aenderungsvermerk (2026-11-15)

- 2026-11-15: Korrekturen aus doppelter unabhaengiger Pruefung (Runde 1): n8n-Standard-Pruning (336 Stunden bzw. 10.000 Executions) statt "behalte alles"; Art. 50 Abs. 2 KI-VO als Anbieterpflicht, Workflow-Betreiber Art. 50 Abs. 4; DSFA-Tatbestand Art. 35 Abs. 3 lit. a vollstaendig.
- 2026-11-15: Korrekturen aus doppelter unabhaengiger Pruefung (Runde 2): Provider-Matrix in Rechtsgrundlage (Art. 6 Abs. 1) und Drittlandmechanismus (Kap. V) getrennt; Provider-Tabelle ohne feste DPF-Aussagen (am Audittag pruefen); Backups, Audit-Log und Restore-Test an Art. 32 Abs. 1, Art. 5 Abs. 1 lit. e ausgerichtet; Aufsicht ueber GPAI-Anbieter (Art. 88 Abs. 1 KI-VO); NIS2-Einrichtungsarten (§ 28 BSIG); Data-Act-Dienstanbieter (Art. 2 Nr. 8); Rechenschaftspflicht Art. 5 Abs. 2 statt Art. 30 fuer Workflow-Beschreibungen; Bestandsvermerk berichtigt; fluechtige Angaben (Encryption-Key-Default, Pruning-Default, Trainings-Defaults, n8n-Cloud-Sitz) durch Pruefhinweise ersetzt.

## Aenderungsvermerk (2026-12-25)

- Rechtsstand-Delta: KI-VO-Zeile auf Stand 2026-12-25 (Verbote NCII/CSAM seit 02.12.2026 anwendbar, Art. 113 Abs. 3 Buchst. a; Uebergangsfrist nach Art. 111 Abs. 4 am 02.12.2026 abgelaufen), Beleg Cellar CELEX:32026R1744. `quelle-primaer` ergaenzt (Leitnorm der Checkliste; Einzelbelege stehen am Pruefpunkt).
