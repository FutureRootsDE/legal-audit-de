#!/usr/bin/env python3
"""
legal-audit-de Status-Report.

Zeigt:
  - KB-Dateienzahl + Aktualitaets-Status: massgeblich ist allein verifiziert-am. Veraltet ist eine Datei,
    deren verifiziert-am aelter als 90 Tage ist, fehlt oder unbrauchbar ist (ungueltig, in der Zukunft)
  - Dateien mit teilverifiziert-am: zusaetzlich ausgewiesen, ohne Einfluss auf den Aktualitaets-Status
  - Anzahl <<VERIFIKATION AUSSTEHEND>> / <<UNVERIFIZIERT>>-Platzhalter
  - Audit-Historie aus dem Schatten-Archiv (Pfad: scripts/legal_paths.py)
  - Hook-Check: Skript vorhanden und in plugin.json oder .claude/settings.json registriert

Flags:
  --verbose    detaillierte Listen pro Datei
  --json       nur JSON (fuer Skripte)
"""
import argparse
import json
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal_paths import NAVIGATION_FILES, ArchiveUnavailable, audits_dir, plugin_root  # noqa: E402
from placeholder_check import EXACT_RE, find_deviant  # noqa: E402

STALE_DAYS = 90  # stale from day 91 on, like kb-freshness.py
VERY_STALE_DAYS = 180


ROOT = plugin_root()
KB = ROOT / "knowledge"
AGENTS = ROOT / ".claude" / "agents"
HOOK_CONFIGS = (".claude-plugin/plugin.json", ".claude/settings.json")
PRO_MODE_FILENAME = "pro-mode.json"
FALLBACK_PRO_MODE_FILENAME = "legal-audit-de-pro-mode.json"


def kb_categories(kb: Path = KB) -> dict[str, list[Path]]:
    cats = {}
    for sub in ["gesetze", "themen", "urteile", "behoerden", "checklisten", "anwaelte-tools", "en"]:
        d = kb / sub
        cats[sub] = sorted(d.glob("*.md")) if d.exists() else []
    index = kb / "INDEX.md"
    cats["_index"] = [index] if index.exists() else []
    return cats


FRONTMATTER_RE = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)
DATE_FIELD_RE = re.compile(r"(aktualisiert|verifiziert-am|teilverifiziert-am):(.*)")
MAX_FIELD_LINE = 500  # longer frontmatter lines are no date fields (bounds the work per line)
PLACEHOLDER_RE = EXACT_RE


def parse_date(value: str) -> date | None:
    """ISO date of a frontmatter value; quotes around it are tolerated, anything else is not a date."""
    cleaned = re.sub(r"\s+#.*$", "", value).strip().strip("\"'")
    try:
        return datetime.strptime(cleaned, "%Y-%m-%d").date()
    except ValueError:
        return None


def age_days(aktualisiert_str: str, today: date) -> int:
    parsed = parse_date(aktualisiert_str)
    return (today - parsed).days if parsed else -1


def frontmatter_fields(text: str) -> dict[str, str]:
    """Date fields of the YAML frontmatter (empty dict without frontmatter); only the first block counts."""
    block = FRONTMATTER_RE.match(text)
    if not block:
        return {}
    fields: dict[str, str] = {}
    for line in block.group(1).split("\n"):
        line = line.rstrip("\r")
        match = DATE_FIELD_RE.match(line) if len(line) <= MAX_FIELD_LINE else None
        if match:
            fields[match.group(1)] = match.group(2).strip(" \t")
    return fields


def freshness_state(fields: dict[str, str], today: date) -> tuple[str, int]:
    """State and verification age (-1 without one): only verifiziert-am decides.

    Neither aktualisiert (last edit) nor teilverifiziert-am (partial check) can replace a full
    verification. Without date fields the state is "no_frontmatter", without a verifiziert-am value
    "unverified", with an unusable one (no date or in the future) "invalid_date".
    """
    if not fields:
        return "no_frontmatter", -1
    raw = fields.get("verifiziert-am", "")
    if not raw:
        return "unverified", -1
    verified = parse_date(raw)
    if verified is None or verified > today:
        return "invalid_date", -1
    age = (today - verified).days
    if age <= STALE_DAYS:
        return "fresh", age
    return ("stale" if age < VERY_STALE_DAYS else "very_stale"), age


