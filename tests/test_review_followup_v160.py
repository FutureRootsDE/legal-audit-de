"""Offline tests for the review findings before v1.6.0: ambiguous "§§" lists, correction notes, archive paths."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

import support
import legal_paths
from citation_check import cli, extract
from citation_check import norm_extract as ne
from citation_check.norm_check import check_norm
from test_norms import UrlFake


def refs(text: str) -> list[tuple]:
    return [(r.number, r.absaetze) for r in ne.extract_text(text, "f.md").norms]


def unclear(text: str) -> list[str]:
    return [r.number for r in ne.extract_text(text, "f.md").ambiguous]


def load(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_") + "_v160", support.SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class AmbiguousParagraphLists(unittest.TestCase):
    def check(self, text: str, norms: list[tuple], ambiguous: list[str]) -> None:
        with self.subTest(text=text):
            self.assertEqual((refs(text), unclear(text)), (norms, ambiguous))

    def test_word_connectors_continue_the_same_level(self):
        self.check("§§ 25 Abs. 1 und 2 TDDDG", [("25", ("1", "2"))], [])
        self.check("§§ 25 Abs. 1 oder 2 TDDDG", [("25", ("1", "2"))], [])
        self.check("§§ 5 Abs. 1 bis 3 UWG", [("5", ("1", "3"))], [])
        self.check("§§ 2 Nr. 5 und 40 BFSG", [("2", ())], [])

    def test_bare_number_after_a_comma_is_ambiguous(self):
        self.check("§§ 1 Abs. 3 Nr. 1, 4, 14 BFSG", [("1", ("3",))], ["4", "14"])
        self.check("§§ 2 Nr. 5, 40, 3 BFSG", [("2", ())], ["40", "3"])
        self.check("§§ 3, 5 Abs. 1 Nr. 2, 7 UWG", [("3", ()), ("5", ("1",))], ["7"])
        self.check("§§ 8 Abs. 1, 3 und 4 UWG", [("8", ("1",))], ["3", "4"])

    def test_clear_lists_are_still_split(self):
        self.check("§§ 305 Abs. 2, 307 BGB", [("305", ("2",)), ("307", ())], [])
        self.check("§§ 312j Abs. 3, 312k BGB", [("312j", ("3",)), ("312k", ())], [])
        self.check("§§ 305 Abs. 2 und 307 BGB", [("305", ("2",)), ("307", ())], [])
        self.check("Art. 246a §§ 1, 2 EGBGB", [("1", ()), ("2", ())], [])
        self.check("§§ 305 bis 310 BGB", [("305", ()), ("310", ())], [])
        self.check("§§ 312 ff. BGB", [("312", ())], [])

    def test_a_following_absatz_sign_resolves_the_number(self):
        self.check("§§ 8 Abs. 1, 3 Abs. 2 UWG", [("8", ("1",)), ("3", ("2",))], [])
        self.check("§§ 8 Abs. 1 und 3 Abs. 2 UWG", [("8", ("1",)), ("3", ("2",))], [])
        self.check("§§ 1 Abs. 3 Nr. 1, 4, 14 Abs. 2 BFSG", [("1", ("3",)), ("14", ("2",))], ["4"])

    def test_singular_sign_and_eu_law(self):
        self.check("§ 5 Abs. 2, 3 DDG", [("5", ("2", "3"))], [])
        out = ne.extract_text("Art. 6 Abs. 1 lit. a, f DSGVO", "f.md")
        self.assertEqual((out.norms, out.ambiguous, out.eu_counts), ([], [], {"DSGVO": 1}))

    def test_lists_without_a_law_are_dropped(self):
        for text in ("§§ 312 ff.", "§§ 305 bis 310", "§§ 8 Abs. 1, 3"):
            self.check(text, [], [])


class AmbiguousStatus(unittest.TestCase):
    INDEX = {"norms": {"§ 14": {"t": "", "a": 7, "m": [], "s": {}, "g": False}}, "arts": [], "ranges": []}

    def status(self, text: str) -> str:
        return check_norm(ne.extract_text(text, "f.md").norms[0], self.INDEX)[0]

    def test_continued_absatz_that_does_not_exist_may_be_a_paragraph(self):
        self.assertEqual(self.status("§§ 14 Abs. 2 und 15 MarkenG"), "NORM_AMBIGUOUS")
        self.assertEqual(self.status("§§ 14 Abs. 2 und 3 MarkenG"), "NORM_OK")
        self.assertEqual(self.status("§§ 14 Abs. 9 und 15 MarkenG"), "ABSATZ_MISSING")
        self.assertEqual(self.status("§ 14 Abs. 2 und 15 MarkenG"), "ABSATZ_MISSING")

    def run_cli(self, text: str, *args: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            kb = Path(tmp) / "knowledge"
            kb.mkdir()
            (kb / "a.md").write_text(text, encoding="utf-8")
            out = io.StringIO()
            code = cli.main(["--path", str(kb), "--cache-dir", str(Path(tmp) / "c"), "--check-norms", "--strict",
                             "--max-bgbl", "0", *args], fetch=UrlFake(), sleep=lambda s: None, stdout=out,
                            stderr=io.StringIO())
            return code, out.getvalue()

    def test_reported_but_never_an_error(self):
        code, text = self.run_cli("§§ 356a Abs. 1, 4 BGB\n", "--json")  # § 4 BGB is repealed in the fixture
        data = json.loads(text)
        self.assertEqual(code, 0, text)
        self.assertEqual((data["summary"]["counts"]["NORM_AMBIGUOUS"], data["summary"]["counts"]["NORM_MISSING"]),
                         (1, 0))
        self.assertEqual([n["status"] for n in data["norms"]], ["NORM_OK", "NORM_AMBIGUOUS"])
        code, text = self.run_cli("§§ 356a Abs. 1, 4 BGB\n")
        self.assertEqual(code, 0)
        self.assertIn("NORM_AMBIGUOUS", text)
        self.assertIn("knowledge/a.md:1", text)

    def test_first_norm_is_always_checked(self):
        self.assertEqual(self.run_cli("§§ 4 Abs. 1, 7 BGB\n")[0], 1)


class CorrectionNotes(unittest.TestCase):
    def test_corrected_dates(self):
        for tail in ("statt irrtümlich 03.03.2021", "statt _03.03.2021_", "statt **03.03.2021**",
                     "statt *irrtümlich* 03.03.2021", "statt irrtümlich _03.03.2021_", "statt fälschlich 03.03.2021",
                     "statt zuvor 03.03.2021", "statt bisher 03.03.2021", "statt bisher _vom 03.03.2021_",
                     "statt irrtümlicherweise vom 3. März 2021"):
            citation = extract.extract_citations(f"BGH I ZR 1/20 vom 02.03.2021 {tail}", "f.md")[0]
            self.assertTrue(citation.correction, tail)

    def test_ordinary_statt(self):
        for tail in ("(Leistung an Erfüllungs statt)", ": eine Abwägung findet statt", "statt irrtümlich Kündigung",
                     ": die Verhandlung fand statt am 01.02.2020", "statt _Widerruf_"):
            citation = extract.extract_citations(f"BGH I ZR 1/20 vom 02.03.2021 {tail}", "f.md")[0]
            self.assertEqual((citation.correction, citation.date), (False, "2021-03-02"), tail)


class ArchiveLocation(unittest.TestCase):
    def test_relative_override_is_ignored_with_a_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {"LEGAL_AUDIT_PLUGIN_ROOT": tmp, "CLAUDE_PLUGIN_DATA": str(Path(tmp) / "data")}
            for value in ("archiv", "./archiv", "../archiv"):
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    found = legal_paths.audits_dir({**env, "LEGAL_AUDIT_HOME": value})
                self.assertEqual(found, Path(tmp) / "data" / "audits")
                self.assertIn("LEGAL_AUDIT_HOME", err.getvalue())

    def test_scripts_work_without_a_home_directory(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict("os.environ", {"LEGAL_AUDIT_PLUGIN_ROOT": tmp}), \
                mock.patch.object(Path, "home", side_effect=RuntimeError("no home")):
            for name in ("LEGAL_AUDIT_HOME", "CLAUDE_PLUGIN_DATA"):
                legal_paths.os.environ.pop(name, None)
            compare, status = load("audit-compare"), load("legal-status")
            report = Path(tmp) / "a.md"
            report.write_text("## Finding F-001: T\n\n**Severity:** HIGH\n", encoding="utf-8")
            self.assertEqual(self.main(compare, str(report), str(report))[0], 0)
            for args in (["--print-archive-dir"], ["--auto", tmp]):
                code, err = self.main(compare, *args)
                self.assertEqual(code, 1)
                self.assertIn("LEGAL_AUDIT_HOME", err)
            data = status.build_report(verbose=False)
            self.assertEqual(data["audits"], [])
            self.assertIn("LEGAL_AUDIT_HOME", data["audits_dir"])

    def main(self, module, *args: str) -> tuple[int, str]:
        err = io.StringIO()
        with mock.patch("sys.argv", ["x", *args]), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(err):
            return module.main(), err.getvalue()


class SameStaleBoundary(unittest.TestCase):
    def test_day_90_is_fresh_and_day_91_is_stale_in_both_scripts(self):
        status, freshness = load("legal-status"), load("kb-freshness")
        today = date(2026, 11, 14)
        for age, stale in ((89, False), (90, False), (91, True)):
            day = (today - timedelta(days=age)).isoformat()
            with self.subTest(age=age):
                self.assertEqual(status.freshness_state({"verifiziert-am": day}, today)[0] != "fresh", stale)
                self.assertEqual(freshness.stale_reason(day, today, 90)[1] is not None, stale)


class LinkTargets(unittest.TestCase):
    def test_spaces_are_encoded_not_removed(self):
        pdf = load("legal-audit-pdf")
        self.assertEqual(pdf.sanitize_html('<a href="foo bar.md">l</a>'), '<a href="foo%20bar.md">l</a>')
        self.assertEqual(pdf.safe_href(" a b/c%20d.md#x y "), "a%20b/c%20d.md#x%20y")

    def test_the_filter_stays_strict(self):
        pdf = load("legal-audit-pdf")
        for target in ("java script:alert(1)", "java\nscript:alert(1)", " / /evil.example", "/ /evil.example",
                       "/\t/evil.example", "\\ \\evil\\share", "java\x00script:x"):
            self.assertIsNone(pdf.safe_href(target), repr(target))


if __name__ == "__main__":
    unittest.main()
