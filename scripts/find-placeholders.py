#!/usr/bin/env python3
"""
Findet alle <<VERIFIKATION AUSSTEHEND>> / <<UNVERIFIZIERT>>-Platzhalter in knowledge/
und gibt sie als strukturierte Liste aus (fuer /legal-update --fix-pending).

Output-Format (JSON):
[
  {
    "file": "knowledge/themen/preisangaben.md",
    "line": 47,
    "context": "OLG Hamburg 3 U 37/22 <<VERIFIKATION AUSSTEHEND>> Streichpreis-Urteil",
    "placeholder_type": "VERIFIKATION AUSSTEHEND"
  },
  ...
]

Abweichende oder defekte Marker (Zusatztext, einfaches > am Ende, ueber zwei Zeilen, nicht geschlossen) erscheinen
als WARNUNG auf stderr; Marker in Backticks (Aenderungsvermerke) loesen keine Warnung aus.

Exit-Codes:
  0  alle KB-Dateien gelesen (auch mit gefundenen Markern oder Warnungen)
  1  mindestens eine KB-Datei nicht lesbar: Meldung auf stderr, die Liste ist unvollstaendig
  2  knowledge/ fehlt oder enthaelt keine .md-Datei (keine Ausgabe auf stdout)
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from placeholder_check import EXACT_RE, find_deviant  # noqa: E402


EXIT_UNREADABLE = 1
EXIT_NO_KB = 2


def _plugin_root() -> Path:
    """Root of the plugin that holds knowledge/ (never CLAUDE_PROJECT_DIR, that is the user's project)."""
    override = os.environ.get("LEGAL_AUDIT_PLUGIN_ROOT")  # tests and explicit override only
    return Path(override).resolve() if override else Path(__file__).resolve().parents[1]


ROOT = _plugin_root()
KB = ROOT / "knowledge"
PLACEHOLDER_RE = EXACT_RE


def read_kb() -> tuple[dict[str, str], list[str]]:
    """Texts of all KB files by relative path, plus one message per unreadable file."""
    texts: dict[str, str] = {}
    errors: list[str] = []
    for md in sorted(KB.rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        try:
            texts[rel] = md.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{rel}: nicht lesbar ({type(exc).__name__})")
    return texts, errors


def scan(texts: dict[str, str]) -> list[dict]:
    """All exact markers with their line and the neighbouring lines as context."""
    results = []
    for rel, text in texts.items():
        lines = text.split("\n")
        for i, line in enumerate(lines, start=1):
            for match in PLACEHOLDER_RE.finditer(line):
                results.append({
                    "file": rel,
                    "line": i,
                    "context": line.strip(),
                    "context_before": lines[i - 2].strip() if i > 1 else "",
                    "context_after": lines[i].strip() if i < len(lines) else "",
                    "placeholder_type": re.sub(r"\s+", " ", match.group(1).strip().upper()),
                })
    return results


def scan_deviant(texts: dict[str, str]) -> list[dict]:
    """Marker-like constructs that differ from the exact form (reported as warnings, never as errors)."""
    return [{"file": rel, **d._asdict()} for rel, text in texts.items() for d in find_deviant(text)]


def print_warnings(deviant: list[dict]) -> None:
    for d in deviant:
        print(f"WARNUNG {d['file']}:{d['line']}: abweichender Platzhalter ({d['reason']}): {d['snippet']}",
              file=sys.stderr)


def print_text(placeholders: list[dict]) -> None:
    print(f"=== {len(placeholders)} Platzhalter gesamt ===\n")
    for p in placeholders:
        print(f"{p['file']}:{p['line']} [{p['placeholder_type']}]")
        print(f"  {p['context'][:140]}")
        print()


def print_grouped(placeholders: list[dict]) -> None:
    by_file: dict[str, list[dict]] = {}
    for p in placeholders:
        by_file.setdefault(p["file"], []).append(p)
    print(f"=== {len(placeholders)} Platzhalter in {len(by_file)} Dateien ===\n")
    for fn in sorted(by_file):
        print(f"{fn}  ({len(by_file[fn])} Platzhalter)")
        for e in by_file[fn]:
            print(f"  L{e['line']} [{e['placeholder_type']}]: {e['context'][:120]}")
        print()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--group-by-file", action="store_true", help="Gruppiert Output nach Datei")
    args = parser.parse_args()

    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    texts, errors = read_kb()
    if not texts and not errors:
        print("Fehler: knowledge/ fehlt oder enthaelt keine .md-Dateien, es wurde nichts geprueft.", file=sys.stderr)
        return EXIT_NO_KB
    for message in errors:
        print(f"FEHLER {message}", file=sys.stderr)
    placeholders = scan(texts)
    print_warnings(scan_deviant(texts))

    if args.json:
        print(json.dumps(placeholders, ensure_ascii=False, indent=2))
    elif args.group_by_file:
        print_grouped(placeholders)
    else:
        print_text(placeholders)
    return EXIT_UNREADABLE if errors else 0


if __name__ == "__main__":
    sys.exit(main())