def scan_file(path: Path, today: date, root: Path = ROOT) -> dict:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return {"path": str(path), "error": "read-fail", "state": "no_frontmatter"}

    fields = frontmatter_fields(text)
    aktual = fields.get("aktualisiert") or None
    state, verification_age = freshness_state(fields, today)
    placeholders = [m.group(1) for m in PLACEHOLDER_RE.finditer(text)]

    return {
        "path": str(path.relative_to(root)).replace("\\", "/"),
        "aktualisiert": aktual,
        "age_days": age_days(aktual, today) if aktual else -1,
        "verifiziert_am": fields.get("verifiziert-am") or None,
        "teilverifiziert_am": fields.get("teilverifiziert-am") or None,
        "verification_age_days": verification_age,
        "state": state,
        "placeholders": len(placeholders),
        "placeholder_types": {
            "verifikation_ausstehend": sum(1 for p in placeholders if "VERIFIKATION" in p.upper()),
            "unverifiziert": sum(1 for p in placeholders if "UNVERIFIZIERT" in p.upper()),
        },
        "deviant_placeholders": [d._asdict() for d in find_deviant(text)],
    }


def _archive() -> tuple[Path | None, str]:
    """Archive folder and the text shown for it; without a home directory only the reason."""
    try:
        path = audits_dir()
    except ArchiveUnavailable as error:
        return None, str(error)
    return path, str(path)


def audit_history(archive: Path | None) -> list[dict]:
    if archive is None or not archive.exists():
        return []
    history = []
    for entry in sorted(archive.iterdir()):
        if entry.is_dir():
            meta = entry / "META.json"
            shown = entry.relative_to(ROOT) if entry.is_relative_to(ROOT) else entry
            info = {"name": entry.name, "path": str(shown).replace("\\", "/")}
            if meta.exists():
                try:
                    info["meta"] = json.loads(meta.read_text(encoding="utf-8"))
                except Exception:
                    info["meta"] = None
            history.append(info)
    return history


def _registered_commands(config: Path, event: str) -> list[str]:
    """Hook commands (with args) that a plugin manifest or settings file registers for the event."""
    try:
        matchers = json.loads(config.read_text(encoding="utf-8"))["hooks"][event]
        return [" ".join([hook.get("command", ""), *hook.get("args", [])])
                for matcher in matchers for hook in matcher["hooks"]]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []  # missing, unreadable or without hooks for this event: not registered


def hook_status(root: Path = ROOT) -> dict:
    """A hook is ok when its script has content and a config file registers it for its event.

    Registered in the manifest it runs in the installed plugin, in the settings file when the
    repository itself is opened as project. This does not execute the hooks.
    """
    hooks_dir = root / ".claude" / "hooks"
    status = {}
    for hook_name, script in [
        ("SessionStart", "session_start.py"),
        ("UserPromptSubmit", "prompt_submit.py"),
        ("PostToolUse", "post_write.py"),
    ]:
        p = hooks_dir / script
        size = p.stat().st_size if p.is_file() else 0
        registered_in = [
            rel for rel in HOOK_CONFIGS
            if any(f".claude/hooks/{script}" in command.replace("\\", "/")
                   for command in _registered_commands(root / rel, hook_name))
        ]
        status[hook_name] = {
            "script": script,
            "exists": p.exists(),
            "size": size,
            "registered_in": registered_in,
            "ok": size > 0 and bool(registered_in),
        }
    triggers = hooks_dir / "triggers.json"
    if triggers.exists():
        try:
            cfg = json.loads(triggers.read_text(encoding="utf-8"))
            status["trigger_patterns"] = len(cfg.get("triggers", []))
        except Exception:
            status["trigger_patterns"] = -1
    return status


def _home() -> Path | None:
    try:
        return Path.home()
    except RuntimeError:  # no home directory: only the explicit locations are left
        return None


def _pro_mode_candidates() -> list[Path]:
    home = _home()
    candidates: list[Path] = []
    plugin_data = os.environ.get("CLAUDE_PLUGIN_DATA")
    if plugin_data:
        candidates.append(Path(plugin_data) / PRO_MODE_FILENAME)
    for variable, folder in (("", ".claude"), ("CODEX_HOME", ".codex"), ("COPILOT_HOME", ".copilot")):
        base = os.environ.get(variable) or (home and home / folder)
        if base:
            candidates.append(Path(base) / FALLBACK_PRO_MODE_FILENAME)
    return candidates


