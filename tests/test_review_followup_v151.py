"""Offline tests for the code review findings after v1.5.1 (extraction, API answers, strict mode, placeholders)."""
from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

import support
from citation_check import api, cache, cli, ecli_writer, eu_sparql, extract, http_core
from citation_check import norm_extract as ne
from placeholder_check import find_deviant
from support import FakeFetch, OK_EMPTY, OK_I_ZR_159
from test_norms import UrlFake

PLACEHOLDER_SCRIPT = support.SCRIPTS / "find-placeholders.py"
VERIFY_SCRIPT = support.SCRIPTS / "verify-citations.py"


def refs(text: str) -> list[tuple]:
    return [(r.number, r.absaetze, r.saetze) for r in ne.extract_text(text, "f.md").norms]


def found(text: str) -> list[tuple]:
    return [(c.az, c.court, c.covered) for c in extract.extract_citations(text, "knowledge/themen/x.md")]


class TempDirCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)


class PluralParagraphLists(unittest.TestCase):
    def test_paragraph_after_a_qualifier_is_its_own_norm(self):
        self.assertEqual(refs("§§ 305 Abs. 2, 307 BGB"), [("305", ("2",), ()), ("307", (), ())])
        self.assertEqual(refs("§§ 312j Abs. 3, 312k BGB"), [("312j", ("3",), ()), ("312k", (), ())])
        self.assertEqual(refs("§§ 14 Abs. 2, 15 Abs. 2 MarkenG"), [("14", ("2",), ()), ("15", ("2",), ())])

    def test_satz_nummer_and_literal_before_the_next_paragraph(self):
        self.assertEqual(refs("§§ 3 Abs. 1 Satz 1 Nr. 2, 5 Abs. 1 UWG"), [("3", ("1",), (1,)), ("5", ("1",), ())])
        self.assertEqual(refs("§§ 3 Abs. 1 lit. a, 5 UWG"), [("3", ("1",), ()), ("5", (), ())])
        self.assertEqual(refs("§§ 307 Abs. 1 Satz 2, 309 Nr. 7 und 310 BGB"),
                         [("307", ("1",), (2,)), ("309", (), ()), ("310", (), ())])

    def test_descending_lists(self):
        self.assertEqual(refs("§§ 823 Abs. 1, 249 BGB"), [("823", ("1",), ()), ("249", (), ())])
        self.assertEqual(refs("§§ 8 Abs. 3, 3 UWG"), [("8", ("3",), ()), ("3", (), ())])
        self.assertEqual(refs("§§ 8 Abs. 1, 3 Abs. 1 UWG"), [("8", ("1",), ()), ("3", ("1",), ())])

    def test_bare_number_after_a_comma_is_not_guessed(self):
        self.assertEqual(refs("§§ 8 Abs. 1, 3 UWG"), [("8", ("1",), ())])  # reported as ambiguous since v1.6.0

    def test_several_absaetze_inside_a_plural_list_stay_absaetze(self):
        self.assertEqual(refs("§§ 305 Abs. 2 und 3, 307 BGB"), [("305", ("2", "3"), ()), ("307", (), ())])
        self.assertEqual(refs("§§ 3, 5 Abs. 1 und 2 UWG"), [("3", (), ()), ("5", ("1", "2"), ())])

    def test_ranges_name_both_ends(self):
        self.assertEqual([r[0] for r in refs("§§ 305 bis 310 BGB")], ["305", "310"])
        self.assertEqual(refs("§§ 305 Abs. 2 bis 310 BGB"), [("305", ("2",), ()), ("310", (), ())])

    def test_singular_sign_keeps_the_absatz_reading(self):
        self.assertEqual(refs("§ 1 Abs. 1 und 3 UWG"), [("1", ("1", "3"), ())])
        self.assertEqual(refs("§§ 3, 5 UWG, § 7 Abs. 1, 8 UWG")[-1], ("7", ("1", "8"), ()))

    def test_plural_below_an_article_keeps_the_article(self):
        out = ne.extract_text("Art. 246a §§ 1, 2 EGBGB", "f.md")
        self.assertEqual([(r.art, r.number) for r in out.norms], [("246a", "1"), ("246a", "2")])


