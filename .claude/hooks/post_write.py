#!/usr/bin/env python3
"""
PostToolUse-Hook fuer legal-audit-de.

Prueft nach Write/Edit .md-Dateien unter docs/legal-audit/ (in jedem Projekt) sowie
unter knowledge/, audits/ und templates/ eines legal-audit-de-Workspace:
  1. Disclaimer-Block ist am Dateianfang vorhanden (Haftungsausschluss + Keine Rechtsberatung)
  2. Finding-IDs (F-NNN) sind eindeutig (nur fuer LegalAudit.md-Dateien)

Output:
  - Hinweis an Claude per JSON (additionalContext, Exit 0), wenn der Disclaimer fehlt.
    stderr mit Exit 0 wuerde Claude laut Hook-Doku nie sehen.
  - Exit 2 mit Meldung auf stderr bei doppelten Finding-IDs.
"""
from __future__ import annotations

import os
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True  # keep the plugin directory clean

import _hook_common as common  # noqa: E402

AUDIT_OUTPUT = re.compile(r"(?:^|/)docs/legal-audit/.+\.md$")
WORKSPACE_DIRS = frozenset({"knowledge", "templates", "audits"})

# Meta-Dateien (READMEs, INDEX, Tool-Kataloge) sind keine juristisch
# substantiellen KB-Inhalte. Spiegelt die Ausschluss-Liste aus
# .github/workflows/validate.yml (disclaimer-check Job).
DISCLAIMER_EXEMPT = re.compile(r"(?:^|/)(?:README(?:\.[^./]+)?|INDEX|tool-katalog)\.md$", re.IGNORECASE)

DISCLAIMER_HEAD = re.compile(r"Haftungsausschluss", re.IGNORECASE)
DISCLAIMER_BODY = re.compile(r"Keine\s+Rechtsberatung", re.IGNORECASE)
DISCLAIMER_MAX_LINES = 40
FINDING_ID = re.compile(r"^## Finding (F-\d{3,}\w*)", re.MULTILINE)  # whole token: F-100 is not F-1000


def target_path(event: dict) -> Path | None:
    """The written file; relative paths belong to the cwd of the event."""
    tool_input = event.get("tool_input")
    file_path = tool_input.get("file_path") if isinstance(tool_input, dict) else None
    if not isinstance(file_path, str) or not file_path or "\0" in file_path:
        return None
    base = event.get("cwd")
    path = Path(os.path.abspath(os.path.join(base if isinstance(base, str) else "", file_path)))
    return path if path.is_file() else None


def is_workspace(directory: Path) -> bool:
    """A legal-audit-de checkout; other projects have their own templates/ or knowledge/."""
    return (directory / "knowledge" / "INDEX.md").is_file() and (
        directory / ".claude" / "hooks" / "triggers.json"
    ).is_file()


def is_relevant(path: Path) -> bool:
    normalized = path.as_posix()
    if not normalized.endswith(".md") or DISCLAIMER_EXEMPT.search(normalized):
        return False
    if AUDIT_OUTPUT.search(normalized):
        return True
    return any(
        parent.name in WORKSPACE_DIRS and is_workspace(parent.parent) for parent in path.parents
    )


def disclaimer_warning(path: Path, text: str) -> str | None:
    head = "\n".join(text.splitlines()[:DISCLAIMER_MAX_LINES])
    if DISCLAIMER_HEAD.search(head) and DISCLAIMER_BODY.search(head):
        return None
    template = common.plugin_root() / "templates" / "disclaimer-block.md"
    return (
        f"[legal-audit-de] WARNUNG: In {path} fehlt der verpflichtende Disclaimer-Block "
        f"(Haftungsausschluss + Keine Rechtsberatung) in den ersten {DISCLAIMER_MAX_LINES} Zeilen. "
        f"Vorlage: {template.as_posix()}"
    )


def duplicate_ids(path: Path, text: str) -> list[str]:
    if path.name != "LegalAudit.md":
        return []
    return sorted(fid for fid, count in Counter(FINDING_ID.findall(text)).items() if count > 1)


def main() -> int:
    common.use_utf8_streams()
    path = target_path(common.read_event())
    if path is None or not is_relevant(path):
        return 0
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, ValueError) as exc:
        common.warn(f"{path} nicht lesbar: {exc}")
        return 0

    warning = disclaimer_warning(path, text)
    duplicates = duplicate_ids(path, text)
    if duplicates:
        # Exit 2 discards stdout, so both messages go to stderr.
        if warning:
            print(warning, file=sys.stderr)
        common.warn(f"FEHLER: {path} enthaelt doppelte Finding-IDs: {', '.join(duplicates)}")
        return 2
    if warning:
        common.emit_context("PostToolUse", warning)
    return 0


if __name__ == "__main__":
    sys.exit(main())