def pro_mode_status() -> dict:
    enabled = False
    marker: dict | None = None
    marker_path: str | None = None
    for path in _pro_mode_candidates():
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and data.get("enabled") is True:
            enabled = True
            marker = data
            marker_path = str(path)
            break

    pro_variants_expected = ["legal-auditor-pro", "legal-researcher-pro", "legal-text-writer-pro"]
    pro_variants_present = [
        name for name in pro_variants_expected if (AGENTS / f"{name}.md").is_file()
    ]

    return {
        "enabled": enabled,
        "marker_path": marker_path,
        "set_at": (marker or {}).get("set_at"),
        "version": (marker or {}).get("version"),
        "variants_expected": pro_variants_expected,
        "variants_present": pro_variants_present,
        "variants_complete": pro_variants_present == pro_variants_expected,
    }


def _scan_all(cats: dict[str, list[Path]], today: date, root: Path) -> list[dict]:
    return [scan_file(path, today, root) for sub_files in cats.values() for path in sub_files]


def _in_state(files: list[dict], name: str) -> list[dict]:
    return [f for f in files if f.get("state") == name]


def _is_partial(entry: dict) -> bool:
    return bool(entry.get("teilverifiziert_am"))


def _stale_files(files: list[dict]) -> list[dict]:
    """Everything without a fresh verification; navigation files are no articles and never due."""
    navigation = {f"knowledge/{rel}" for rel in NAVIGATION_FILES}
    return [f for f in files if f.get("state") != "fresh" and f["path"] not in navigation]


def _kb_section(cats: dict[str, list[Path]], files: list[dict]) -> dict:
    return {
        "total": sum(len(v) for v in cats.values()),
        "by_category": {k: len(v) for k, v in cats.items()},
        "aktualitaet": {
            "fresh_under_90d": len(_in_state(files, "fresh")),
            "stale_90_to_180d": len(_in_state(files, "stale")),
            "very_stale_over_180d": len(_in_state(files, "very_stale")),
            "no_frontmatter": len(_in_state(files, "no_frontmatter")),
            "teilverifiziert": len([f for f in files if _is_partial(f)]),
            "invalid_date": len(_in_state(files, "invalid_date")),
            "unverified": len(_in_state(files, "unverified")),
            "stale_total": len(_stale_files(files)),
            "basis": "verifiziert-am; teilverifiziert zaehlt zusaetzlich (Ueberschneidung mit den anderen Werten)",
        },
    }


def _placeholder_section(files: list[dict]) -> dict:
    with_deviant = [f for f in files if f.get("deviant_placeholders")]
    return {
        "deviant": {
            "total": sum(len(f["deviant_placeholders"]) for f in with_deviant),
            "affected_files": len(with_deviant),
        },
        "total": sum(f.get("placeholders", 0) for f in files),
        "affected_files": len([f for f in files if f.get("placeholders", 0) > 0]),
        "by_type": {
            "verifikation_ausstehend": sum(f["placeholder_types"]["verifikation_ausstehend"] for f in files),
            "unverifiziert": sum(f["placeholder_types"]["unverifiziert"] for f in files),
        },
    }


def _add_verbose(report: dict, files: list[dict]) -> None:
    with_deviant = [f for f in files if f.get("deviant_placeholders")]
    report["kb"]["stale_files"] = [{"path": f["path"], "age_days": f["verification_age_days"]} for f in _stale_files(files)]
    report["kb"]["teilverifiziert_files"] = [
        {"path": f["path"], "teilverifiziert_am": f["teilverifiziert_am"]} for f in files if _is_partial(f)]
    report["placeholders"]["deviant_files"] = [
        {"path": f["path"], "findings": f["deviant_placeholders"]} for f in with_deviant]
    report["placeholders"]["files"] = [
        {"path": f["path"], "count": f["placeholders"]} for f in files if f.get("placeholders", 0) > 0]
    report["kb"]["no_frontmatter_files"] = [f["path"] for f in _in_state(files, "no_frontmatter")]
    report["kb"]["invalid_date_files"] = [
        {"path": f["path"], "verifiziert_am": f["verifiziert_am"], "aktualisiert": f["aktualisiert"]}
        for f in _in_state(files, "invalid_date")]


