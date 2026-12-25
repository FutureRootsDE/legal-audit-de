"""templates/git-hooks/pre-commit.sh: audit age must not depend on the file mtime."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import support

HOOK = support.HERE.parent / "templates" / "git-hooks" / "pre-commit.sh"


def find_bash() -> str | None:
    """On Windows use the bash of Git; a plain `bash` may be the WSL launcher."""
    if os.name != "nt":
        return shutil.which("bash")
    git = shutil.which("git")
    if not git:
        return None
    exec_path = subprocess.run([git, "--exec-path"], capture_output=True, text=True, check=True).stdout.strip()
    candidate = Path(exec_path).parents[2] / "bin" / "bash.exe"
    return str(candidate) if candidate.is_file() else None


BASH = find_bash()


def days_ago(days: int) -> str:
    return (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")


@unittest.skipUnless(BASH, "bash not available")
class PreCommitHookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init", "-q")

    def git(self, *args: str, **env: str) -> None:
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                        "-c", f"core.hooksPath={self.repo / 'none'}", *args],
                       cwd=self.repo, env={**os.environ, **env}, check=True, capture_output=True)

    def stage(self, name: str, text: str = "x\n") -> None:
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        self.git("add", name)

    def audit(self, text: str, commit_days_ago: int | None = None) -> None:
        self.stage("docs/legal-audit/LegalAudit.md", text)
        if commit_days_ago is not None:
            stamp = f"{days_ago(commit_days_ago)}T00:00:00Z"
            self.git("commit", "-q", "-m", "audit", GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)

    def run_hook(self) -> subprocess.CompletedProcess:
        return subprocess.run([BASH, HOOK.as_posix()], cwd=self.repo, env={**os.environ, "LEGAL_AUDIT_STRICT": "1"},
                              capture_output=True, text=True, encoding="utf-8", timeout=60)

    def test_old_date_in_the_file_wins_over_fresh_mtime_and_commit(self):
        self.audit(f"> **Stand:** {days_ago(1)}\n| **Auditiert am** | {days_ago(100)} 10:00 UTC |\n", 0)
        self.stage("impressum.html")
        result = self.run_hook()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("VERALTET (100 Tage alt", result.stderr)

    def test_recent_date_in_the_file_is_current(self):
        self.audit(f"| **Auditiert am** | {days_ago(5)} |\n", 200)
        self.stage("impressum.html")
        result = self.run_hook()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("AKTUELL (5 Tage alt)", result.stderr)

    def test_commit_date_is_used_without_a_usable_date_in_the_file(self):
        for line in ("ohne Datum", "Auditiert am 2999-01-01", "Auditiert am 2026-99-99"):
            with self.subTest(line=line):
                self.audit(line + "\n", 60)
                self.stage("impressum.html", line)
                result = self.run_hook()
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("VERALTET (60 Tage alt", result.stderr)

    def test_author_is_not_auth(self):
        self.stage("src/author-page.tsx")
        self.assertEqual(self.run_hook().stderr, "")
        for name in ("src/authorization.ts", "src/oauth.ts", "src/author/auth.ts"):
            with self.subTest(name=name):
                self.stage(name)
                self.assertIn(name, self.run_hook().stderr)


if __name__ == "__main__":
    unittest.main()
