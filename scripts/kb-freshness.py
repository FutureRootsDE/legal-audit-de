#!/usr/bin/env python3
"""Reports knowledge base files that are due for re-verification.

A file is stale if `verifiziert-am` in its frontmatter is missing, not a valid date, in the future, or older than
--max-age-days (default 90). `teilverifiziert-am` never makes a file fresh, it is only shown. knowledge/INDEX.md is
the table of contents without frontmatter and is skipped. knowledge/en/SUMMARY.md is counted but never stale, it only
helps to find articles. Open verification markers are counted like in
find-placeholders.py.

Usage: python scripts/kb-freshness.py [--format markdown|json] [--max-age-days N] [--fail-on-stale]
Exit codes: 0 ok, 1 stale files with --fail-on-stale, 2 knowledge base missing or empty.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal_paths import NAVIGATION_FILES, plugin_root  # noqa: E402
from placeholder_check import EXACT_RE, find_deviant  # noqa: E402

# Deliberately not CLAUDE_PROJECT_DIR: the report is about the KB that ships with this script.
KB = plugin_root() / "knowledge"
DEFAULT_MAX_AGE_DAYS = 90
SKIPPED = frozenset({"INDEX.md"})
FRONTMATTER_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.DOTALL)
FIELD_RE = re.compile(r"^(verifiziert-am|teilverifiziert-am):[ \t]*(.*?)[ \t]*$", re.MULTILINE)


def date_fields(text: str) -> dict[str, str]:
    """verifiziert-am and teilverifiziert-am of the frontmatter as written (quotes removed)."""
    block = FRONTMATTER_RE.match(text)
    if not block:
        return {}
    return {name: value.strip("\"'") for name, value in FIELD_RE.findall(block.group(1))}


def stale_reason(value: str | None, today: date, max_age_days: int) -> tuple[int | None, str | None]:
    """(age in days, reason); the reason is None for a fresh file."""
    if not value:
        return None, "verifiziert-am fehlt"
    try:
        verified = datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None, "verifiziert-am ist kein gültiges Datum"
    age = (today - verified).days
    if age < 0:
        return age, "verifiziert-am liegt in der Zukunft"
    return age, f"älter als {max_age_days} Tage" if age > max_age_days else None


def scan(kb: Path, today: date, max_age_days: int) -> list[dict]:
    """One entry per KB file, sorted by path. An unreadable file raises: it must not look fresh."""
    entries = []
    for path in sorted(kb.rglob("*.md")):
        rel = path.relative_to(kb).as_posix()
        if rel in SKIPPED:
            continue
        text = path.read_text(encoding="utf-8")
        fields = date_fields(text)
        age, reason = stale_reason(fields.get("verifiziert-am"), today, max_age_days)
        if rel in NAVIGATION_FILES:
            reason = None
        entries.append({
            "file": f"knowledge/{rel}",
            "verifiziert_am": fields.get("verifiziert-am") or None,
            "teilverifiziert_am": fields.get("teilverifiziert-am") or None,
            "age_days": age,
            "stale": reason is not None,
            "reason": reason,
            "open_markers": len(EXACT_RE.findall(text)),
            "deviant_markers": len(find_deviant(text)),
        })
    return entries


def build_report(entries: list[dict], today: date, max_age_days: int) -> dict:
    return {
        "date": today.isoformat(),
        "max_age_days": max_age_days,
        "summary": {
            "files": len(entries),
            "stale": sum(e["stale"] for e in entries),
            "partially_verified": sum(e["teilverifiziert_am"] is not None for e in entries),
            "open_markers": sum(e["open_markers"] for e in entries),
            "files_with_open_markers": sum(e["open_markers"] > 0 for e in entries),
            "deviant_markers": sum(e["deviant_markers"] for e in entries),
        },
        "files": entries,
    }


def _cell(value: object) -> str:
    return "" if value is None else str(value).replace("|", "\\|")


def to_markdown(report: dict) -> str:
    """German report, also used as issue body."""
    summary = report["summary"]
    stale = sorted((e for e in report["files"] if e["stale"]),
                   key=lambda e: (e["verifiziert_am"] or "", e["file"]))
    marked = sorted((e for e in report["files"] if e["open_markers"]), key=lambda e: (-e["open_markers"], e["file"]))
    lines = [
        "# KB-Aktualität",
        "",
        f"Stand: {report['date']}. Grenze: {report['max_age_days']} Tage seit `verifiziert-am`.",
        "",
        f"- Geprüfte Dateien: {summary['files']}",
        f"- Veraltet: {summary['stale']}",
        f"- Mit `teilverifiziert-am` (nur zur Information): {summary['partially_verified']}",
        f"- Offene Verifikationsmarker: {summary['open_markers']} in {summary['files_with_open_markers']} Dateien",
        f"- Abweichend geschriebene Marker: {summary['deviant_markers']}",
        "",
        "## Veraltete Dateien",
        "",
    ]
    if stale:
        lines += ["| Datei | verifiziert-am | Alter (Tage) | teilverifiziert-am | Grund |", "|---|---|---|---|---|"]
        lines += [f"| {_cell(e['file'])} | {_cell(e['verifiziert_am'])} | {_cell(e['age_days'])} | "
                  f"{_cell(e['teilverifiziert_am'])} | {_cell(e['reason'])} |" for e in stale]
        lines += ["", "Nächster Schritt: `/legal-update --stale-only` ausführen."]
    else:
        lines.append("Keine.")
    lines += ["", "## Offene Verifikationsmarker", ""]
    if marked:
        lines += ["| Datei | Marker |", "|---|---|"]
        lines += [f"| {_cell(e['file'])} | {e['open_markers']} |" for e in marked]
    else:
        lines.append("Keine.")
    return "\n".join(lines) + "\n"


def _non_negative(value: str) -> int:
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("muss 0 oder größer sein")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Meldet KB-Dateien, deren Verifikation fällig ist.")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--max-age-days", type=_non_negative, default=DEFAULT_MAX_AGE_DAYS)
    parser.add_argument("--fail-on-stale", action="store_true", help="Exit-Code 1, wenn Dateien veraltet sind")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    today = datetime.now(timezone.utc).date()
    entries = scan(KB, today, args.max_age_days)
    if not entries:
        print(f"FEHLER: keine KB-Dateien gefunden in {KB}", file=sys.stderr)
        return 2
    report = build_report(entries, today, args.max_age_days)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(report), end="")
    return 1 if args.fail_on_stale and report["summary"]["stale"] else 0


if __name__ == "__main__":
    sys.exit(main())
