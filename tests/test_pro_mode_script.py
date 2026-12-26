"""scripts/legal-audit-pro-mode.py without a home directory."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "legal-audit-pro-mode.py"
LOCATIONS = ("CLAUDE_PLUGIN_DATA", "CODEX_HOME", "COPILOT_HOME")

spec = importlib.util.spec_from_file_location("legal_audit_pro_mode", SCRIPT)
pro_mode = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pro_mode)


class WithoutHome(unittest.TestCase):
    def run_main(self, *args: str, **env: str) -> tuple[int, str, str]:
        clean = {k: v for k, v in os.environ.items() if k not in LOCATIONS}
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(pro_mode.Path, "home", side_effect=RuntimeError("no home")), \
                mock.patch.dict(os.environ, {**clean, **env}, clear=True), \
                mock.patch.object(pro_mode.sys, "argv", ["legal-audit-pro-mode", *args]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = pro_mode.main()
        return code, out.getvalue(), err.getvalue()

    def test_every_command_reports_a_clear_error(self):
        for args in (("enable",), ("disable",), ("status",), ("status", "--json")):
            with self.subTest(args):
                code, out, err = self.run_main(*args)
                self.assertEqual((1, ""), (code, out))
                self.assertIn("FEHLER: Kein Home-Verzeichnis", err)
                self.assertIn("USERPROFILE", err)

    def test_explicit_locations_need_no_home(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, out, err = self.run_main("enable", **{name: tmp for name in LOCATIONS})
        self.assertEqual((0, ""), (code, err))
        self.assertIn("AKTIVIERT", out)


if __name__ == "__main__":
    unittest.main()
