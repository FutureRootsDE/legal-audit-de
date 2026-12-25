#!/usr/bin/env python3
"""
UserPromptSubmit-Hook fuer legal-audit-de.

Input:   JSON auf stdin mit den Feldern prompt und session_id
Output:  JSON auf stdout mit hookSpecificOutput.additionalContext
Verhalten:
  - Liest triggers.json und knowledge/ ausschliesslich aus dem Plugin, nie aus dem Nutzerprojekt
  - Matcht jeden Regex gegen den Anfang des Prompts (MAX_PROMPT_CHARS)
  - Gibt je Treffer Pfad, Pruefstand und einen Auszug aus, in Trigger-Reihenfolge
  - Haelt limits.max_files und limits.max_chars aus triggers.json ein (gesamte Ausgabe)
  - Nennt weitere Treffer nur als Pfadliste
  - Bei keinem Match: exit 0 ohne Ausgabe
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.dont_write_bytecode = True  # keep the plugin directory clean

import _hook_common as common  # noqa: E402
import _kb_text as kb_text  # noqa: E402

MAX_PROMPT_CHARS = 20_000
DEFAULT_MAX_FILES = 4
DEFAULT_MAX_CHARS = 9_000
MIN_MAX_CHARS = 2_000  # below this the frame text alone would not fit
MIN_EXCERPT_CHARS = 200


def load_config(path: Path) -> dict:
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        common.warn(f"triggers.json nicht lesbar: {exc}")
        return {}
    return config if isinstance(config, dict) else {}


def read_limits(config: dict) -> tuple[int, int]:
    """Return (max_files, max_chars)."""
    limits = config.get("limits")
    limits = limits if isinstance(limits, dict) else {}

    def checked(name: str, default: int, low: int, high: int | None = None) -> int:
        value = limits.get(name, default)
        valid = isinstance(value, int) and not isinstance(value, bool) and value >= low
        if valid and (high is None or value <= high):
            return value
        common.warn(f"limits.{name} ungueltig, nutze {default}")
        return default

    return (
        checked("max_files", DEFAULT_MAX_FILES, 1),
        checked("max_chars", DEFAULT_MAX_CHARS, MIN_MAX_CHARS, kb_text.CONTEXT_CAP_CHARS),
    )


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


@dataclass(frozen=True)
class KbFile:
    rel: str
    path: Path
    text: str

    @property
    def header(self) -> str:
        checked = kb_text.checked_on(self.text)
        stand = f"\nStand: {checked}" if checked else ""
        return f"## {_slug(self.rel)}\nDatei: `{self.path.as_posix()}`{stand}\n\n"


def _slug(rel: str) -> str:
    return rel.rsplit("/", 1)[-1][: -len(".md")]


def select_files(kb_dir: Path, matched: list[str], max_files: int) -> tuple[list[KbFile], list[str]]:
    """Return the files to show and the list entries for all further matches."""
    shown: list[KbFile] = []
    further: list[str] = []
    for rel in matched:
        path = resolve_kb_file(kb_dir, rel)
        if path is None:
            common.warn(f"Pfad ausserhalb der Knowledge Base abgewiesen: {rel!r}")
        elif not path.is_file():
            further.append(f"{rel} (noch nicht befüllt, `/legal-update {_slug(rel)}`)")
        elif len(shown) >= max_files:
            further.append(rel)
        else:
            try:
                shown.append(KbFile(rel, path, path.read_text(encoding="utf-8", errors="replace")))
            except OSError as exc:
                common.warn(f"{rel} nicht lesbar: {exc}")
    return shown, further


def build_intro(kb_dir: Path, further: list[str], max_chars: int) -> str:
    """Notice plus the list of further matches, which gets at most a fifth of the budget."""
    intro = (
        "# legal-audit-de: Treffer in der Rechts-Knowledge-Base\n\n"
        "Die Auszüge sind nur Wegweiser. Lade vor jeder rechtlichen Aussage die volle Datei: "
        "per Read über den absoluten Pfad oder per `/legal-kb <slug>`.\n\n"
    )
    if not further:
        return intro
    lines: list[str] = []
    room = max_chars // 5
    for entry in further:
        line = f"- {entry}\n"
        if len(line) > room:
            break
        room -= len(line)
        lines.append(line)
    if len(lines) < len(further):
        lines.append(f"- und {len(further) - len(lines)} weitere\n")
    return f"{intro}Weitere Treffer ohne Auszug, relativ zu `{kb_dir.as_posix()}`:\n{''.join(lines)}\n"


def build_context(kb_dir: Path, shown: list[KbFile], further: list[str], max_chars: int) -> str:
    separator = "\n\n"
    while True:
        intro = build_intro(kb_dir, further, max_chars)
        frame = len(intro) + sum(len(f.header) + len(separator) for f in shown)
        if len(shown) <= 1 or frame + MIN_EXCERPT_CHARS * len(shown) <= max_chars:
            break
        shown, further = shown[:-1], [shown[-1].rel, *further]

    budget = max_chars - frame
    excerpts = [kb_text.excerpt(f.text) for f in shown]
    shares = kb_text.fair_shares([len(e) for e in excerpts], budget)
    bodies = [kb_text.shorten(e, share) for e, share in zip(excerpts, shares)]
    spare = budget - sum(map(len, bodies))
    for i, file in enumerate(shown):
        full = file.text.strip()
        if len(full) - len(bodies[i]) <= spare:
            spare -= len(full) - len(bodies[i])
            bodies[i] = full
    context = intro + separator.join(f.header + body for f, body in zip(shown, bodies))
    return kb_text.shorten(context, max_chars)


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

    max_files, max_chars = read_limits(config)
    kb_dir = root / "knowledge"
    shown, further = select_files(kb_dir, matched, max_files)
    if not (shown or further):
        return 0

    prompt_hash = hashlib.sha256(prompt.encode("utf-8", "replace")).hexdigest()[:16]
    if common.claim_event(event.get("session_id"), "UserPromptSubmit", prompt_hash):
        common.emit_context("UserPromptSubmit", build_context(kb_dir, shown, further, max_chars))
    return 0


if __name__ == "__main__":
    sys.exit(main())
