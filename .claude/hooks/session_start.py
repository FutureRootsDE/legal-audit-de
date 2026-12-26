#!/usr/bin/env python3
"""
SessionStart-Hook fuer legal-audit-de (Python-Implementierung fuer UTF-8-Korrektheit).

1. Liest knowledge/INDEX.md aus dem Plugin (nie aus dem Nutzerprojekt) und gibt
   es als additionalContext zurueck.
2. Prueft Pro-Mode-Marker (kontextsparende Agents) und ergaenzt
   einen Reminder im additionalContext, damit der Orchestrator bei
   Subagent-Dispatches die `-pro`-Varianten waehlt.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the plugin directory clean

import _hook_common as common  # noqa: E402
import _kb_text as kb_text  # noqa: E402

PRO_MODE_FILENAME = "pro-mode.json"
FALLBACK_FILENAME = "legal-audit-de-pro-mode.json"
MAX_CONTEXT_CHARS = 9_500  # whole output, below the 10,000 character cap of Claude Code
# Sections of INDEX.md without value for finding a KB file, least useful first.
DISPENSABLE_SECTIONS = ("Update-Historie", "Bearbeitungs-Hinweise", "Cross-Ref-Konventionen")


def load_pro_mode_marker() -> dict | None:
    """Return parsed marker dict if Pro-Mode is enabled, else None."""
    candidates: list[Path] = []
    plugin_data = os.environ.get("CLAUDE_PLUGIN_DATA")
    if plugin_data:
        candidates.append(Path(plugin_data) / PRO_MODE_FILENAME)
    try:
        candidates.append(Path.home() / ".claude" / FALLBACK_FILENAME)
    except RuntimeError:  # no home directory: the index must load anyway
        pass
    for path in candidates:
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and data.get("enabled") is True:
            data.setdefault("_marker_path", str(path))
            return data
    return None


def pro_mode_reminder(marker: dict) -> str:
    set_at = marker.get("set_at", "?")
    marker_path = marker.get("_marker_path", "?")
    return (
        "\n\n"
        "================================================================\n"
        "PRO-MODE AKTIV (kontextsparende Agents)\n"
        "================================================================\n"
        "Beim Dispatch von Subagents IMMER die `-pro`-Variante waehlen:\n"
        "  - `legal-auditor-pro`     (statt `legal-auditor`)\n"
        "  - `legal-researcher-pro`  (statt `legal-researcher`)\n"
        "  - `legal-text-writer-pro` (statt `legal-text-writer`)\n"
        "\n"
        "Grund: Marker {path} (gesetzt {set_at}).\n"
        "Deaktivieren: `/legal-pro-mode disable`\n"
        "================================================================\n"
    ).format(path=marker_path, set_at=set_at)


def fit_index(content: str, limit: int, index_path: Path) -> str:
    """INDEX.md within the limit: drop dispensable sections first, then cut the end."""
    if len(content) <= limit:
        return content
    note = f"\n\nIndex gekürzt. Vollständig: `{index_path.as_posix()}`"
    for title in DISPENSABLE_SECTIONS:
        content = kb_text.drop_section(content, title).rstrip()
        if len(content) + len(note) <= limit:
            return content + note
    return kb_text.shorten(content, limit - len(note)) + note


def index_context(limit: int) -> str | None:
    index_path = common.plugin_root() / "knowledge" / "INDEX.md"
    try:
        content = index_path.read_text(encoding="utf-8")
    except (OSError, ValueError) as exc:
        common.warn(f"INDEX.md nicht lesbar: {exc}")
        return None
    header = (
        "# legal-audit-de: Knowledge Base Index (SessionStart-Hook)\n\n"
        "Der UserPromptSubmit-Hook zeigt bei passenden Schlagwörtern Auszüge der KB-Dateien. "
        "Volle Datei laden: `/legal-kb <thema>` oder Read. "
        f"KB-Ordner: `{index_path.parent.as_posix()}`\n\n---\n\n"
    )
    return header + fit_index(content, limit - len(header), index_path)


def main() -> int:
    common.use_utf8_streams()
    event = common.read_event()

    # Reminder first: it must survive if Claude Code truncates long context.
    marker = load_pro_mode_marker()
    reminder = pro_mode_reminder(marker).strip() + "\n\n" if marker is not None else ""
    pieces = [piece for piece in (reminder, index_context(MAX_CONTEXT_CHARS - len(reminder))) if piece]
    if not pieces:
        return 0

    if common.claim_event(event.get("session_id"), "SessionStart", str(event.get("source", ""))):
        common.emit_context("SessionStart", "".join(pieces))
    return 0


if __name__ == "__main__":
    sys.exit(main())
