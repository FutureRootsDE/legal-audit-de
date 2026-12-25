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
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
HOOKS = REPO / ".claude" / "hooks"
sys.path.insert(0, str(HOOKS))

import _hook_common as common  # noqa: E402
import _kb_text as kb_text  # noqa: E402
import session_start  # noqa: E402

CONTEXT_CAP = 10_000  # characters, documented by Claude Code
PREVIEW = 2_000  # characters Claude still sees above the cap
MANY_HITS = ("AGB, Impressum, Widerruf, Newsletter, Cookies, AVV, TOM, DSFA, VVT, DSGVO, BDSG, TDDDG, DSA, DMA, KUG, "
             "Marke, NIS2, BFSG, Datenpanne, Drittland, Google Fonts, Social Media, Siegel, Planet49, DSK, EDPB, BfDI, "
             "Pre-Launch, Kanzleien, Cookiebot, Tool-Katalog, Zitatrecht, Influencer, Preisangaben, GPSR prüfen")
DISCLAIMER = "> **Haftungsausschluss: Keine Rechtsberatung**\n\n"


def link_directory(link: Path, target: Path) -> None:
    """Junction on Windows (needs no privileges, is no symlink), symlink elsewhere."""
    if os.name == "nt":
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
    else:
        os.symlink(target, link, target_is_directory=True)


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

    def run_hook(self, script: str, event, root: Path = REPO, **env) -> subprocess.CompletedProcess:
        payload = event if isinstance(event, bytes) else json.dumps(event, ensure_ascii=False).encode("utf-8")
        return subprocess.run(
            [sys.executable, str(root / ".claude" / "hooks" / script)], input=payload, capture_output=True,
            cwd=self.project, env={**self.env, **env}, timeout=60,
        )

    def context(self, result: subprocess.CompletedProcess, event_name: str) -> str:
        self.assertEqual(0, result.returncode, result.stderr.decode("utf-8", "replace"))
        output = json.loads(result.stdout.decode("utf-8"))["hookSpecificOutput"]
        self.assertEqual(event_name, output["hookEventName"])
        return output["additionalContext"]

    def prompt_context(self, prompt: str, root: Path = REPO) -> str:
        return self.context(self.run_hook("prompt_submit.py", {"prompt": prompt}, root), "UserPromptSubmit")

    def make_root(self, files: dict[str, str], listed: list[str], limits: dict | None = None) -> Path:
        """A plugin of its own: copies of the hook scripts next to a small knowledge base."""
        root = self.base / "plugin"
        (root / ".claude" / "hooks").mkdir(parents=True)
        for script in HOOKS.glob("*.py"):
            shutil.copy(script, root / ".claude" / "hooks")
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

    def test_index_loads_without_a_home_directory(self):
        for name in ("HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH"):
            self.env.pop(name, None)
        context = self.context(self.run_hook("session_start.py", {"source": "startup"}), "SessionStart")
        self.assertIn((REPO / "knowledge" / "INDEX.md").read_text(encoding="utf-8")[:500], context)

    def test_marker_lookup_without_a_home_directory(self):
        data = self.base / "data"
        data.mkdir()
        with mock.patch.object(session_start.Path, "home", side_effect=RuntimeError("no home")):
            with mock.patch.dict(os.environ, {"CLAUDE_PLUGIN_DATA": str(data)}):
                self.assertIsNone(session_start.load_pro_mode_marker())
                (data / "pro-mode.json").write_text('{"enabled": true}', encoding="utf-8")
                self.assertIsNotNone(session_start.load_pro_mode_marker())

    def test_prompt_shows_path_date_and_overview(self):
        context = self.prompt_context("Prüfe bitte das Impressum")
        path = REPO / "knowledge" / "themen" / "impressum.md"
        text = path.read_text(encoding="utf-8")
        overview = text.split("## Kurz-Ueberblick", 1)[1].split("\n## ", 1)[0].strip()
        self.assertIn(overview[:200], context)
        self.assertIn(f"Datei: `{path.as_posix()}`", context)
        self.assertRegex(context, r"Stand: verifiziert-am \d{4}-\d\d-\d\d")
        self.assertIn("nur Wegweiser", context[:PREVIEW])

    def test_project_files_are_ignored(self):
        (self.project / ".claude" / "hooks").mkdir(parents=True)
        (self.project / "knowledge").mkdir()
        (self.project / "secret.md").write_text("GEHEIM", encoding="utf-8")
        (self.project / "knowledge" / "INDEX.md").write_text("GEHEIM", encoding="utf-8")
        evil = {"triggers": [{"pattern": ".", "files": ["../secret.md", "INDEX.md"]}]}
        (self.project / ".claude" / "hooks" / "triggers.json").write_text(json.dumps(evil), encoding="utf-8")
        self.assertEqual(b"", self.run_hook("prompt_submit.py", {"prompt": "hallo"}).stdout)
        self.assertNotIn("GEHEIM", self.context(self.run_hook("session_start.py", {}), "SessionStart"))

    def test_environment_cannot_move_the_plugin_root(self):
        root = self.make_root({"INDEX.md": "GEHEIM", "a.md": "GEHEIM"}, ["a.md"])
        env = {"LEGAL_AUDIT_PLUGIN_ROOT": str(root)}
        self.assertEqual(b"", self.run_hook("prompt_submit.py", {"prompt": "trigger"}, **env).stdout)
        context = self.context(self.run_hook("session_start.py", {}, **env), "SessionStart")
        self.assertNotIn("GEHEIM", context)
        self.assertIn((REPO / "knowledge").as_posix(), context)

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
        result = self.run_hook("prompt_submit.py", {"prompt": "trigger"}, root)
        context = self.context(result, "UserPromptSubmit")
        self.assertIn("INHALT", context)
        self.assertNotIn("GEHEIM", context)
        self.assertNotIn("TEXT", context)
        rejected = len(set(listed)) - 1  # both spellings of the absolute path are equal on POSIX
        self.assertEqual(rejected, result.stderr.decode("utf-8").count("abgewiesen"))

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
    def test_many_hits_stay_below_the_cap(self):
        context = self.prompt_context(MANY_HITS)
        self.assertLessEqual(len(context), 9_000)
        paths = [Path(line.split("`")[1]) for line in context.splitlines() if line.startswith("Datei: ")]
        self.assertEqual(4, len(paths))
        for path in paths:
            self.assertTrue(path.is_absolute() and path.is_file(), path)
            self.assertIn(REPO / "knowledge", path.parents)
        self.assertIn("Weitere Treffer ohne Auszug", context)

    def test_further_matches_are_listed_without_content(self):
        names = [f"themen/f{i}.md" for i in range(6)]
        root = self.make_root({n: f"INHALT-{n}" for n in names}, names + names[:2])
        context = self.prompt_context("trigger", root)
        self.assertEqual(4, context.count("INHALT-"))
        self.assertIn("- themen/f4.md\n- themen/f5.md\n", context)

    def test_long_list_is_bounded(self):
        names = [f"themen/{'langer-name-' * 5}{i}.md" for i in range(200)]
        root = self.make_root({n: "INHALT " * 2_000 for n in names}, names)
        context = self.prompt_context("trigger", root)
        self.assertLessEqual(len(context), 9_000)
        self.assertRegex(context, r"- und \d+ weitere")

    def test_many_allowed_files_still_fit(self):
        names = [f"f{i}.md" for i in range(100)]
        root = self.make_root({n: "INHALT " * 2_000 for n in names}, names, {"max_files": 100, "max_chars": 2_000})
        self.assertLessEqual(len(self.prompt_context("trigger", root)), 2_000)

    def test_excerpts_are_cut_between_words_and_marked(self):
        text = "## Kurz-Ueberblick\n\n" + "Wortgruppe " * 2_000 + "\n\n## Weiter\n\nDANACH\n"
        root = self.make_root({"a.md": text, "b.md": text, "c.md": "KLEIN"}, ["a.md", "b.md", "c.md"])
        context = self.prompt_context("trigger", root)
        self.assertEqual(2, context.count(kb_text.CUT_NOTE))
        self.assertNotRegex(context.replace("Wortgruppe", ""), r"\bWort")
        self.assertNotIn("DANACH", context)
        self.assertIn("KLEIN", context)
        self.assertGreater(len(context), 8_500)
        first, second = (part.count("Wortgruppe") for part in context.split("\nDatei: `")[1:3])
        self.assertLessEqual(abs(first - second), 1)

    def test_small_file_is_shown_completely(self):
        text = "---\nverifiziert-am: 2026-01-02\n---\n\n## Kurz-Überblick\n\nKURZ\n\n## Details\n\nDETAIL\n"
        root = self.make_root({"a.md": text}, ["a.md"])
        self.assertIn(text.strip(), self.prompt_context("trigger", root))

    def test_invalid_limits_fall_back_to_defaults(self):
        names = [f"f{i}.md" for i in range(5)]
        for limits in ({"max_files": "viele", "max_chars": -1}, {"max_files": 0, "max_chars": 64_000}):
            root = self.make_root({n: "INHALT " * 3_000 for n in names}, names, limits)
            context = self.prompt_context("trigger", root)
            self.assertEqual(4, context.count("\nDatei: `"))
            self.assertLessEqual(len(context), 9_000)
            shutil.rmtree(root)

    def test_missing_file_is_reported(self):
        root = self.make_root({"a.md": "INHALT"}, ["neu.md", "a.md"])
        context = self.prompt_context("trigger", root)
        self.assertIn("`/legal-update neu`", context)
        self.assertIn("INHALT", context)

    def test_only_the_start_of_the_prompt_is_matched(self):
        root = self.make_root({"a.md": "INHALT"}, ["a.md"])
        late = self.run_hook("prompt_submit.py", {"prompt": "x" * 20_000 + "trigger"}, root)
        self.assertEqual(b"", late.stdout)
        self.assertIn("INHALT", self.prompt_context("x" * 19_000 + "trigger", root))


