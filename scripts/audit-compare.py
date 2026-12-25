#!/usr/bin/env python3
"""
Audit-Compare: Vergleicht zwei LegalAudit.md-Dateien (aktueller Lauf vs. letzter Lauf).

Output:
  - Neue Findings (im aktuellen, nicht im alten)
  - Behobene Findings (im alten, nicht im aktuellen)
  - Geaenderte Findings (Severity- oder Titel-Change)
  - Identische Findings (beide enthalten, unveraendert)

Usage:
  python audit-compare.py <aktuelles-LegalAudit.md> <altes-LegalAudit.md>
  python audit-compare.py --auto <projektname>
     → findet das vorherige Audit im Schatten-Archiv und vergleicht mit docs/legal-audit/LegalAudit.md
       (die Schatten-Kopie des laufenden Audits zaehlt nicht als vorheriges)
  python audit-compare.py --auto <pfad> --exclude <archivordner>
     → wie --auto, laesst aber genau diese Schatten-Kopie (Ordnername oder Pfad) des laufenden Audits aus
  python audit-compare.py --print-archive-dir
     → gibt den Ordner des Schatten-Archivs aus; Kopien heissen dort <projektname>-<JJJJMMTT-HHMMSS>
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal_paths import ArchiveUnavailable, audits_dir  # noqa: E402

# Date with optional time after "<project>-": 20261101, 2026-11-01, 20261101-101500, 2026-11-01T10-15-00Z
TIMESTAMP_RE = re.compile(
    r"(\d{4})-?(\d{2})-?(\d{2})(?:[T_-]?(\d{2})[-:]?(\d{2})(?:[-:]?(\d{2}))?(Z)?)?", re.ASCII
)

# Whole ID token as in .claude/hooks/post_write.py: F-100 is not F-1000.
FINDING_RE = re.compile(
    r"^##+ Finding (F-\d{3,}\w*):\s*(.+?)$\n"
    r"(?:\n|.)*?"
    r"\*\*Severity:\*\*\s*(CRIT|HIGH|MED|LOW)",
    re.MULTILINE,
)


def parse_findings(path: Path) -> dict[str, dict]:
    """Liest LegalAudit.md und extrahiert Findings in ein Dict {ID: {titel, severity}}."""
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8", errors="replace")
    findings = {}
    for match in FINDING_RE.finditer(text):
        fid, titel, severity = match.group(1), match.group(2).strip(), match.group(3)
        findings[fid] = {"titel": titel, "severity": severity}
    return findings


def archive_time(dirname: str, projekt: str) -> datetime | None:
    """Local time of an archive folder "<projekt>-<timestamp>", None if it belongs to another project."""
    if not dirname.startswith(projekt + "-"):
        return None
    match = TIMESTAMP_RE.fullmatch(dirname[len(projekt) + 1:])
    if not match:
        return None
    try:
        stamp = datetime(*(int(part or 0) for part in match.groups()[:6]))
        if match.group(7):
            stamp = stamp.replace(tzinfo=timezone.utc).astimezone().replace(tzinfo=None)
    except (ValueError, OverflowError, OSError):
        return None
    return stamp


def _same_content(a: Path, b: Path) -> bool:
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def _without_current_run(entries: list[tuple[datetime, Path]], current: Path) -> list[tuple[datetime, Path]]:
    """Drops the shadow copy of the running audit from entries (newest first).

    Copies stamped at or after the last write of the current audit belong to the running audit. If
    there is none, the newest entry counts as its copy when the content is identical.
    """
    written = datetime.fromtimestamp(int(current.stat().st_mtime))
    older = [entry for entry in entries if entry[0] < written]
    if len(older) == len(entries) and older and _same_content(older[0][1], current):
        return older[1:]
    return older


def find_previous_audit(projekt: str, current: Path | None = None, exclude: str | None = None) -> Path | None:
    """Sucht das letzte Audit des Projekts im Archiv, ohne die Kopie des laufenden Audits `current`.

    `exclude` names that copy (folder name or path). Without it, or if it is not in the archive,
    _without_current_run guesses the copy.
    """
    archive = audits_dir()
    if not archive.is_dir():
        return None
    entries: list[tuple[datetime, Path]] = []
    for folder in archive.iterdir():
        stamp = archive_time(folder.name, projekt)
        report = folder / "LegalAudit.md"
        if stamp is not None and report.is_file():
            entries.append((stamp, report))
    entries.sort(key=lambda entry: (entry[0], entry[1].parent.name), reverse=True)
    if exclude:
        kept = [entry for entry in entries if entry[1].parent.name != Path(exclude).name]
        if len(kept) < len(entries):
            return kept[0][1] if kept else None
        print(f"WARNUNG: --exclude passt zu keinem Audit von '{projekt}' im Archiv: {exclude}", file=sys.stderr)
    if current is not None and current.is_file():
        entries = _without_current_run(entries, current)
    return entries[0][1] if entries else None


def _id_order(fid: str) -> tuple[int, str]:
    """F-999 comes before F-1000."""
    return int(re.search(r"\d+", fid).group(0)), fid


def diff(current: dict, previous: dict) -> dict:
    cur_ids = set(current.keys())
    prev_ids = set(previous.keys())

    neu = sorted(cur_ids - prev_ids, key=_id_order)
    behoben = sorted(prev_ids - cur_ids, key=_id_order)
    gemeinsam = sorted(cur_ids & prev_ids, key=_id_order)

    geaendert = []
    identisch = []
    for fid in gemeinsam:
        if current[fid] != previous[fid]:
            geaendert.append(
                {
                    "id": fid,
                    "vorher": previous[fid],
                    "jetzt": current[fid],
                }
            )
        else:
            identisch.append(fid)

    return {
        "neu": [{"id": f, **current[f]} for f in neu],
        "behoben": [{"id": f, **previous[f]} for f in behoben],
        "geaendert": geaendert,
        "identisch": identisch,
        "summary": {
            "aktuell_gesamt": len(current),
            "vorher_gesamt": len(previous),
            "neu": len(neu),
            "behoben": len(behoben),
            "geaendert": len(geaendert),
            "identisch": len(identisch),
        },
    }


def render(result: dict, current_path: Path, previous_path: Path) -> str:
    s = result["summary"]
    lines = [
        "=== Audit-Compare ===",
        f"Aktuell:  {current_path}",
        f"Vorher:   {previous_path}",
        "",
        f"Summary: {s['aktuell_gesamt']} aktuell vs. {s['vorher_gesamt']} vorher",
        f"  Neu:        {s['neu']}",
        f"  Behoben:    {s['behoben']}",
        f"  Geaendert:  {s['geaendert']}",
        f"  Identisch:  {s['identisch']}",
        "",
    ]
    if result["neu"]:
        lines.append("--- NEUE Findings (Regression oder neu entdeckt) ---")
        for f in result["neu"]:
            lines.append(f"  [{f['severity']}] {f['id']}: {f['titel']}")
        lines.append("")
    if result["behoben"]:
        lines.append("--- BEHOBENE Findings (im vorherigen, nicht mehr da) ---")
        for f in result["behoben"]:
            lines.append(f"  [{f['severity']}] {f['id']}: {f['titel']}")
        lines.append("")
    if result["geaendert"]:
        lines.append("--- GEAENDERTE Findings (Severity oder Titel) ---")
        for f in result["geaendert"]:
            v, j = f["vorher"], f["jetzt"]
            lines.append(
                f"  {f['id']}: [{v['severity']}→{j['severity']}] "
                f"\"{v['titel']}\" → \"{j['titel']}\""
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    try:
        return run()
    except ArchiveUnavailable as error:
        print(f"FEHLER: {error}", file=sys.stderr)
        return 1


def run() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("current", nargs="?", help="Aktuelles LegalAudit.md")
    p.add_argument("previous", nargs="?", help="Altes LegalAudit.md")
    p.add_argument("--auto", metavar="PROJEKT", help="Automatisch letztes Audit im audits/-Archiv finden")
    p.add_argument("--exclude", metavar="ARCHIVORDNER",
                   help="nur mit --auto: Schatten-Kopie des laufenden Audits (Ordnername oder Pfad) auslassen")
    p.add_argument("--json", action="store_true", help="JSON-Output")
    p.add_argument("--print-archive-dir", action="store_true", help="Ordner des Schatten-Archivs ausgeben und beenden")
    args = p.parse_args()
    if args.exclude and not args.auto:
        p.error("--exclude gilt nur zusammen mit --auto")

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if args.print_archive_dir:
        print(audits_dir())
        return 0

    if args.auto:
        projekt_dir = Path(args.auto).expanduser().resolve()
        current = projekt_dir / "docs" / "legal-audit" / "LegalAudit.md"
        previous = find_previous_audit(projekt_dir.name, current, args.exclude)
        if not current.exists():
            print(f"FEHLER: Aktuelles Audit nicht gefunden: {current}", file=sys.stderr)
            return 1
        if not previous:
            print(f"HINWEIS: Kein vorheriges Audit im Archiv fuer '{projekt_dir.name}'. Nichts zu vergleichen.")
            return 0
    else:
        if not args.current or not args.previous:
            p.error("current und previous Pfade benoetigt (oder --auto <projekt>)")
        current = Path(args.current)
        previous = Path(args.previous)

    cur_findings = parse_findings(current)
    prev_findings = parse_findings(previous)
    result = diff(cur_findings, prev_findings)

    if args.json:
        print(json.dumps({"current": str(current), "previous": str(previous), "diff": result}, ensure_ascii=False, indent=2))
    else:
        print(render(result, current, previous))

    return 0


if __name__ == "__main__":
    sys.exit(main())