class SenateLessBghNumbers(unittest.TestCase):
    def test_registers_without_a_senate_number(self):
        for az in ("KVR 69/19", "KZR 6/15", "EnVR 12/20", "EnZR 1/19", "AnwZ (Brfg) 2/20", "NotZ (Brfg) 3/21",
                   "RiZ (R) 5/20", "KRB 11/19", "KVZ 90/20"):
            self.assertEqual(found(f"BGH, Beschluss vom 23.06.2020, {az}"), [(az, "BGH", True)], az)

    def test_spelling_without_a_space_before_the_bracket(self):
        self.assertEqual(found("BGH AnwZ(Brfg) 2/20"), [("AnwZ (Brfg) 2/20", "BGH", True)])

    def test_short_form_list_and_date(self):
        citations = extract.extract_citations("BGH, Beschl. v. 23.06.2020 - KVR 69/19 und 70/19", "f.md")
        self.assertEqual([(c.az, c.date) for c in citations], [("KVR 69/19", "2020-06-23"), ("KVR 70/19", "2020-06-23")])

    def test_numbers_with_a_senate_are_found_once(self):
        self.assertEqual(found("BGH II KZR 6/15"), [("II KZR 6/15", "BGH", True)])

    def test_plain_text_gives_no_false_alarm(self):
        for text in ("Tel. 030 12/34", "KVR-Schulung 12/20", "Modell XKZR 12/20", "RiZ 3/20", "kvr 12/20",
                     "Die KVR 2020/21", "AnwZ im Jahr 12/20", "https://x.de/?az=KVR+69/19"):
            self.assertEqual(found(text), [], text)

    def test_bracket_spelling_of_the_api_matches(self):
        body = {"member": [{"item": {"fileNumbers": ["RiZ(R) 5/20"], "courtName": "BGH"}}], "totalItems": 1}
        client = api.ApiClient(fetch=FakeFetch({"RiZ (R) 5/20": (200, json.dumps(body).encode())}), sleep=lambda s: None)
        self.assertEqual(len(client.lookup("BGH", "RiZ (R) 5/20").hits), 1)


class ApiAnswers(TempDirCase):
    def lookup_twice(self, entry):
        fetch = FakeFetch({"I ZR 1/24": entry})
        client = api.ApiClient(fetch=fetch, cache_dir=self.tmp / "c", max_retries=0, sleep=lambda s: None)
        first = client.lookup("BGH", "I ZR 1/24")
        client.lookup("BGH", "I ZR 1/24")
        return first, len(fetch.calls)

    def test_unexpected_shapes_are_errors_and_never_cached(self):
        for payload in ("{}", '{"member": []}', '{"member": null}', '{"member": [], "totalItems": 3}',
                        '{"member": [{}], "totalItems": 1}', '{"member": [], "totalItems": true}',
                        '{"member": [], "totalItems": -1}', '{"member": [], "totalItems": 1e999}'):
            with self.subTest(payload=payload):
                result, calls = self.lookup_twice((200, payload.encode()))
                self.assertEqual((result.state, calls), ("error", 2))

    def test_real_empty_list_is_no_hit_and_cached(self):
        result, calls = self.lookup_twice(OK_EMPTY)
        self.assertEqual((result.state, result.hits, calls), ("ok", [], 1))

    def test_404_is_an_error_and_never_cached(self):
        result, calls = self.lookup_twice((404, b""))
        self.assertEqual((result.state, result.detail, calls), ("error", "HTTP 404", 2))

    def test_breaker_counts_http_errors_but_not_rejected_parameters(self):
        for status, expected in ((403, 3), (404, 3), (422, 6)):
            fetch = FakeFetch(default=(status, b""))
            client = api.ApiClient(fetch=fetch, breaker_threshold=3, sleep=lambda s: None)
            for number in range(6):
                client.lookup("BGH", f"I ZR {number}/24")
            self.assertEqual(len(fetch.calls), expected, status)


class CacheAndHeaderNumbers(TempDirCase):
    def test_unusable_timestamps_make_the_entry_stale(self):
        store = cache.HitCache(self.tmp, 60)
        docs = cache.DocCache(self.tmp, 60)
        for raw in ("NaN", "Infinity", "-Infinity", "1" + "0" * 400):
            store.path("BGH", "A").write_text('{"court": "BGH", "az": "A", "hits": [], "fetched_at": %s}' % raw)
            docs._path("d").write_text('{"name": "d", "payload": [1], "fetched_at": %s}' % raw)
            self.assertIsNone(store.read("BGH", "A"), raw[:9])
            self.assertIsNone(docs.read("d"), raw[:9])

    def test_retry_after_with_unicode_digits_is_ignored(self):
        self.assertIsNone(http_core.parse_retry_after("²", now=0))