def build_report(verbose: bool, today: date | None = None, root: Path = ROOT) -> dict:
    today = today or date.today()
    cats = kb_categories(root / "knowledge")
    files = _scan_all(cats, today, root)
    archive, archive_text = _archive()
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "project_dir": str(ROOT),
        "kb": _kb_section(cats, files),
        "placeholders": _placeholder_section(files),
        "audits": audit_history(archive),
        "audits_dir": archive_text,
        "hooks": hook_status(),
        "pro_mode": pro_mode_status(),
    }
    if verbose:
        _add_verbose(report, files)
    return report


def _kb_lines(kb: dict) -> list[str]:
    lines = [
        "Knowledge Base:",
        f"  Gesamt: {kb['total']} Dateien",
        f"  Kategorien: " + ", ".join(f"{k}={v}" for k, v in kb['by_category'].items()),
        f"  Aktualitaet:",
        "    (Alter der vollstaendigen Verifikation: verifiziert-am)",
        f"    - Aktuell (bis 90 Tage):  {kb['aktualitaet']['fresh_under_90d']}",
        f"    - Stale (91-179 Tage):    {kb['aktualitaet']['stale_90_to_180d']}",
        f"    - Sehr Stale (ab 180):    {kb['aktualitaet']['very_stale_over_180d']}",
        f"    - Ohne verifiziert-am:    {kb['aktualitaet']['unverified']}",
        f"    - Ohne Frontmatter:       {kb['aktualitaet']['no_frontmatter']}",
    ]
    if kb["aktualitaet"].get("invalid_date", 0):
        lines.append(f"    - Ungueltiges Datum:      {kb['aktualitaet']['invalid_date']}")
    lines += [
        f"  Veraltet insgesamt:         {kb['aktualitaet']['stale_total']}",
        f"  Zusaetzlich teilverifiziert: {kb['aktualitaet']['teilverifiziert']} (in den Werten oben enthalten)",
    ]
    return lines


def _placeholder_lines(ph: dict) -> list[str]:
    lines = [
        "Platzhalter (zu recherchieren):",
        f"  VERIFIKATION AUSSTEHEND: {ph['by_type']['verifikation_ausstehend']}",
        f"  UNVERIFIZIERT:           {ph['by_type']['unverifiziert']}",
        f"  Gesamt:                  {ph['total']}",
        f"  Betroffene Dateien:      {ph['affected_files']}",
    ]
    if ph["deviant"]["total"] > 0:
        lines.append(f"  WARNUNG: {ph['deviant']['total']} abweichende Platzhalter-Formen in "
                     f"{ph['deviant']['affected_files']} Dateien (python scripts/find-placeholders.py zeigt sie)")
    if ph["total"] > 0:
        lines.append(f"  Empfehlung: /legal-update --fix-pending")
    return lines


def _audit_lines(audits: list[dict], archive: str) -> list[str]:
    lines = ["", "Audit-Historie:", f"  Archiv: {archive}"]
    if not audits:
        return lines + ["  Keine Audits durchgefuehrt (noch)."]
    lines.append(f"  Gesamt: {len(audits)} Audits")
    for a in audits[-3:]:
        meta = a.get("meta") or {}
        ts = meta.get("audit_timestamp", "?")
        sev = meta.get("severity_count", {})
        sev_str = " ".join(f"{k}:{v}" for k, v in sev.items()) if sev else ""
        lines.append(f"  - {a['name']} @ {ts} {sev_str}")
    return lines


def _hook_verdict(info: dict) -> str:
    if info["ok"]:
        return f"OK, registriert in {', '.join(info['registered_in'])}"
    if not info["exists"]:
        return "FEHLT"
    return "LEER" if not info["size"] else "NICHT REGISTRIERT"


def _hook_lines(hooks: dict) -> list[str]:
    lines = ["", "Hook-Status:"]
    for hook, info in hooks.items():
        if hook == "trigger_patterns":
            lines.append(f"  Trigger-Patterns: {info}")
        else:
            lines.append(f"  {hook}: {_hook_verdict(info)} ({info['script']})")
    return lines


