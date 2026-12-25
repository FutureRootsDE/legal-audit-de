"""Tests for scripts/audit-compare.py: archive lookup and finding parser."""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import support

SCRIPT = support.SCRIPTS / "audit-compare.py"


def load_module():
    spec = importlib.util.spec_from_file_location("audit_compare_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COMPARE = load_module()
WRITTEN = datetime(2026, 11, 10, 12, 0, 0)  # last write of the current audit, local time


def audit(*findings: str, heading: str = "##") -> str:
    return "# Audit\n" + "".join(f"\n{heading} Finding {f}: Titel {f}\n\n**Severity:** HIGH\n" for f in findings)


class ArchiveCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.archive = self.base / "home" / "audits"
        self.archive.mkdir(parents=True)
        self.project = self.base / "app"
        self.current = self.project / "docs" / "legal-audit" / "LegalAudit.md"
        self.current.parent.mkdir(parents=True)
        self.write_current(audit("F-001", "F-002"))
        patcher = mock.patch.object(COMPARE, "audits_dir", lambda: self.archive)
        patcher.start()
        self.addCleanup(patcher.stop)

    def write_current(self, text: str) -> None:
        self.current.write_text(text, encoding="utf-8")
        os.utime(self.current, (WRITTEN.timestamp(), WRITTEN.timestamp()))

    def store(self, name: str, text: str) -> None:
        (self.archive / name).mkdir()
        (self.archive / name / "LegalAudit.md").write_text(text, encoding="utf-8")

    def previous(self) -> str | None:
        found = COMPARE.find_previous_audit("app", self.current)
        return found.parent.name if found else None


class PreviousAudit(ArchiveCase):
    def test_other_projects_with_the_same_prefix_are_ignored(self):
        self.store("app-shop-20261105-100000", audit("F-009"))
        self.store("app-2025-20261105", audit("F-009"))
        self.store("application-20261105", audit("F-009"))
        self.assertIsNone(self.previous())
        self.store("app-20261001-100000", audit("F-001"))
        self.assertEqual(self.previous(), "app-20261001-100000")

    def test_copy_of_the_running_audit_is_skipped_by_time(self):
        self.store("app-20261001-100000", audit("F-001"))
        self.store("app-20261110-120005", audit("F-001", "F-002") + "\nNachtrag\n")
        self.assertEqual(self.previous(), "app-20261001-100000")

    def test_copy_of_the_running_audit_is_skipped_by_content(self):
        self.store("app-20261001-100000", audit("F-001"))
        self.store("app-20261110", audit("F-001", "F-002"))  # date only: earlier than the file time
        self.assertEqual(self.previous(), "app-20261001-100000")

    def test_unchanged_previous_audit_is_still_found(self):
        self.store("app-20261001-100000", audit("F-001", "F-002"))
        self.store("app-20261110-120005", audit("F-001", "F-002"))
        self.assertEqual(self.previous(), "app-20261001-100000")

    def test_only_the_own_copy_means_no_previous_audit(self):
        self.store("app-20261110-120005", audit("F-001", "F-002"))
        self.assertIsNone(self.previous())

    def test_mixed_timestamp_formats_are_sorted_by_time(self):
        self.store("app-20261001", audit("F-001"))
        self.store("app-2026-10-20T08-00-00Z", audit("F-003"))
        self.store("app-20261015-235959", audit("F-004"))
        self.assertEqual(self.previous(), "app-2026-10-20T08-00-00Z")

    def test_folders_without_report_or_valid_time_are_ignored(self):
        (self.archive / "app-20261105").mkdir()
        self.store("app-20261399", audit("F-001"))
        self.store("app-latest", audit("F-001"))
        self.assertIsNone(self.previous())

    def test_missing_archive(self):
        with mock.patch.object(COMPARE, "audits_dir", lambda: self.base / "missing"):
            self.assertIsNone(self.previous())

    def test_utc_marker_is_converted_to_local_time(self):
        local = datetime(2026, 11, 1, 8, 0, tzinfo=timezone.utc).astimezone().replace(tzinfo=None)
        self.assertEqual(COMPARE.archive_time("app-20261101T080000Z", "app"), local)


class Findings(ArchiveCase):
    def test_old_audits_with_deeper_headings_are_read(self):
        self.write_current(audit("F-001", heading="###"))
        self.assertEqual(COMPARE.parse_findings(self.current),
                         {"F-001": {"titel": "Titel F-001", "severity": "HIGH"}})


    def test_ids_are_whole_tokens_with_three_or_more_digits(self):
        self.write_current(audit("F-100", "F-1000", "F-100a", "F-12"))
        self.assertEqual(list(COMPARE.parse_findings(self.current)), ["F-100", "F-1000", "F-100a"])

    def test_ids_are_listed_in_numeric_order(self):
        finding = {"titel": "T", "severity": "LOW"}
        result = COMPARE.diff({"F-1000": finding, "F-999": finding}, {})
        self.assertEqual([f["id"] for f in result["neu"]], ["F-999", "F-1000"])


class Cli(ArchiveCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess:
        env = {**os.environ, "LEGAL_AUDIT_HOME": str(self.archive.parent), "CLAUDE_PROJECT_DIR": str(self.project)}
        return subprocess.run([sys.executable, str(SCRIPT), *args], env=env, capture_output=True, text=True,
                              encoding="utf-8")

    def test_print_archive_dir(self):
        done = self.run_cli("--print-archive-dir")
        self.assertEqual((done.returncode, done.stdout.strip()), (0, str(self.archive)))

    def test_auto_compares_with_the_previous_audit(self):
        self.store("app-20261001-100000", audit("F-001", "F-003"))
        self.store("app-20261110-120005", audit("F-001", "F-002"))
        done = self.run_cli("--auto", str(self.project), "--json")
        summary = json.loads(done.stdout)["diff"]["summary"]
        self.assertEqual((summary["neu"], summary["behoben"], summary["identisch"]), (1, 1, 1))

    def test_exclude_skips_the_edited_copy_of_the_running_audit(self):
        self.store("app-20261001-100000", audit("F-001", "F-003"))
        self.store("app-20261110-115500", audit("F-001"))  # copied first, LegalAudit.md edited afterwards
        for value in ("app-20261110-115500", str(self.archive / "app-20261110-115500")):
            done = self.run_cli("--auto", str(self.project), "--json", "--exclude", value)
            self.assertEqual(Path(json.loads(done.stdout)["previous"]).parent.name, "app-20261001-100000")

    def test_exclude_keeps_an_unchanged_previous_audit(self):
        self.store("app-20261001-100000", audit("F-001", "F-002"))
        self.store("app-20261110-115500", audit("F-001"))
        done = self.run_cli("--auto", str(self.project), "--json", "--exclude", "app-20261110-115500")
        self.assertEqual(json.loads(done.stdout)["diff"]["summary"]["identisch"], 2)

    def test_unknown_exclude_warns_and_falls_back_to_the_heuristic(self):
        self.store("app-20261001-100000", audit("F-001"))
        self.store("app-20261110-120005", audit("F-001", "F-002"))
        done = self.run_cli("--auto", str(self.project), "--json", "--exclude", "app-20250101")
        self.assertEqual(Path(json.loads(done.stdout)["previous"]).parent.name, "app-20261001-100000")
        self.assertIn("app-20250101", done.stderr)

    def test_exclude_needs_auto(self):
        self.assertEqual(self.run_cli(str(self.current), str(self.current), "--exclude", "x").returncode, 2)

    def test_auto_without_previous_audit(self):
        done = self.run_cli("--auto", str(self.project))
        self.assertEqual(done.returncode, 0)
        self.assertIn("Kein vorheriges Audit", done.stdout)

    def test_two_explicit_paths_still_work(self):
        done = self.run_cli(str(self.current), str(self.current))
        self.assertIn("Identisch:  2", done.stdout)
        self.assertNotEqual(self.run_cli().returncode, 0)


if __name__ == "__main__":
    unittest.main()