class Excerpt(unittest.TestCase):
    def test_every_kb_file_has_an_excerpt_from_its_overview(self):
        for path in (REPO / "knowledge").rglob("*.md"):
            if path.name == "INDEX.md":
                continue
            text = path.read_text(encoding="utf-8")
            with self.subTest(path.name):
                self.assertIsNotNone(kb_text.OVERVIEW_HEADING.search(text))
                self.assertGreater(len(kb_text.excerpt(text)), 40)
                self.assertNotIn("Haftungsausschluss", kb_text.excerpt(text))
                if path.name != "SUMMARY.md":  # navigation page without legal statements
                    self.assertIn("verifiziert-am", kb_text.checked_on(text))

    def test_fallback_is_the_first_paragraph_after_the_disclaimer(self):
        text = "---\na: b\n---\n\n> **Haftungsausschluss**\n>\n> Text\n\n# Titel\n\nErster Absatz.\n\nZweiter.\n"
        self.assertEqual("Erster Absatz.", kb_text.excerpt(text))
        self.assertEqual("", kb_text.excerpt("# Nur Titel\n"))

    def test_shorten_never_exceeds_the_limit(self):
        for limit in range(0, 80):
            for text in ("ein paar kurze Worte " * 10, "x" * 200):
                self.assertLessEqual(len(kb_text.shorten(text, limit)), limit)


