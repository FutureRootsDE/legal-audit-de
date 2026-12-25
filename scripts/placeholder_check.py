"""Shared placeholder detection for find-placeholders.py and legal-status.py.

The exact marker form is `<<VERIFIKATION AUSSTEHEND>>` (or `<<UNVERIFIZIERT>>`). Broken or deviating variants
(extra text, single closing bracket, marker split over two lines, unclosed marker) are reported as warnings so
they do not go unnoticed. Markers inside code (backticks, fenced blocks) are never reported: change notes quote them.
"""
from __future__ import annotations

import re
from typing import NamedTuple

EXACT_RE = re.compile(r"<<\s*(VERIFIKATION\s+AUSSTEHEND|UNVERIFIZIERT)\s*>>", re.IGNORECASE)
_EXACT_FULL = re.compile(r"<<\s*(?:VERIFIKATION\s+AUSSTEHEND|UNVERIFIZIERT)\s*>>", re.IGNORECASE)
_KEYWORD = r"(?:VERIFIKATION|UNVERIFIZIERT)"
# A single "<" also opens links and HTML tags (<https://.../verifikation>, <a href="...">): those are no markers.
_OPEN = r"(?<!<)(?:<<|<(?!<|/|!|[a-z][a-z0-9+.-]*:|[a-z][\w-]*\s+[\w:-]+=))"
# A marker candidate: opening bracket, keyword, closing bracket within one paragraph (at most 400 characters).
_CANDIDATE = re.compile(rf"{_OPEN}[^<>]{{0,80}}?{_KEYWORD}(?:[^<>\n]|\n(?![ \t]*\n)){{0,400}}?>{{1,2}}(?!>)", re.IGNORECASE)
_OPENING = re.compile(rf"{_OPEN}\s*{_KEYWORD}[^<>\n]{{0,80}}", re.IGNORECASE)
_FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1", re.MULTILINE | re.DOTALL)
_INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)[^\n]*?(?<!`)\1(?!`)")


class Deviant(NamedTuple):
    line: int
    reason: str
    snippet: str


def _mask_code(text: str) -> str:
    """Blank out fenced blocks and inline code spans (same length, newlines kept) so quoted markers are ignored."""
    def blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))
    return _INLINE_CODE.sub(blank, _FENCE.sub(blank, text))


def _reason(candidate: str) -> str | None:
    """Why a candidate deviates from the exact form; None if it is exact on a single line."""
    if _EXACT_FULL.fullmatch(candidate):
        return "ueber mehrere Zeilen" if "\n" in candidate else None
    if not candidate.startswith("<<"):
        return "einfaches oeffnendes <"
    if not candidate.endswith(">>"):
        return "einfaches schliessendes >"
    if "\n" in candidate:
        return "ueber mehrere Zeilen"
    return "Zusatztext oder abweichende Schreibweise"


def _line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def find_deviant(text: str) -> list[Deviant]:
    """Return all marker-like constructs that differ from the exact single-line form."""
    masked = _mask_code(text)
    found: list[Deviant] = []
    closed: set[int] = set()
    for m in _CANDIDATE.finditer(masked):
        closed.add(m.start())
        reason = _reason(m.group(0))
        if reason:
            found.append(Deviant(_line_of(text, m.start()), reason, " ".join(m.group(0).split())[:120]))
    for m in (o for o in _OPENING.finditer(masked) if o.start() not in closed):
        found.append(Deviant(_line_of(text, m.start()), "nicht geschlossen", " ".join(m.group(0).split())[:120]))
    return sorted(set(found))
