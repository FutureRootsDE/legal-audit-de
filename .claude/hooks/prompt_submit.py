#!/usr/bin/env python3
"""
UserPromptSubmit-Hook fuer legal-audit-de.

Input:   JSON auf stdin mit den Feldern prompt und session_id
Output:  JSON auf stdout mit hookSpecificOutput.additionalContext
Verhalten:
  - Liest triggers.json und knowledge/ ausschliesslich aus dem Plugin, nie aus dem Nutzerprojekt
  - Matcht jeden Regex gegen den Anfang des Prompts (MAX_PROMPT_CHARS)
  - Laedt ganze KB-Dateien in Trigger-Reihenfolge bis zum Budget (limits in triggers.json)
  - Nennt den Rest als Liste mit Hinweis auf /legal-kb
  - Bei keinem Match: exit 0 ohne Ausgabe
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the plugin directory clean

import _hook_common as common  # noqa: E402

MAX_PROMPT_CHARS = 20_000
DEFAULT_MAX_FILES = 4
DEFAULT_MAX_BYTES = 64_000


def load_config(path: Path) -> dict:
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        common.warn(f"triggers.json nicht lesbar: {exc}")
        return {}
    return config if isinstance(config, dict) else {}


def read_limits(config: dict) -> tuple[int, int]:
    limits = config.get("limits")
    limits = limits if isinstance(limits, dict) else {}

    def positive(name: str, default: int) -> int:
        value = limits.get(name, default)
        if isinstance(value, int) and not isinstance(value, bool) and value > 0:
            return value
        common.warn(f"limits.{name} ungueltig, nutze {default}")
        return default

    return positive("max_files", DEFAULT_MAX_FILES), positive("max_bytes", DEFAULT_MAX_BYTES)


def match_files(config: dict, prompt: str) -> list[str]:
    """Relative KB paths of all matching triggers, in trigger order, without duplicates."""
    matched: dict[str, None] = {}
    for trigger in config.get("triggers", []):
        pattern = trigger.get("pattern", "")
        if not pattern:
            continue
        try:
            hit = re.search(pattern, prompt)
        except re.error as exc:
            common.warn(f"Trigger-Muster ungueltig ({exc}): {pattern}")
            continue
        if hit:
            matched.update(dict.fromkeys(trigger.get("files", [])))
    return list(matched)


def resolve_kb_file(kb_dir: Path, rel: object) -> Path | None:
    """Absolute path inside kb_dir, or None if the entry points anywhere else."""
    if not isinstance(rel, str) or not rel.endswith(".md") or "\0" in rel:
        return None
    parts = re.split(r"[\\/]", rel)
    if ".." in parts or parts[0] == "" or ":" in parts[0]:
        return None
    base = kb_dir.resolve()
    target = base.joinpath(*parts).resolve()
    if base not in target.parents or target.suffix != ".md":
        return None
    return target


def select_files(kb_dir: Path, matched: list[str], limits: tuple[int, int]):
    """Return (loaded, skipped, missing); the first readable file is always loaded."""
    max_files, max_bytes = limits
    loaded: list[tuple[str, Path, str]] = []
    skipped: list[str] = []
    missing: list[str] = []
    used = 0
    for rel in matched:
        path = resolve_kb_file(kb_dir, rel)
        if path is None:
            common.warn(f"Pfad ausserhalb der Knowledge Base abgewiesen: {rel!r}")
            continue
        try:
            raw = path.read_bytes().replace(b"\r\n", b"\n")
        except FileNotFoundError:
            missing.append(rel)
            continue
        except OSError as exc:
            common.warn(f"{rel} nicht lesbar: {exc}")
            continue
        if loaded and (len(loaded) >= max_files or used + len(raw) > max_bytes):
            skipped.append(rel)
            continue
        used += len(raw)
        loaded.append((rel, path, raw.decode("utf-8", "replace")))
    return loaded, skipped, missing


def _slug(rel: str) -> str:
    return rel.rsplit("/", 1)[-1][: -len(".md")]


def build_context(loaded, skipped, missing) -> str:
    # Claude Code replaces context above 10,000 characters by a file path and a
    # 2,000 character preview. All paths therefore come first.
    lines = [
        "# legal-audit-de: relevante KB-Dateien (UserPromptSubmit-Hook)",
        "",
        f"Schlagwoerter in der Nachricht passen zu {len(loaded)} geladenen KB-Datei(en). "
        "Nutze sie als Primaer-Referenz. Ist der Inhalt unten gekuerzt, lies die Dateien mit Read:",
        "",
    ]
    lines += [f"- `{path.as_posix()}`" for _rel, path, _text in loaded]
    if skipped:
        lines += ["", "Ebenfalls relevant, aber nicht geladen (Ladebudget), bei Bedarf nachladen:", ""]
        lines += [f"- {rel}: `/legal-kb {_slug(rel)}`" for rel in skipped]
    if missing:
        lines += ["", "Noch nicht befuellt:", ""]
        lines += [f"- {rel}: `/legal-update {_slug(rel)}`" for rel in missing]
    blocks = ["\n".join(lines) + "\n"] + [f"### {rel}\n\n{text}\n" for rel, _path, text in loaded]
    return "\n\n---\n\n".join(blocks)


def main() -> int:
    common.use_utf8_streams()
    event = common.read_event()
    prompt = event.get("prompt")
    if not isinstance(prompt, str) or not prompt:
        return 0

    root = common.plugin_root()
    config = load_config(root / ".claude" / "hooks" / "triggers.json")
    matched = match_files(config, prompt[:MAX_PROMPT_CHARS])
    if not matched:
        return 0

    loaded, skipped, missing = select_files(root / "knowledge", matched, read_limits(config))
    if not (loaded or missing):
        return 0

    prompt_hash = hashlib.sha256(prompt.encode("utf-8", "replace")).hexdigest()[:16]
    if common.claim_event(event.get("session_id"), "UserPromptSubmit", prompt_hash):
        common.emit_context("UserPromptSubmit", build_context(loaded, skipped, missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
