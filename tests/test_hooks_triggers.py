"""Hygiene of .claude/hooks/triggers.json: reachable files, narrow and fast patterns."""
from __future__ import annotations

import json
import re
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KB = REPO / "knowledge"
CONFIG = json.loads((REPO / ".claude" / "hooks" / "triggers.json").read_text(encoding="utf-8"))
TRIGGERS = CONFIG["triggers"]
# INDEX.md is loaded by the SessionStart hook.
WITHOUT_TRIGGER = {"INDEX.md"}
MAX_SECONDS = 1.0

POSITIVE = {
    "Sind die Cookies ohne Einwilligung ok?": "themen/cookie-consent.md",
    "Gilt § 305 BGB hier?": "gesetze/bgb-agb.md",
    "AVV mit dem Hoster": "themen/avv-muster.md",
    "Unterliegen wir dem DMA?": "gesetze/dma.md",
    "Was verlangt der DSA?": "gesetze/dsa.md",
    "Verletzt der Name eine Marke?": "gesetze/markeng.md",
    "Foto nach KUG erlaubt?": "themen/fotos-dritter-kug.md",
    "Fotos Dritter auf der Website": "themen/fotos-dritter-kug.md",
    "das Recht am eigenen Bild": "themen/fotos-dritter-kug.md",
    "Unsere TOMs aktualisieren": "themen/tom.md",
    "§ 25 TDDDG": "gesetze/tdddg.md",
    "§ 26 BDSG": "gesetze/bdsg.md",
    "EuGH Planet49": "urteile/eugh-planet49.md",
    "EuGH C-252/21": "urteile/eugh-meta-bundeskartellamt.md",
    "Beschluss der DSK": "behoerden/dsk-beschluesse.md",
    "EDPB Guidelines": "behoerden/edsa-leitlinien.md",
    "Hinweise des BfDI": "behoerden/bfdi-leitfaeden.md",
    "Meldung an die Aufsichtsbehörde": "behoerden/landesbeauftragte-kontakte.md",
    "Was fordert die DSGVO?": "gesetze/dsgvo.md",
    "GDPR basics": "gesetze/dsgvo.md",
    "n8n Workflow auf DSGVO prüfen": "checklisten/audit-n8n.md",
    "Fallen wir unter den CRA?": "gesetze/cra.md",
    "Cyber Resilience Act und SBOM": "gesetze/cra.md",
    "Software-Stückliste fehlt": "gesetze/cra.md",
    "Produkthaftung für Software": "gesetze/produkthaftung.md",
    "Gilt die P2B-Verordnung?": "gesetze/p2b-vo.md",
    "AGB für gewerbliche Nutzer": "gesetze/p2b-vo.md",
    "Auskunftsersuchen eines Kunden": "themen/auskunftsanspruch.md",
    "Frist nach Art. 15 Abs. 3 DSGVO": "themen/auskunftsanspruch.md",
    "Art. 22 DSGVO": "themen/automatisierte-entscheidung.md",
    "Was regelt § 37a BDSG?": "themen/automatisierte-entscheidung.md",
    "Bonitätsprüfung im Checkout": "themen/automatisierte-entscheidung.md",
    "Profiling ohne Einwilligung nach DSGVO": "themen/automatisierte-entscheidung.md",
    "Kundenscoring einführen": "themen/automatisierte-entscheidung.md",
    "§ 26 Abs. 1 BDSG": "themen/beschaeftigtendatenschutz.md",
    "Bewerberdaten löschen": "themen/beschaeftigtendatenschutz.md",
    "Mitarbeiterüberwachung per Tool": "themen/beschaeftigtendatenschutz.md",
    "Flutter-App auf DSGVO prüfen": "checklisten/audit-mobile-app.md",
    "Rechts-Audit für unsere Android App": "checklisten/audit-mobile-app.md",
    "In-App-Käufe anbieten": "checklisten/audit-mobile-app.md",
    "Checkliste für unsere REST-API": "checklisten/audit-api.md",
    "API-Nutzungsbedingungen": "checklisten/audit-api.md",
    "Show the knowledge base overview": "en/SUMMARY.md",
}
NEGATIVE = [
    "Zeig mir die roadmap für Q3", "a savvy developer", "Die Kugel rollt", "Setze einen Marker im Code",
    "Lass Claude den Test schreiben", "start 32 workers", "smart 28 parts", "Das ist kritisch",
    "Frag Tom nach dem Review", "Spiegel den Branch", "cmp a.txt b.txt", "CSS pixel ratio",
    "data transfer object", "Wechsle den Cloud-Anbieter im Mock", "Welches Tool nutzt du?",
    "CPU profiling mit py-spy", "Lighthouse scoring erklären", "Generate an OpenAPI client", "Fix the REST API test",
    "Der Flutter Build schlägt fehl", "react-native upgrade", "Write an English summary of this file",
    "Crawl die Seite", "art 15 of the series", "Push den Branch in den Store", "Zeile 37a im Log",
]
ADVERSARIAL = ["recht am eigenen ", "foto ", "zitat ", "zertifikat ", "saas tool ", "welches tool ", "n8n ",
               "landing page ", "datenschutz ", "scraping ", "kanzlei ", "anwalt ", "blog ", "ai ", "text ",
               "a", " ", "-", "art. ", "§ ", "technisch",
               "flutter ", "rest api ", "profiling ", "scoring ", "§ 26 abs. ", "art. 15 ", "in app ", "push "]


def files_for(prompt: str) -> set[str]:
    return {f for t in TRIGGERS if re.search(t["pattern"], prompt) for f in t["files"]}


class TriggerHygiene(unittest.TestCase):
    def test_limits(self):
        self.assertEqual({"max_files": 4, "max_chars": 9000}, CONFIG["limits"])

    def test_patterns_compile_and_match_no_empty_text(self):
        for trigger in TRIGGERS:
            self.assertIsNone(re.compile(trigger["pattern"]).search(""), trigger["pattern"])

    def test_referenced_files_exist(self):
        for trigger in TRIGGERS:
            self.assertTrue(trigger["files"])
            for rel in trigger["files"]:
                self.assertTrue((KB / rel).is_file(), rel)

    def test_every_kb_file_is_reachable(self):
        existing = {p.relative_to(KB).as_posix() for p in KB.rglob("*.md")}
        referenced = {rel for trigger in TRIGGERS for rel in trigger["files"]}
        self.assertEqual(WITHOUT_TRIGGER, existing - referenced)

    def test_expected_matches(self):
        for prompt, rel in POSITIVE.items():
            with self.subTest(prompt):
                self.assertIn(rel, files_for(prompt))

    def test_section_37a_does_not_load_the_withdrawal_button_articles(self):
        self.assertNotIn("themen/button-loesung.md", files_for("§ 37a BDSG"))
        self.assertNotIn("themen/automatisierte-entscheidung.md", files_for("§ 356a BGB"))

    def test_everyday_prompts_load_nothing(self):
        for prompt in NEGATIVE:
            with self.subTest(prompt):
                self.assertEqual(set(), files_for(prompt))

    def test_no_pattern_backtracks_on_huge_prompts(self):
        for part in ADVERSARIAL:
            text = part * (120_000 // len(part))
            for trigger in TRIGGERS:
                start = time.perf_counter()
                re.search(trigger["pattern"], text)
                self.assertLess(time.perf_counter() - start, MAX_SECONDS, (part, trigger["pattern"]))


if __name__ == "__main__":
    unittest.main()
