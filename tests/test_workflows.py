"""Structure and security rules for .github/workflows (text based; YAML is only parsed if PyYAML is installed)."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import support

try:
    import yaml
except ImportError:
    yaml = None

REPO = support.HERE.parent
WORKFLOWS = {p.name: p.read_text(encoding="utf-8") for p in sorted((REPO / ".github" / "workflows").glob("*.yml"))}
RUN_RE = re.compile(r"^(?P<indent> *)(?:- )?run: (?P<rest>.*)$")


def run_blocks(text: str) -> list[str]:
    """The shell code of every `run:` key, dedented."""
    lines, blocks = text.splitlines(), []
    for number, line in enumerate(lines):
        match = RUN_RE.match(line)
        if not match:
            continue
        if not match.group("rest").startswith("|"):
            blocks.append(match.group("rest"))
            continue
        body = []
        for following in lines[number + 1:]:
            if following.strip() and len(following) - len(following.lstrip()) <= len(match.group("indent")):
                break
            body.append(following)
        blocks.append(textwrap.dedent("\n".join(body)))
    return blocks


def step_block(workflow: str, needle: str) -> str:
    return next(block for block in run_blocks(WORKFLOWS[workflow]) if needle in block)


class WorkflowRules(unittest.TestCase):
    def test_expected_workflows_exist(self):
        self.assertLessEqual({"kb-freshness.yml", "release.yml", "validate.yml"}, set(WORKFLOWS))

    def test_actions_are_pinned_by_commit_sha_with_version_comment(self):
        for name, text in WORKFLOWS.items():
            uses = re.findall(r"^\s*(?:- )?uses: (.*)$", text, re.MULTILINE)
            self.assertTrue(uses, name)
            for value in uses:
                self.assertRegex(value, r"^[\w.-]+/[\w./-]+@[0-9a-f]{40} # v\d+\.\d+\.\d+$", name)

    def test_no_template_expansion_inside_run(self):
        for name, text in WORKFLOWS.items():
            self.assertTrue(run_blocks(text), name)
            for block in run_blocks(text):
                self.assertNotIn("${{", block, name)

    def test_exit_codes_are_not_swallowed(self):
        for name, text in WORKFLOWS.items():
            for block in run_blocks(text):
                self.assertNotIn("|| true", block, name)
        scan = WORKFLOWS["validate.yml"].split("  placeholder-scan:")[1].split("\n  markdown-lint:")[0]
        self.assertIn("run: python scripts/find-placeholders.py", scan)
        self.assertNotIn("continue-on-error", scan)

    def test_top_level_permissions_are_read_only(self):
        for name, text in WORKFLOWS.items():
            self.assertRegex(text, r"(?m)^permissions:\n  contents: read\n\n", name)

    @unittest.skipIf(yaml is None, "PyYAML not installed")
    def test_yaml_is_valid_and_every_job_has_steps(self):
        for name, text in WORKFLOWS.items():
            for job_id, job in yaml.safe_load(text)["jobs"].items():
                self.assertIn("runs-on", job, f"{name}:{job_id}")
                for step in job["steps"]:
                    self.assertEqual(len({"run", "uses"} & set(step)), 1, f"{name}:{job_id}")


class ReleaseGate(unittest.TestCase):
    def test_release_job_needs_the_complete_validation(self):
        text = WORKFLOWS["release.yml"]
        validate, release = text.split("  bundle-and-release:")
        for command in ("unittest discover -s tests", "sync-platforms.py --check", "sync-pro-variants.py --check"):
            self.assertIn(command, validate)
        self.assertNotIn("contents: write", validate)
        self.assertIn("needs: validate", release)
        self.assertIn('gh release upload "$TAG"', release)
        self.assertIn('--title "${TAG} \u2022 legal-audit-de"', release)

    def check_tag(self, tag: str) -> subprocess.CompletedProcess:
        code = re.search(r"<<'PY'\n(.*?)\nPY\b", step_block("release.yml", "plugin.json"), re.DOTALL).group(1)
        return subprocess.run([sys.executable, "-c", code], cwd=REPO, env={**os.environ, "TAG": tag},
                              capture_output=True, text=True, encoding="utf-8", timeout=60)

    def test_tag_must_match_the_manifest_versions(self):
        version = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        self.assertEqual(self.check_tag(f"v{version}").returncode, 0)
        for tag in ("v0.0.1", version, f"v{version}-rc1", 'v1.0.0"; echo x'):
            self.assertEqual(self.check_tag(tag).returncode, 1, tag)


class ForeignProjectStep(unittest.TestCase):
    """Runs the CI step against stub hooks; the real hooks are checked by the workflow itself."""

    def run_step(self, root_expression: str) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp)
            hooks = plugin / ".claude" / "hooks"
            hooks.mkdir(parents=True)
            (plugin / "knowledge" / "themen").mkdir(parents=True)
            for hook, rel in (("session_start.py", "INDEX.md"), ("prompt_submit.py", "themen/cookie-consent.md")):
                (plugin / "knowledge" / rel).write_text(f"---\nx: 1\n---\n# Titel {rel}\n", encoding="utf-8")
                (hooks / hook).write_text(textwrap.dedent(f"""
                    import json, os
                    from pathlib import Path
                    source = {root_expression} / "knowledge" / "{rel}"
                    if source.is_file():
                        text = source.read_text(encoding="utf-8")
                        print(json.dumps({{"hookSpecificOutput": {{"additionalContext": text}}}}))
                    """), encoding="utf-8")
            return subprocess.run([sys.executable, "-c", step_block("validate.yml", "run_hook")],
                                  env={**os.environ, "GITHUB_WORKSPACE": str(plugin)}, capture_output=True,
                                  text=True, encoding="utf-8", timeout=120)

    def test_passes_when_the_kb_comes_from_the_plugin_root(self):
        result = self.run_step("Path(__file__).resolve().parents[2]")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_fails_when_the_kb_is_looked_up_in_the_project(self):
        result = self.run_step('Path(os.environ["CLAUDE_PROJECT_DIR"])')
        self.assertEqual(result.returncode, 1)
        self.assertIn("no output in a foreign project", result.stderr)


if __name__ == "__main__":
    unittest.main()