class StrictExitCode(TempDirCase):
    def setUp(self):
        super().setUp()
        self.kb = self.tmp / "knowledge"
        self.kb.mkdir()

    def run_cli(self, text, *args, fetch=None):
        (self.kb / "t.md").write_text(text, encoding="utf-8")
        return cli.main(["--path", str(self.kb), "--no-cache", *args], fetch=fetch, sleep=lambda s: None,
                        stdout=io.StringIO(), stderr=io.StringIO())

    def test_unreachable_source_fails_only_in_strict_mode(self):
        down = FakeFetch(default=urllib.error.URLError("x"))
        self.assertEqual(self.run_cli("BGH I ZR 1/24\n", "--no-eu", fetch=down), 0)
        self.assertEqual(self.run_cli("BGH I ZR 1/24\n", "--no-eu", "--strict", fetch=down), cli.EXIT_UNCHECKED)

    def test_offline_without_cache_fails_in_strict_mode(self):
        self.assertEqual(self.run_cli("BGH I ZR 1/24\n", "--offline", "--strict"), cli.EXIT_UNCHECKED)

    def test_a_found_problem_wins_over_unchecked_citations(self):
        fetch = FakeFetch({"I ZR 159/24": OK_I_ZR_159}, default=(404, b""))
        text = "BGH I ZR 159/24 v. 10.10.2025\n\nBGH I ZR 1/24\n"
        self.assertEqual(self.run_cli(text, "--no-eu", "--strict", fetch=fetch), 1)

    def test_uncovered_courts_and_missing_hits_do_not_fail(self):
        text = "OLG Hamburg 5 U 104/24\n\nBGH I ZR 1/24\n"
        self.assertEqual(self.run_cli(text, "--no-eu", "--strict", fetch=FakeFetch()), 0)

    def test_norm_mode(self):
        self.assertEqual(self.run_cli("§ 356a BGB\n", "--check-norms", "--strict", fetch=UrlFake()), 0)
        self.assertEqual(self.run_cli("§ 356a BGB\n", "--check-norms", "--offline"), 0)
        self.assertEqual(self.run_cli("§ 356a BGB\n", "--check-norms", "--offline", "--strict"), cli.EXIT_UNCHECKED)

    def test_bgbl_counts_only_when_the_check_was_requested(self):
        args = ("--check-norms", "--strict", "--offline")
        text = "BGBl. 2026 I Nr. 28\n"
        self.assertEqual(self.run_cli(text, *args), 0)
        self.assertEqual(self.run_cli(text, *args, "--max-bgbl", "1"), cli.EXIT_UNCHECKED)
        down = FakeFetch(default=urllib.error.URLError("x"))
        self.assertEqual(self.run_cli(text, "--check-norms", "--strict", "--max-bgbl", "1", fetch=down),
                         cli.EXIT_UNCHECKED)


class CorrectionNotes(unittest.TestCase):
    def one(self, text):
        return extract.extract_citations(text, "f.md")[0]

    def test_ordinary_statt_keeps_the_date(self):
        for tail in ("(Leistung an Erfüllungs statt)", ": eine Abwägung findet statt", ", Widerruf statt Kündigung",
                     ": die Verhandlung fand statt am 01.02.2020", "zu § 5b Satz 3 statt Satz 2"):
            citation = self.one(f"BGH, Urt. v. 09.10.2025 - I ZR 159/24 {tail}")
            self.assertEqual((citation.correction, citation.date), (False, "2025-10-09"), tail)

    def test_statt_before_a_date_or_file_number_is_a_correction(self):
        for tail in ("statt 09.10.2025", "statt vom 09.10.2025", "statt 9. Oktober 2025", "statt I ZR 218/07",
                     "statt BGH I ZR 218/07", "statt C-330/23", "statt 2024", "(statt `I ZR 151/02`)",
                     "statt AnwZ (Brfg) 2/20", "statt 6 C 12.20"):
            self.assertTrue(self.one(f"BGH I ZR 159/24 vom 10.10.2025 {tail}").correction, tail)


class ByteOrderMark(TempDirCase):
    def test_bom_does_not_hide_frontmatter(self):
        kb = self.tmp / "knowledge"
        kb.mkdir()
        (kb / "a.md").write_bytes("\ufeff---\nverifiziert-am: 2026-05-08\n---\n§ 5 UWG\n".encode("utf-8"))
        self.assertEqual(ne.scan_kb_norms(kb).norms[0].verified_on, "2026-05-08")


class EcliWriterDetails(TempDirCase):
    def test_first_date_of_the_row_wins_over_the_format_order(self):
        lines = ["**Aktenzeichen:** BGH I ZR 159/24\n", "**Datum:** 9. Oktober 2025 (abgerufen 01.01.2026)\n"]
        self.assertEqual(ecli_writer._main_reference(lines, 0)[1], "2025-10-09")

    def test_read_errors_carry_no_local_path(self):
        folder = self.tmp / "urteile"
        folder.mkdir()
        target = folder / "a.md"
        target.write_text("x", encoding="utf-8")
        with mock.patch.object(Path, "open", side_effect=PermissionError(13, "denied", str(target))):
            with self.assertRaises(ecli_writer._Skip) as caught:
                ecli_writer._read_for_plan(target, folder)
        self.assertEqual(caught.exception.reason, "nicht lesbar: denied")

    def test_write_errors_carry_no_local_path(self):
        update = ecli_writer.EcliUpdate("a.md", self.tmp / "a.md", "I ZR 1/24", "e", b"", "", False)
        with mock.patch.object(ecli_writer, "atomic_write", side_effect=PermissionError(13, "denied", str(self.tmp))):
            result = ecli_writer.apply_updates([update], self.tmp)
        self.assertEqual(result.failed, [{"file": "a.md", "error": "denied"}])


