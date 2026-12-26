"""Shorten knowledge base texts so that hook output stays below the Claude Code cap."""
from __future__ import annotations

import re

# Claude Code replaces additionalContext above this length by a file path and a preview.
CONTEXT_CAP_CHARS = 10_000
CUT_NOTE = " [… gekürzt, vollständig in der Datei]"

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.DOTALL)
CHECKED_ON = re.compile(r"^((?:teil)?verifiziert-am):[ \t]*(\S.*)$", re.MULTILINE)
OVERVIEW_HEADING = re.compile(r"^(#{2,3})[ \t]+(?:(?:Kurz|Kategorie)[- ]?(?:Ü|Ue|ü|ue)berblick|Overview)\b.*$", re.MULTILINE)
NON_CONTENT_LINE = re.compile(r"\s*(?:>|#|-{3,}\s*$)")


def checked_on(text: str) -> str:
    """Verification dates from the front matter, or an empty string."""
    front = FRONT_MATTER.match(text)
    return ", ".join(f"{key} {value.strip()}" for key, value in CHECKED_ON.findall(front.group(1))) if front else ""


def _section_end(text: str, start: int, level: int) -> int:
    following = re.compile(rf"^#{{1,{level}}}[ \t]", re.MULTILINE).search(text, start)
    return following.start() if following else len(text)


def excerpt(text: str) -> str:
    """The overview section, otherwise the first paragraph after front matter and disclaimer."""
    heading = OVERVIEW_HEADING.search(text)
    if heading:
        section = text[heading.end():_section_end(text, heading.end(), len(heading.group(1)))].strip()
        if section:
            return section
    for block in re.split(r"\n\s*\n", FRONT_MATTER.sub("", text, count=1)):
        lines = [line for line in block.splitlines() if not NON_CONTENT_LINE.match(line)]
        if any(line.strip() for line in lines):
            return "\n".join(lines).strip()
    return ""


def shorten(text: str, limit: int) -> str:
    """At most `limit` characters, cut between words and marked as cut."""
    if len(text) <= limit:
        return text
    room = limit - len(CUT_NOTE)
    if room <= 0:
        return CUT_NOTE.strip()[:max(limit, 0)]
    head = text[:room]
    if not text[room].isspace():
        # Drop the word that the limit splits; an unbroken text leaves only the note.
        head = head[: max((m.start() for m in re.finditer(r"\s", head)), default=0)]
    return (head.rstrip() + CUT_NOTE).strip()


def fair_shares(lengths: list[int], budget: int) -> list[int]:
    """Split the budget evenly; what short texts do not need goes to the longer ones."""
    shares = [0] * len(lengths)
    remaining = max(budget, 0)
    order = sorted(range(len(lengths)), key=lengths.__getitem__)
    for position, index in enumerate(order):
        shares[index] = min(lengths[index], remaining // (len(order) - position))
        remaining -= shares[index]
    return shares


def drop_section(text: str, title: str) -> str:
    """Remove a level 2 section whose heading starts with `title`."""
    heading = re.search(rf"^## {re.escape(title)}.*$", text, re.MULTILINE)
    if not heading:
        return text
    return text[: heading.start()] + text[_section_end(text, heading.end(), 2):]
