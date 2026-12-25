#!/usr/bin/env python3
"""
Generator fuer die Pro-Mode-Agent-Varianten.

Quelle:
  .claude/agents/legal-auditor.md
  .claude/agents/legal-researcher.md
  .claude/agents/legal-text-writer.md
  (alle mit dem Modell-Alias `model: opus`)

Ziel:
  .claude/agents/legal-auditor-pro.md
  .claude/agents/legal-researcher-pro.md
  .claude/agents/legal-text-writer-pro.md
  (gleiches Modell, plus Pro-Mode-Protokoll als Body-Praefix)

Der Generator pflegt damit den Prompt-Body an einer Stelle (Default-Variante);
die Pro-Variante ist deterministisch ableitbar.

Modi:
  --check   Pruefen, ob Pro-Varianten aktuell sind. Exit 1 bei Drift.
  --apply   Pro-Varianten schreiben/aktualisieren.
  --verbose Detail-Output

Ausfuehrung:
  python scripts/sync-pro-variants.py --check
  python scripts/sync-pro-variants.py --apply

Wartungsskript fuer das Repo: in einem installierten Plugin sind die Varianten schon enthalten.
"""
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal_paths import plugin_root  # noqa: E402

ROOT = plugin_root()
AGENTS_DIR = ROOT / ".claude" / "agents"

SOURCE_NAMES = ["legal-auditor", "legal-researcher", "legal-text-writer"]

PRO_PROTOCOL_BLOCK = """<!-- AUTO-GENERATED from {source}. Do not edit manually. Re-run: python scripts/sync-pro-variants.py --apply -->

> **Pro-Mode-Protokoll (sparsamer Kontext, Ziel hoechstens ~200 K Tokens)**
>
> Du laeufst in der Pro-Variante des Agents, weil der User den Pro-Mode aktiviert
> hat (kleineres Kontextfenster oder knappes Nutzungskontingent). Halte daher dein
> Kontextfenster aktiv schlank:
>
> - Lade **keine** kompletten Gesetzestexte vorsorglich. Nutze `knowledge/INDEX.md`
>   plus die Regex-Trigger aus `.claude/hooks/triggers.json`, um nur die KB-Chunks
>   zu ziehen, die fuer das konkrete Thema relevant sind.
> - Halte Code-Snippets aus der Audit-Codebase moeglichst kurz. Zitiere nur die
>   konkreten Zeilen, die ein Finding belegen.
> - Bei Codebases > ~150 KB Quellcode schreibe in den Audit-Output, welche Verzeichnisse du
>   geprueft hast und welche nicht, und empfiehl getrennte Laeufe je Teilverzeichnis.
> - Wenn ein Pass nicht in den Kontext passt, **brich nicht ab** — fasse die
>   Teil-Ergebnisse zusammen und lasse den Orchestrator entscheiden, ob ein
>   chunked Re-Run noetig ist.
>
> Das uebrige Audit-/Recherche-/Schreib-Protokoll ist identisch zur Default-Variante.

---
"""


def parse_frontmatter(text: str) -> tuple[dict, str]:
    # Normalise CRLF -> LF so the parser works identically on Windows
    # (git core.autocrlf=true or editors may produce CRLF line endings)
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError("source file must start with '---' YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("frontmatter terminator '---' not found")
    fm_block = text[4:end]
    body = text[end + 5 :]
    fm: dict = {}
    for line in fm_block.splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, _, value = line.partition(":")
        fm[key.strip()] = value.strip()
    return fm, body


def render_pro_variant(source_name: str, fm: dict, body: str) -> str:
    pro_fm = dict(fm)
    pro_fm["name"] = f"{source_name}-pro"
    desc = pro_fm.get("description", "")
    if "[Pro-Mode]" not in desc:
        pro_fm["description"] = f"[Pro-Mode] {desc}".strip()
    fm_lines = ["---"]
    for key in ("name", "description", "tools", "model"):
        if key in pro_fm:
            value = pro_fm[key]
            # Quote the description: it starts with "[Pro-Mode]", which YAML
            # would otherwise parse as a flow sequence (invalid frontmatter).
            fm_lines.append(f"{key}: {json.dumps(value, ensure_ascii=False) if key == 'description' else value}")
    for key, value in pro_fm.items():
        if key in ("name", "description", "tools", "model"):
            continue
        fm_lines.append(f"{key}: {value}")
    fm_lines.append("---")
    protocol = PRO_PROTOCOL_BLOCK.format(source=f".claude/agents/{source_name}.md")
    return "\n".join(fm_lines) + "\n\n" + protocol + body.lstrip("\n")


def expected_pro_content(source_name: str) -> str:
    source = AGENTS_DIR / f"{source_name}.md"
    if not source.is_file():
        raise FileNotFoundError(f"missing source: {source}")
    text = source.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    return render_pro_variant(source_name, fm, body)


def cmd_check(verbose: bool) -> int:
    drift = []
    for name in SOURCE_NAMES:
        target = AGENTS_DIR / f"{name}-pro.md"
        try:
            expected = expected_pro_content(name)
        except Exception as exc:
            print(f"FEHLER: konnte Quelle fuer {name} nicht lesen: {exc}", file=sys.stderr)
            return 1
        if not target.is_file():
            drift.append((name, "missing"))
            continue
        actual = target.read_text(encoding="utf-8")
        if actual != expected:
            drift.append((name, "out-of-date"))
        elif verbose:
            print(f"  OK   {target.relative_to(ROOT)}")
    if drift:
        for name, reason in drift:
            print(f"DRIFT: {AGENTS_DIR / (name + '-pro.md')}: {reason}", file=sys.stderr)
        print("\nRun: python scripts/sync-pro-variants.py --apply", file=sys.stderr)
        return 1
    print(f"OK ({len(SOURCE_NAMES)} Pro-Varianten aktuell)")
    return 0


def atomic_write_text(path: Path, content: str) -> None:
    """Write content atomically via tempfile + os.replace.

    Placing the temp file in the same directory as the target guarantees
    they are on the same filesystem, so os.replace() never performs a
    cross-device move.  A failed write leaves the target untouched.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=path.parent, prefix=".tmp-sync-pro-", suffix=".md"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(content)
        os.replace(tmp_path, path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def cmd_apply(verbose: bool) -> int:
    AGENTS_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for name in SOURCE_NAMES:
        target = AGENTS_DIR / f"{name}-pro.md"
        expected = expected_pro_content(name)
        if target.is_file() and target.read_text(encoding="utf-8") == expected:
            if verbose:
                print(f"  SKIP  {target.relative_to(ROOT)} (unchanged)")
            continue
        atomic_write_text(target, expected)
        written += 1
        print(f"  WROTE {target.relative_to(ROOT)}")
    print(f"Done ({written}/{len(SOURCE_NAMES)} Pro-Varianten aktualisiert)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="Pruefen, exit 1 bei Drift")
    group.add_argument("--apply", action="store_true", help="Pro-Varianten schreiben")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if args.check:
        return cmd_check(args.verbose)
    return cmd_apply(args.verbose)


if __name__ == "__main__":
    sys.exit(main())