class InterimTitles(unittest.TestCase):
    def test_other_hyphens_and_case_endings(self):
        for title in ("Rechtssache C\u2011204/21 R", "T\u2013553/23 P R", "Antrag auf vorläufigem Rechtsschutz"):
            self.assertTrue(eu_sparql.is_interim_title(title), title)
        self.assertFalse(eu_sparql.is_interim_title("Rechtssache C\u2011204/21 RENV"))


class PlaceholderShapes(unittest.TestCase):
    def reasons(self, text):
        return [d.reason for d in find_deviant(text)]

    def test_long_extra_text_is_reported(self):
        self.assertEqual(self.reasons("<<VERIFIKATION AUSSTEHEND: " + "Quelle fehlt " * 12 + ">>"),
                         ["Zusatztext oder abweichende Schreibweise"])

    def test_unclosed_marker_is_reported_although_a_bracket_follows_far_below(self):
        text = "a <<VERIFIKATION AUSSTEHEND\n\n" + "Text\n" * 80 + "> Zitat\n"
        self.assertEqual(self.reasons(text), ["nicht geschlossen"])

    def test_links_and_tags_are_no_markers(self):
        for text in ("<https://example.org/verifikation>", '<a href="/unverifiziert">x</a>', "</verifikation>",
                     "<!-- Verifikation offen -->"):
            self.assertEqual(self.reasons(text), [], text)

    def test_double_backticks_and_fences_are_code(self):
        self.assertEqual(self.reasons("Form ``<<VERIFIKATION AUSSTEHEND>`` im Vermerk"), [])
        self.assertEqual(self.reasons("```\n<<VERIFIKATION AUSSTEHEND>\n```\n"), [])


class FindPlaceholdersErrors(TempDirCase):
    def run_script(self, *args, **extra):
        env = {**os.environ, "LEGAL_AUDIT_PLUGIN_ROOT": str(self.tmp), **extra}
        return subprocess.run([sys.executable, str(PLACEHOLDER_SCRIPT), *args], capture_output=True, text=True,
                              encoding="utf-8", env=env)

    def test_missing_or_empty_knowledge_folder_is_an_error(self):
        for prepare in (lambda: None, lambda: (self.tmp / "knowledge").mkdir()):
            prepare()
            done = self.run_script()
            self.assertEqual(done.returncode, 2)
            self.assertIn("Fehler", done.stderr)
            self.assertNotIn("0 Platzhalter", done.stdout)

    def test_unreadable_file_is_named_and_the_rest_is_listed(self):
        kb = self.tmp / "knowledge"
        kb.mkdir()
        (kb / "bad.md").write_bytes(b"\xff\xfe\x00 kaputt")
        (kb / "good.md").write_text("A <<UNVERIFIZIERT>>\n", encoding="utf-8")
        done = self.run_script("--json")
        self.assertEqual(done.returncode, 1)
        self.assertIn("knowledge/bad.md", done.stderr)
        self.assertEqual(len(json.loads(done.stdout)), 1)


class PluginRoot(TempDirCase):
    """The knowledge base belongs to the plugin; CLAUDE_PROJECT_DIR (the user's project) never decides."""

    def run_script(self, script, *args, **extra):
        env = {k: v for k, v in os.environ.items() if k != "LEGAL_AUDIT_PLUGIN_ROOT"}
        return subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True,
                              encoding="utf-8", env={**env, **extra})

    def test_claude_project_dir_is_ignored(self):
        project = {"CLAUDE_PROJECT_DIR": str(self.tmp)}
        done = self.run_script(PLACEHOLDER_SCRIPT, "--json", **project)
        self.assertEqual(done.returncode, 0, done.stderr[-300:])
        done = self.run_script(VERIFY_SCRIPT, "--offline", "--no-cache", "--json", **project)
        self.assertEqual(done.returncode, 0, done.stderr[-300:])
        self.assertGreater(json.loads(done.stdout)["summary"]["citations"], 0)

    def test_override_variable(self):
        done = self.run_script(VERIFY_SCRIPT, "--offline", "--no-cache", LEGAL_AUDIT_PLUGIN_ROOT=str(self.tmp))
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
