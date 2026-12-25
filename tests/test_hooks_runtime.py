"""Behaviour of the hook scripts, run as separate processes like Claude Code does."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HOOKS = REPO / ".claude" / "hooks"
CONTEXT_CAP = 10_000  # characters, documented by Claude Code
PREVIEW = 2_000  # characters Claude still sees above the cap
DISCLAIMER = "> **Haftungsausschluss: Keine Rechtsberatung**\n\n"


class HookCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.base = Path(self._tmp.name).resolve()
        self.project = self.base / "project"
        self.temp = self.base / "temp"
        home = self.base / "home"
        for directory in (self.project, self.temp, home):
            directory.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "LEGAL_AUDIT"))}
        self.env.update(
            CLAUDE_PROJECT_DIR=str(self.project), HOME=str(home), USERPROFILE=str(home),
            TMPDIR=str(self.temp), TEMP=str(self.temp), TMP=str(self.temp),
        )

    def run_hook(self, script: str, event, **env) -> subprocess.CompletedProcess:
        payload = event if isinstance(event, bytes) else json.dumps(event, ensure_ascii=False).encode("utf-8")
        return subprocess.run(
            [sys.executable, str(HOOKS / script)], input=payload, capture_output=True,
            cwd=self.project, env={**self.env, **env}, timeout=60,
        )

    def context(self, result: subprocess.CompletedProcess, event_name: str) -> str:
        self.assertEqual(0, result.returncode, result.stderr.decode("utf-8", "replace"))
        output = json.loads(result.stdout.decode("utf-8"))["hookSpecificOutput"]
        self.assertEqual(event_name, output["hookEventName"])
        return output["additionalContext"]

    def prompt_context(self, prompt: str, root: Path | None = None) -> str:
        env = {"LEGAL_AUDIT_PLUGIN_ROOT": str(root)} if root else {}
        return self.context(self.run_hook("prompt_submit.py", {"prompt": prompt}, **env), "UserPromptSubmit")

    def make_root(self, files: dict[str, str], listed: list[str], limits: dict | None = None) -> Path:
        root = self.base / "plugin"
        (root / ".claude" / "hooks").mkdir(parents=True)
        for rel, text in files.items():
            path = root / "knowledge" / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        config = {"triggers": [{"pattern": "(?i)trigger", "files": listed}]}
        if limits is not None:
            config["limits"] = limits
        (root / ".claude" / "hooks" / "triggers.json").write_text(json.dumps(config), encoding="utf-8")
        return root


class ForeignProject(HookCase):
    def test_session_start_delivers_the_index_below_the_context_cap(self):
        context = self.context(self.run_hook("session_start.py", {"source": "startup"}), "SessionStart")
        self.assertIn((REPO / "knowledge" / "INDEX.md").read_text(encoding="utf-8")[:500], context)
        self.assertLess(len(context), CONTEXT_CAP)

    def test_pro_mode_reminder_comes_first_and_fits(self):
        data = self.base / "data"
        data.mkdir()
        (data / "pro-mode.json").write_text('{"enabled": true, "set_at": "x"}', encoding="utf-8")
        result = self.run_hook("session_start.py", {}, CLAUDE_PLUGIN_DATA=str(data))
        context = self.context(result, "SessionStart")
        self.assertIn("PRO-MODE AKTIV", context[:PREVIEW])
        self.assertLess(len(context), CONTEXT_CAP)

    def test_prompt_loads_kb_content(self):
        context = self.prompt_context("Prüfe bitte das Impressum")
        self.assertIn((REPO / "knowledge" / "themen" / "impressum.md").read_text(encoding="utf-8"), context)

    def test_project_files_are_ignored(self):
        (self.project / ".claude" / "hooks").mkdir(parents=True)
        (self.project / "knowledge").mkdir()
        (self.project / "secret.md").write_text("GEHEIM", encoding="utf-8")
        (self.project / "knowledge" / "INDEX.md").write_text("GEHEIM", encoding="utf-8")
        evil = {"triggers": [{"pattern": ".", "files": ["../secret.md", "INDEX.md"]}]}
        (self.project / ".claude" / "hooks" / "triggers.json").write_text(json.dumps(evil), encoding="utf-8")
        self.assertEqual(b"", self.run_hook("prompt_submit.py", {"prompt": "hallo"}).stdout)
        self.assertNotIn("GEHEIM", self.context(self.run_hook("session_start.py", {}), "SessionStart"))

    def test_invalid_input_is_harmless(self):
        for payload in (b"", b"kein json", b"[]", b"\xff\xfe", b'{"prompt": 5}'):
            result = self.run_hook("prompt_submit.py", payload)
            self.assertEqual((0, b""), (result.returncode, result.stdout), payload)


class Containment(HookCase):
    def test_traversal_entries_are_rejected_and_the_rest_loads(self):
        outside = self.base / "outside.md"
        outside.write_text("GEHEIM", encoding="utf-8")
        listed = ["../../outside.md", "..\\..\\outside.md", str(outside), outside.as_posix(),
                  "sub/../ok.md", "notes.txt", "C:evil.md", "ok.md"]
        root = self.make_root({"ok.md": "INHALT", "notes.txt": "TEXT"}, listed)
        result = self.run_hook("prompt_submit.py", {"prompt": "trigger"}, LEGAL_AUDIT_PLUGIN_ROOT=str(root))
        context = self.context(result, "UserPromptSubmit")
        self.assertIn("INHALT", context)
        self.assertNotIn("GEHEIM", context)
        self.assertNotIn("TEXT", context)
        self.assertEqual(7, result.stderr.decode("utf-8").count("abgewiesen"))

    def test_symlink_out_of_the_kb_is_rejected(self):
        outside = self.base / "outside.md"
        outside.write_text("GEHEIM", encoding="utf-8")
        root = self.make_root({"ok.md": "INHALT"}, ["link.md", "ok.md"])
        try:
            os.symlink(outside, root / "knowledge" / "link.md")
        except OSError:
            self.skipTest("Symlinks hier nicht erlaubt")
        self.assertNotIn("GEHEIM", self.prompt_context("trigger", root))


class Budget(HookCase):
    def test_file_count_and_remaining_list(self):
        names = [f"themen/f{i}.md" for i in range(6)]
        root = self.make_root({n: f"INHALT-{n}" for n in names}, names + names[:2])
        context = self.prompt_context("trigger", root)
        self.assertEqual(4, context.count("INHALT-"))
        for name, slug in (("themen/f4.md", "f4"), ("themen/f5.md", "f5")):
            self.assertIn(f"- {name}: `/legal-kb {slug}`", context[:PREVIEW])

    def test_byte_limit_loads_whole_files_only(self):
        root = self.make_root({"a.md": "a" * 60, "b.md": "ü" * 30, "c.md": "c" * 40},
                              ["a.md", "b.md", "c.md"], {"max_files": 4, "max_bytes": 100})
        context = self.prompt_context("trigger", root)
        self.assertIn("a" * 60, context)
        self.assertNotIn("üü", context)  # 30 characters, 60 bytes
        self.assertIn("/legal-kb b", context)
        self.assertIn("c" * 40, context)

    def test_first_file_always_loads(self):
        root = self.make_root({"a.md": "a" * 500}, ["a.md"], {"max_bytes": 10})
        self.assertIn("a" * 500, self.prompt_context("trigger", root))

    def test_invalid_limits_fall_back_to_defaults(self):
        names = [f"f{i}.md" for i in range(5)]
        root = self.make_root({n: "INHALT" for n in names}, names, {"max_files": "viele", "max_bytes": -1})
        self.assertEqual(4, self.prompt_context("trigger", root).count("INHALT"))

    def test_paths_of_loaded_files_survive_the_preview(self):
        context = self.prompt_context("AGB, Impressum, Widerruf, Newsletter und Cookies prüfen")
        self.assertIn((REPO / "knowledge" / "themen" / "cookie-consent.md").as_posix(), context[:PREVIEW])
        self.assertIn("/legal-kb", context[:PREVIEW])

    def test_only_the_start_of_the_prompt_is_matched(self):
        root = self.make_root({"a.md": "INHALT"}, ["a.md"])
        env = {"LEGAL_AUDIT_PLUGIN_ROOT": str(root)}
        late = self.run_hook("prompt_submit.py", {"prompt": "x" * 20_000 + "trigger"}, **env)
        self.assertEqual(b"", late.stdout)
        self.assertIn("INHALT", self.prompt_context("x" * 19_000 + "trigger", root))


class Dedup(HookCase):
    PROMPT = {"prompt": "Impressum prüfen", "session_id": "s1"}

    def test_second_run_is_silent(self):
        for script, event in (("prompt_submit.py", self.PROMPT),
                              ("session_start.py", {"session_id": "s1", "source": "startup"})):
            self.assertTrue(self.run_hook(script, event).stdout)
            second = self.run_hook(script, event)
            self.assertEqual((0, b""), (second.returncode, second.stdout), script)

    def test_other_events_are_not_suppressed(self):
        events = [("prompt_submit.py", self.PROMPT), ("prompt_submit.py", {**self.PROMPT, "session_id": "s2"}),
                  ("prompt_submit.py", {**self.PROMPT, "prompt": "Impressum"}),
                  ("session_start.py", {"session_id": "s1", "source": "startup"}),
                  ("session_start.py", {"session_id": "s1", "source": "compact"})]
        for script, event in events:
            self.assertTrue(self.run_hook(script, event).stdout, event)

    def test_without_session_id_every_run_loads(self):
        for _ in range(2):
            self.assertTrue(self.run_hook("prompt_submit.py", {"prompt": "Impressum"}).stdout)

    def _parallel_outputs(self) -> int:
        payload = json.dumps(self.PROMPT).encode("utf-8")
        command = [sys.executable, str(HOOKS / "prompt_submit.py")]
        processes = [subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                      cwd=self.project, env=self.env) for _ in range(6)]
        for process in processes:
            process.stdin.write(payload)
            process.stdin.close()
        outputs = []
        for process in processes:
            outputs.append(process.stdout.read())
            process.stdout.close()
            process.wait(60)
        return sum(1 for output in outputs if output)

    def test_parallel_runs_have_one_winner_also_after_the_window(self):
        self.assertEqual(1, self._parallel_outputs())
        marker, = (self.temp / "legal-audit-de").iterdir()
        past = time.time() - 600
        os.utime(marker, (past, past))
        self.assertEqual(1, self._parallel_outputs())

    def test_old_markers_are_removed_and_foreign_files_kept(self):
        directory = self.temp / "legal-audit-de"
        directory.mkdir()
        old, foreign = directory / ("a" * 64), directory / "notizen.txt"
        for path in (old, foreign):
            path.touch()
            os.utime(path, (1, 1))
        self.run_hook("prompt_submit.py", self.PROMPT)
        self.assertFalse(old.exists())
        self.assertTrue(foreign.exists())

    def test_fails_open_when_markers_cannot_be_written(self):
        (self.temp / "legal-audit-de").write_text("keine Ablage", encoding="utf-8")
        for _ in range(2):
            self.assertTrue(self.run_hook("prompt_submit.py", self.PROMPT).stdout)


class PostWrite(HookCase):
    def write(self, rel: str, text: str) -> Path:
        path = self.project / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def post(self, file_path) -> subprocess.CompletedProcess:
        return self.run_hook("post_write.py", {"cwd": str(self.project), "tool_input": {"file_path": str(file_path)}})

    def assert_silent(self, file_path):
        result = self.post(file_path)
        self.assertEqual((0, b"", b""), (result.returncode, result.stdout, result.stderr), file_path)

    def make_workspace(self):
        self.write("knowledge/INDEX.md", "x")
        self.write(".claude/hooks/triggers.json", "{}")

    def test_missing_disclaimer_reaches_claude_as_json(self):
        result = self.post(self.write("docs/legal-audit/SUMMARY.md", "# Titel\n"))
        self.assertIn("Disclaimer-Block", self.context(result, "PostToolUse"))
        self.assertEqual(b"", result.stderr)

    def test_relative_path_uses_the_event_cwd(self):
        self.write("docs/legal-audit/SUMMARY.md", "# Titel\n")
        self.assertTrue(self.post("docs/legal-audit/SUMMARY.md").stdout)

    def test_complete_file_is_silent(self):
        self.assert_silent(self.write("docs/legal-audit/SUMMARY.md", DISCLAIMER))

    def test_unrelated_project_files_are_ignored(self):
        for rel in ("mydocs/legal-audit/a.md", "templates/mail.md", "knowledge/a.md", "audits/a.md",
                    "docs/legal-audit/README.md", "docs/legal-audit/a.txt"):
            self.assert_silent(self.write(rel, "# Titel\n"))

    def test_workspace_folders_are_checked(self):
        self.make_workspace()
        for rel in ("templates/a.md", "knowledge/themen/a.md", "audits/x/a.md"):
            self.assertTrue(self.post(self.write(rel, "# Titel\n")).stdout, rel)
        self.assert_silent(self.write("my-templates/a.md", "# Titel\n"))

    def test_duplicate_ids_exit_2_with_all_messages_on_stderr(self):
        body = "## Finding F-001: a\n## Finding F-002: b\n## Finding F-001: c\n"
        result = self.post(self.write("docs/legal-audit/LegalAudit.md", body))
        message = result.stderr.decode("utf-8")
        self.assertEqual((2, b""), (result.returncode, result.stdout))
        self.assertIn("F-001", message)
        self.assertNotIn("F-002", message)
        self.assertIn("Disclaimer-Block", message)

    def test_unexpected_input_is_harmless(self):
        for payload in (b"", b"[]", b'{"tool_input": []}', b'{"tool_input": {"file_path": 1}}'):
            self.assertEqual(0, self.run_hook("post_write.py", payload).returncode)


class Registration(HookCase):
    EXPECTED = {"SessionStart": "session_start.py", "UserPromptSubmit": "prompt_submit.py",
                "PostToolUse": "post_write.py"}
    SOURCES = ((".claude-plugin/plugin.json", "${CLAUDE_PLUGIN_ROOT}"),
               (".claude/settings.json", "${CLAUDE_PROJECT_DIR}"))

    def handlers(self):
        for source, placeholder in self.SOURCES:
            hooks = json.loads((REPO / source).read_text(encoding="utf-8"))["hooks"]
            self.assertEqual(set(self.EXPECTED), set(hooks))
            for event, script in self.EXPECTED.items():
                handler, = hooks[event][0]["hooks"]
                yield script, placeholder, handler

    def test_scripts_exist_and_have_a_timeout(self):
        for script, placeholder, handler in self.handlers():
            self.assertTrue((HOOKS / script).is_file())
            self.assertIn(f'"{placeholder}/.claude/hooks/{script}"', handler["command"])
            self.assertTrue(0 < handler["timeout"] <= 30)

    def test_command_works_in_every_available_shell(self):
        shells = [[path, flag] for name, flag in (("sh", "-c"), ("dash", "-c"), ("pwsh", "-Command"),
                                                  ("powershell", "-Command")) if (path := shutil.which(name))]
        if not shells or not shutil.which("python"):
            self.skipTest("keine Shell oder kein python im PATH")
        target = self.project / "docs" / "legal-audit" / "LegalAudit.md"
        target.parent.mkdir(parents=True)
        target.write_text("## Finding F-001: a\n## Finding F-001: b\n", encoding="utf-8")
        events = {"prompt_submit.py": ({"prompt": "Prüfe das Impressum"}, 0),
                  "post_write.py": ({"tool_input": {"file_path": str(target)}}, 2)}
        for script, placeholder, handler in self.handlers():
            if script not in events:
                continue
            event, code = events[script]
            command = handler["command"].replace(placeholder, REPO.as_posix())
            for shell in shells:
                with self.subTest(shell=shell[0], script=script):
                    result = subprocess.run(shell + [command], input=json.dumps(event).encode("utf-8"),
                                            capture_output=True, cwd=self.project, env=self.env, timeout=60)
                    self.assertEqual(code, result.returncode, result.stderr)
                    if code == 0:
                        self.assertIn("impressum.md", self.context(result, "UserPromptSubmit"))
                    else:
                        self.assertIn(b"F-001", result.stderr)


if __name__ == "__main__":
    unittest.main()