class IndexSize(unittest.TestCase):
    PATH = REPO / "knowledge" / "INDEX.md"

    def test_grown_index_drops_the_history_first(self):
        index = "# Index\n\n## Dateien\n\nWICHTIG\n\n## Bearbeitungs-Hinweise\n\nREGEL\n\n## Update-Historie (x)\n\n" + "alt " * 900
        result = session_start.fit_index(index, 2_000, self.PATH)
        self.assertLessEqual(len(result), 2_000)
        self.assertIn("WICHTIG", result)
        self.assertIn("REGEL", result)
        self.assertNotIn("alt alt", result)
        self.assertIn(self.PATH.as_posix(), result)

    def test_huge_index_is_cut_with_a_pointer(self):
        result = session_start.fit_index("## Dateien\n\n" + "eintrag " * 5_000, 3_000, self.PATH)
        self.assertLessEqual(len(result), 3_000)
        self.assertIn(kb_text.CUT_NOTE.strip(), result)
        self.assertTrue(result.endswith(f"`{self.PATH.as_posix()}`"))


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
        past = time.time() - common.DEDUP_WINDOW_SECONDS - 1
        os.utime(marker, (past, past))
        self.assertEqual(1, self._parallel_outputs())

    def test_window_covers_parallel_starts_but_no_later_event(self):
        self.assertEqual(10, common.DEDUP_WINDOW_SECONDS)
        event = {"session_id": "s1", "source": "compact"}
        self.assertTrue(self.run_hook("session_start.py", event).stdout)
        marker, = (self.temp / "legal-audit-de").iterdir()
        past = time.time() - 11
        os.utime(marker, (past, past))
        self.assertTrue(self.run_hook("session_start.py", event).stdout)

    @staticmethod
    def _old_files(directory: Path, *names: str) -> list[Path]:
        paths = [directory / name for name in names]
        for path in paths:
            path.touch()
            os.utime(path, (1, 1))
        return paths

    def test_old_markers_are_removed_and_foreign_files_kept(self):
        directory = self.temp / "legal-audit-de"
        directory.mkdir()
        key = "a" * 64
        old = self._old_files(directory, f"hook-event-{key}.marker", f"hook-event-{key}.123.marker")
        foreign = self._old_files(directory, "notizen.txt", key, f"{key}.123", f"hook-event-{key}.marker.bak",
                                  f"x-hook-event-{key}.marker", "hook-event-abc.marker")
        self.run_hook("prompt_submit.py", self.PROMPT)
        self.assertEqual([], [path.name for path in old if path.exists()])
        self.assertEqual([], [path.name for path in foreign if not path.exists()])

    def test_created_marker_matches_the_cleanup_pattern(self):
        self.run_hook("prompt_submit.py", self.PROMPT)
        marker, = (self.temp / "legal-audit-de").iterdir()
        self.assertRegex(marker.name, r"\Ahook-event-[0-9a-f]{64}\.marker\Z")

    def test_linked_marker_directory_is_left_alone(self):
        target = self.base / "elsewhere"
        target.mkdir()
        old = self._old_files(target, f"hook-event-{'a' * 64}.marker", "b" * 64)
        link_directory(self.temp / "legal-audit-de", target)
        for _ in range(2):  # no dedup: every run loads
            self.assertTrue(self.run_hook("prompt_submit.py", self.PROMPT).stdout)
        self.assertEqual({path.name for path in old}, {path.name for path in target.iterdir()})

    def test_marker_directory_of_another_user_is_left_alone(self):
        directory = self.temp / "legal-audit-de"
        directory.mkdir()
        old, = self._old_files(directory, f"hook-event-{'a' * 64}.marker")
        other = directory.stat().st_uid + 1
        with mock.patch.object(common.tempfile, "gettempdir", return_value=str(self.temp)), \
                mock.patch.object(common.os, "getuid", return_value=other, create=True), \
                mock.patch.object(common, "warn"):
            self.assertTrue(common.claim_event("s1", "x"))
            self.assertTrue(common.claim_event("s1", "x"))
        self.assertEqual([old], list(directory.iterdir()))

    @unittest.skipUnless(os.name == "posix", "POSIX-Rechte")
    def test_marker_directory_is_private(self):
        self.run_hook("prompt_submit.py", self.PROMPT)
        self.assertEqual(0o700, (self.temp / "legal-audit-de").stat().st_mode & 0o777)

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

    def test_ids_are_compared_as_whole_tokens(self):
        for ids, code in ((("F-100", "F-1000"), 0), (("F-100", "F-100a"), 0), (("F-1000", "F-1000"), 2)):
            body = DISCLAIMER + "".join(f"## Finding {finding}: Titel\n" for finding in ids)
            result = self.post(self.write("docs/legal-audit/LegalAudit.md", body))
            self.assertEqual(code, result.returncode, ids)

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
