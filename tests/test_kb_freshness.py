"""scripts/kb-freshness.py: staleness rule, marker counts, output formats and exit codes."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

import support

_spec = importlib.util.spec_from_file_location("kb_freshness", support.SCRIPTS / "kb-freshness.py")
kbf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kbf)

TODAY = date(2026, 6, 30)


class KbFreshnessTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kb = Path(tmp.name) / "knowledge"
        self.kb.mkdir()

    def add(self, name: str, *fields: str, body: str = "Text\n", newline: str = "\n") -> None:
        text = "\n".join(["---", "geltungsbereich: [DE]", *fields, "---", "", body])
        (self.kb / name).write_text(text, encoding="utf-8", newline=newline)

    def entry(self, max_age_days: int = 90) -> dict:
        entries = kbf.scan(self.kb, TODAY, max_age_days)
        self.assertEqual(len(entries), 1)
        return entries[0]

    def run_main(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with mock.patch.object(kbf, "KB", self.kb), contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(io.StringIO()):
            code = kbf.main(list(args))
        return code, out.getvalue()

    def test_exactly_90_days_is_fresh_and_91_is_stale(self):
        self.add("a.md", "verifiziert-am: 2026-04-01")
        self.assertEqual((self.entry()["age_days"], self.entry()["stale"]), (90, False))
        self.add("a.md", "verifiziert-am: 2026-03-31")
        self.assertEqual((self.entry()["age_days"], self.entry()["stale"]), (91, True))

    def test_partial_verification_never_makes_a_file_fresh(self):
        self.add("a.md", "teilverifiziert-am: 2026-06-29", "aktualisiert: 2026-06-29")
        entry = self.entry()
        self.assertTrue(entry["stale"])
        self.assertEqual(entry["reason"], "verifiziert-am fehlt")
        self.assertEqual(entry["teilverifiziert_am"], "2026-06-29")

    def test_partial_verification_does_not_make_a_fresh_file_stale(self):
        self.add("a.md", "verifiziert-am: 2026-06-01", "teilverifiziert-am: 2026-06-29")
        self.assertFalse(self.entry()["stale"])

    def test_missing_frontmatter_invalid_and_future_dates_are_stale(self):
        (self.kb / "a.md").write_text("verifiziert-am: 2026-06-29\n", encoding="utf-8")
        self.assertTrue(self.entry()["stale"])
        for value in ("", "2026-13-01", "gestern", "2026-07-01"):
            self.add("a.md", f"verifiziert-am: {value}")
            self.assertTrue(self.entry()["stale"], value)

    def test_quoted_date_and_crlf_are_read(self):
        self.add("a.md", 'verifiziert-am: "2026-06-29"', newline="\r\n")
        self.assertEqual(self.entry()["age_days"], 1)

    def test_index_is_skipped(self):
        (self.kb / "INDEX.md").write_text("# Index\n", encoding="utf-8")
        self.assertEqual(kbf.scan(self.kb, TODAY, 90), [])

    def test_english_summary_is_counted_but_never_stale(self):
        (self.kb / "en").mkdir()
        (self.kb / "en" / "SUMMARY.md").write_text("---\naktualisiert: 2020-01-01\n---\n", encoding="utf-8")
        self.assertEqual([(e["file"], e["stale"], e["reason"]) for e in kbf.scan(self.kb, TODAY, 90)],
                         [("knowledge/en/SUMMARY.md", False, None)])

    def test_markers_are_counted(self):
        self.add("a.md", "verifiziert-am: 2026-06-29",
                 body="<<VERIFIKATION AUSSTEHEND>> x <<UNVERIFIZIERT>>\n<<VERIFIKATION AUSSTEHEND: Az.>>\n")
        self.assertEqual((self.entry()["open_markers"], self.entry()["deviant_markers"]), (2, 1))

    def test_json_output_and_exit_codes(self):
        self.add("a.md")
        code, out = self.run_main("--format", "json")
        self.assertEqual((code, json.loads(out)["summary"]["stale"]), (0, 1))
        self.assertEqual(self.run_main("--fail-on-stale")[0], 1)

    def test_empty_kb_is_an_error(self):
        self.assertEqual(self.run_main()[0], 2)

    def test_markdown_lists_only_stale_files_and_has_no_dashes(self):
        self.add("alt.md", "verifiziert-am: 2020-01-01", body="<<UNVERIFIZIERT>>\n")
        self.add("neu.md", f"verifiziert-am: {TODAY.isoformat()}")
        text = kbf.to_markdown(kbf.build_report(kbf.scan(self.kb, TODAY, 90), TODAY, 90))
        self.assertIn("| knowledge/alt.md | 2020-01-01 |", text)
        self.assertIn("| knowledge/alt.md | 1 |", text)
        self.assertNotIn("neu.md", text)
        self.assertNotRegex(text, "[\u2013\u2014]| - ")

    def test_kb_root_ignores_claude_project_dir(self):
        with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(self.kb.parent)}):
            spec = importlib.util.spec_from_file_location("kb_freshness_env", support.SCRIPTS / "kb-freshness.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        self.assertEqual(module.KB, support.SCRIPTS.parent / "knowledge")


if __name__ == "__main__":
    unittest.main()
