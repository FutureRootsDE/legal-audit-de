"""Tests for scripts/legal_paths.py: plugin files versus user data."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support

import legal_paths

REPO = support.HERE.parent


class PluginRoot(unittest.TestCase):
    def test_project_dir_is_ignored(self):
        self.assertEqual(legal_paths.plugin_root({"CLAUDE_PROJECT_DIR": "/some/project"}), REPO)

    def test_override(self):
        self.assertEqual(legal_paths.plugin_root({"LEGAL_AUDIT_PLUGIN_ROOT": "/x"}), Path("/x"))


class AuditsDir(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = {"LEGAL_AUDIT_PLUGIN_ROOT": str(self.root), "CLAUDE_PLUGIN_DATA": str(self.root / "data")}

    def test_order(self):
        home = {"LEGAL_AUDIT_PLUGIN_ROOT": str(self.root)}
        self.assertEqual(legal_paths.audits_dir(home), Path.home() / ".legal-audit-de" / "audits")
        self.assertEqual(legal_paths.audits_dir(self.env), self.root / "data" / "audits")
        (self.root / "audits").mkdir()
        self.assertEqual(legal_paths.audits_dir(self.env), self.root / "audits")
        override = {**self.env, "LEGAL_AUDIT_HOME": str(self.root / "own")}
        self.assertEqual(legal_paths.audits_dir(override), self.root / "own" / "audits")

    def test_a_file_named_audits_is_no_archive(self):
        (self.root / "audits").write_text("x", encoding="utf-8")
        self.assertEqual(legal_paths.audits_dir(self.env), self.root / "data" / "audits")

    def test_nothing_is_created(self):
        legal_paths.audits_dir(self.env)
        self.assertEqual(list(self.root.iterdir()), [])


class ScriptsIgnoreTheProjectDir(unittest.TestCase):
    """Simulates an installed plugin: the scripts run with the project of the user as CLAUDE_PROJECT_DIR."""

    def test_scripts_find_the_plugin_files(self):
        with tempfile.TemporaryDirectory() as project:
            env = {**os.environ, "CLAUDE_PROJECT_DIR": project, "LEGAL_AUDIT_HOME": project}
            for args in (["sync-pro-variants.py", "--check"], ["legal-status.py"]):
                done = subprocess.run([sys.executable, str(support.SCRIPTS / args[0]), *args[1:]], env=env,
                                      cwd=project, capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn("SessionStart: OK", done.stdout)
            self.assertNotIn("Gesamt: 0 Dateien", done.stdout)
            self.assertEqual(os.listdir(project), [])


if __name__ == "__main__":
    unittest.main()