def _pro_mode_lines(pm: dict) -> list[str]:
    lines = ["", "Pro-Mode:", f"  Status:           {'AKTIV' if pm['enabled'] else 'deaktiviert'}"]
    if pm["enabled"]:
        lines.append(f"  Marker:           {pm['marker_path']}")
        lines.append(f"  Gesetzt:          {pm.get('set_at') or '?'}")
    variants = f"{len(pm['variants_present'])}/{len(pm['variants_expected'])}"
    lines.append(f"  Agent-Varianten:  {variants} ({'OK' if pm['variants_complete'] else 'INKOMPLETT'})")
    if not pm["variants_complete"]:
        missing = [n for n in pm["variants_expected"] if n not in pm["variants_present"]]
        lines.append(f"    fehlt: {', '.join(missing)}. Plugin neu installieren, im Repo: python scripts/sync-pro-variants.py --apply")
    return lines


def _action_lines(report: dict) -> list[str]:
    kb, ph = report["kb"], report["placeholders"]
    lines = ["", "Empfohlene Aktionen:"]
    if ph["total"] > 10:
        lines.append("  - /legal-update --fix-pending  (Platzhalter aufloesen)")
    if kb["aktualitaet"]["stale_total"] > 0:
        lines.append("  - /legal-update --stale-only   (veraltete KB-Dateien)")
    if kb["aktualitaet"]["teilverifiziert"] > 0:
        lines.append("  - /legal-update <slug>         (teilverifizierte Dateien vollstaendig verifizieren)")
    if kb["aktualitaet"].get("invalid_date", 0):
        lines.append("  - Datum im Frontmatter korrigieren  (ungueltig oder in der Zukunft, siehe --verbose)")
    if not report["audits"]:
        lines.append("  - /legal-audit <pfad>  (ersten Audit durchfuehren)")
    return lines


def render_text(report: dict) -> str:
    lines = ["=== legal-audit-de Status ===", f"Generiert: {report['generated_at']}",
             f"Pfad: {report['project_dir']}", ""]
    lines += _kb_lines(report["kb"]) + [""] + _placeholder_lines(report["placeholders"])
    lines += _audit_lines(report["audits"], report["audits_dir"]) + _hook_lines(report["hooks"])
    lines += _pro_mode_lines(report["pro_mode"]) + _action_lines(report)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verbose", action="store_true", help="Detaillierte Listen pro Datei")
    parser.add_argument("--json", action="store_true", help="Nur JSON-Output")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    report = build_report(verbose=args.verbose)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_text(report))
        if args.verbose:
            print("\n--- Verbose-Details ---")
            if report["kb"].get("stale_files"):
                print("\nStale-Dateien:")
                for f in report["kb"]["stale_files"]:
                    age = f"{f['age_days']} Tage alt" if f["age_days"] >= 0 else "keine gueltige Verifikation"
                    print(f"  {f['path']} ({age})")
            if report["kb"].get("teilverifiziert_files"):
                print("\nTeilverifizierte Dateien:")
                for f in report["kb"]["teilverifiziert_files"]:
                    print(f"  {f['path']} (teilverifiziert-am {f['teilverifiziert_am']})")
            for f in report["placeholders"].get("deviant_files", []):
                for d in f["findings"]:
                    print(f"  WARNUNG {f['path']}:{d['line']}: {d['reason']}: {d['snippet']}")
            if report["placeholders"].get("files"):
                print("\nDateien mit Platzhaltern:")
                for f in report["placeholders"]["files"]:
                    print(f"  {f['path']}: {f['count']} Platzhalter")
            if report["kb"].get("invalid_date_files"):
                print("\nDateien mit ungueltigem Datum im Frontmatter:")
                for f in report["kb"]["invalid_date_files"]:
                    print(f"  {f['path']} (verifiziert-am {f['verifiziert_am']}, aktualisiert {f['aktualisiert']})")
            if report["kb"].get("no_frontmatter_files"):
                print("\nDateien ohne aktualisiert:-Frontmatter:")
                for p in report["kb"]["no_frontmatter_files"]:
                    print(f"  {p}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
