"""Extraction of norm citations (§ 356a BGB, Art. 246a § 1 EGBGB, Art. 6 DSGVO) and BGBl. references.

A small token scanner instead of one giant regex: it reads paragraph numbers, the qualifiers
(Abs., Satz, Nr., lit.) and finally the law abbreviation. A group without a law abbreviation
is dropped. EU laws (DSGVO, KI-VO, ...) are only counted, never checked.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .extract import read_limited
from .text import short

MAX_LINE_CHARS = 5000
TOKEN = re.compile(
    r"(?P<para>§§?)|(?P<art>\bArt\.|\bArtikel\b)"
    r"|(?P<q>\b(?:Abs\.?|Absatz|S\.|Satz|Nrn?\.?|Nummer|lit\.|Buchst\.|Buchstabe|Alt\.|Var\.|UAbs\.|Hs\.|Halbs\.|Halbsatz)(?![A-Za-zÄÖÜäöüß]))"
    r"|(?P<ivm>\bi\.\s?V\.\s?m\.|\biVm\b)"
    r"|(?P<num>\d+[a-z]?(?![A-Za-zÄÖÜäöüß0-9]))"
    r"|(?P<ff>\bff?\.)"
    r"|(?P<conn>\bund\b|\boder\b|\bsowie\b|\bbis\b|[,/+–—-])"
    r"|(?P<word>[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9]*(?:-[A-Za-zÄÖÜäöüß0-9]+)*)"
    r"|(?P<other>\S)")
OLD_VERSION = re.compile(r"\s*(?:a\.\s?F\.|alter\s+Fassung|alte\s+Fassung)")
EU_LAWS = frozenset({"DSGVO", "DS-GVO", "KI-VO", "DSA", "DMA", "GRCh", "AEUV", "EUV", "ePrivacy-RL", "DSM-RL",
                     "NIS2-RL", "Data-Act", "AI-Act", "AI", "EMRK", "UGP-RL", "UGP-Richtlinie", "VRRL",
                     "e-Commerce-RL", "InfoSoc-RL", "RL", "VO", "EuGVVO", "UMV", "Omnibus-VO"})
# Unknown law abbreviations: one capitalised word (no hyphen) or hyphenated all-caps parts (KI-MIG);
# compounds like "Button-Loesung" or "DSGVO-Verstoss" are ordinary words.
UNKNOWN_LAW = re.compile(r"^(?:[A-ZÄÖÜ][A-Za-zÄÖÜäöüß0-9]*|[A-ZÄÖÜ]{2,}(?:-[A-ZÄÖÜ]{2,})+)$")
MEMO_FRONT = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)
FRONT_DATE = re.compile(r"^(verifiziert-am|aktualisiert):[ \t]*[\"']?([0-9]{4}-[0-9]{2}-[0-9]{2})", re.MULTILINE)
BGBL = re.compile(
    r"BGBl\.?\s*(?:(?P<teil1>I{1,2})\s+)?(?P<y1>[0-9]{4})\s+(?P<teil2>I{1,2})\s+Nr\.\s*(?P<n1>[0-9]{1,4})"
    r"|BGBl\.?\s*(?P<teil3>I{1,2})\s+Nr\.\s*(?P<n2>[0-9]{1,4})\s*/\s*(?P<y2>[0-9]{4})"
    r"|BGBl\.?\s*(?P<teil4>I{1,2})\s+(?P<y3>[0-9]{4})\s+Nr\.\s*(?P<n3>[0-9]{1,4})")
# numbered issues (Nr.) exist on recht.bund.de since the electronic Bundesgesetzblatt
MIN_BGBL_YEAR = 2023
OTHER_PARTS = (("nr", "nummer"), ("lit", "lit"), ("buchst", "lit"), ("alt", "alternative"), ("var", "alternative"),
               ("hs", "halbsatz"), ("halbs", "halbsatz"))
MAX_LISTED_PART = 20  # inside a "§§" list a larger bare number is a paragraph, not a further Absatz, Satz or Nr.


@dataclass(frozen=True)
class NormRef:
    file: str
    line: int
    law: str
    kind: str  # "§" or "Art"
    number: str  # paragraph or article number, e.g. "356a"
    art: str | None = None  # article of a paragraph below an article ("Art. 246a § 1 EGBGB")
    absaetze: tuple[str, ...] = ()  # Absatz marks as cited, e.g. ("2",) or ("2a",)
    saetze: tuple[int, ...] = ()
    old_version: bool = False
    verified_on: str | None = None
    others: tuple[str, ...] = ()  # further cited parts that are never checked: nummer, lit, halbsatz, alternative


@dataclass(frozen=True)
class BgblRef:
    file: str
    line: int
    year: int
    number: int
    part: str
    verified_on: str | None = None


@dataclass
class _Item:
    kind: str
    number: str
    art: str | None = None
    absaetze: list[str] = field(default_factory=list)
    saetze: list[int] = field(default_factory=list)
    others: list[str] = field(default_factory=list)


@dataclass
class Extraction:
    norms: list[NormRef] = field(default_factory=list)
    eu_counts: dict[str, int] = field(default_factory=dict)
    bgbl: list[BgblRef] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)


def _is_law(word: str) -> bool:
    if word in EU_LAWS:
        return True
    return bool(UNKNOWN_LAW.match(word)) and sum(c.isupper() for c in word) >= 2


def _order(number: str) -> tuple[int, str]:
    """Sort key of a paragraph number: 312j < 312k < 313."""
    digits = re.match(r"\d+", number).group(0)
    return int(digits), number[len(digits):]


class _Scanner:
    """Collects items until a law abbreviation closes the group (feed returns it), else drops the group."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.items: list[_Item] = []
        self.mode = "none"  # none | para | art | sub | qual
        self.qual = ""
        self.conn = False  # the previous token was a connector (, / + und ...)
        self.num = False  # the previous token was a number
        self.art: str | None = None  # article the current paragraphs belong to ("Art. 246a §§ 1, 2")
        self.plural = False  # the current paragraphs were introduced by "§§"
        self.group_start = 0  # index of the first item of the current "§§" list
        self.last_part: str | None = None  # last number read for the current qualifier
        self.continued = False  # that number was read as a continuation ("Abs. 2 und 3")

    def feed(self, kind: str, text: str) -> str | None:
        """Process one token; returns a law abbreviation when it closes the group."""
        law = getattr(self, f"_on_{kind}")(text)
        if kind not in ("conn", "ff"):
            self.conn = False
        if kind != "num":
            self.num = False
        return law

    def _on_para(self, text: str) -> None:
        under_article = bool(self.items) and self.items[-1].kind == "Art" and self.num and not self.conn
        if under_article:
            self.mode = "sub"
            self.plural = text == "§§"
            self.group_start = len(self.items) - 1
            return
        if self.items and self.conn:
            # "Art. 37-39, § 38 BDSG": the law belongs to the paragraphs, the bare articles are another law's
            self.items = [item for item in self.items if item.kind != "Art"]
        else:
            self.reset()
        self.mode = "para"
        self.art = None
        self.plural = text == "§§"
        self.group_start = len(self.items)
        self.continued = False

    def _on_art(self, text: str) -> None:
        if not (self.items and self.conn):
            self.reset()
        self.mode = "art"
        self.plural = False
        self.continued = False

    def _on_q(self, text: str) -> None:
        if not self.items:
            return
        label = text.lower().rstrip(".")
        if self.continued and self.num and label.startswith("abs"):
            self._promote()  # "§§ 8 Abs. 1, 3 Abs. 2": an Absatz sign follows only a paragraph number
        self.mode = "qual"
        self.last_part = None
        self.continued = False
        self.qual = "abs" if label.startswith(("abs", "uabs")) else "satz" if label in ("s", "satz") else "other"
        if self.qual == "other":
            part = next((name for prefix, name in OTHER_PARTS if label.startswith(prefix)), "sonstiges")
            if part not in self.items[-1].others:
                self.items[-1].others.append(part)

    def _on_ivm(self, text: str) -> None:
        self.reset()

    def _on_ff(self, text: str) -> None:
        return None

    def _on_conn(self, text: str) -> None:
        self.conn = bool(self.items)

    def _on_num(self, text: str) -> None:
        if self.mode == "qual":
            if self.plural and self.conn and self._starts_paragraph(text):
                self._add_paragraph(text)
            else:
                self.continued = self.plural and self.conn
                self._qualifier(text)
        elif self.mode == "sub":
            last = self.items[-1]
            self.items[-1] = _Item("§", text, last.number)
            self.art = last.number
            self.mode = "para"
        elif self.mode in ("para", "art") and not (self.num and not self.conn):
            self.items.append(_Item("Art", text) if self.mode == "art" else _Item("§", text, self.art))
        self.num = True

    def _starts_paragraph(self, text: str) -> bool:
        """Inside a "§§" list: is a bare number after a connector the next paragraph or a further Absatz/Satz/Nr.?

        Both kinds of lists normally ascend. A number is a further part only if it follows the last part,
        does not exceed the current paragraph and is small ("§§ 305 Abs. 2 und 3, 307").
        """
        if self.last_part is None:
            return True  # "Abs. 1 lit. a, 5": letters are not continued by numbers
        number = _order(text)
        return (number > _order(self.items[-1].number) or number <= _order(self.last_part)
                or number[0] > MAX_LISTED_PART)

    def _add_paragraph(self, text: str) -> None:
        self.items.append(_Item("§", text, self.art))
        self.mode = "para"
        self.continued = False

    def _promote(self) -> None:
        """Turn the last continued part number into a paragraph of its own."""
        parts = {"abs": self.items[-1].absaetze, "satz": self.items[-1].saetze}.get(self.qual)
        if parts:
            parts.pop()
        self._add_paragraph(self.last_part or "")

    def _qualifier(self, text: str) -> None:
        target = self.items[-1]
        self.last_part = text
        if self.qual == "abs":
            target.absaetze.append(text)
        elif self.qual == "satz":
            target.saetze.append(int(re.match(r"\d+", text).group(0)))

    def _on_word(self, text: str) -> str | None:
        if self.items and self.mode == "qual" and len(text) == 1 and text.islower():
            return None  # "lit. a", "Buchstabe b"
        if self.items and _is_law(text):
            if self.continued and len(self.items) - self.group_start == 1:
                self._promote()  # "§§ 8 Abs. 1, 3 UWG": the plural sign needs a second paragraph
            return text
        self.reset()
        return None

    def _on_other(self, text: str) -> None:
        self.reset()


def scan_line(line: str, rel: str, lineno: int, verified_on: str | None, out: Extraction) -> None:
    scanner = _Scanner()
    for match in TOKEN.finditer(line):
        kind = match.lastgroup or "other"
        law = scanner.feed(kind, match.group(0))
        if law is None:
            continue
        old = bool(OLD_VERSION.match(line, match.end()))
        _emit(scanner.items, law, old, rel, lineno, verified_on, out)
        scanner.reset()


def _emit(items: list[_Item], law: str, old: bool, rel: str, lineno: int, verified_on: str | None,
          out: Extraction) -> None:
    for item in items:
        if law in EU_LAWS:
            out.eu_counts[law] = out.eu_counts.get(law, 0) + 1
            continue
        out.norms.append(NormRef(rel, lineno, law, item.kind, item.number, item.art, tuple(item.absaetze),
                                 tuple(item.saetze), old, verified_on, tuple(item.others)))


def frontmatter_verified_on(text: str) -> str | None:
    """verifiziert-am of the frontmatter, else aktualisiert; quotes tolerated; None if neither is a date."""
    block = MEMO_FRONT.match(text)
    if not block:
        return None
    found = {key: value for key, value in FRONT_DATE.findall(block.group(1))}
    return found.get("verifiziert-am") or found.get("aktualisiert")


def scan_bgbl(line: str, rel: str, lineno: int, verified_on: str | None, out: Extraction) -> None:
    for match in BGBL.finditer(line):
        groups = match.groupdict()
        part = groups["teil2"] or groups["teil3"] or groups["teil4"]
        year = groups["y1"] or groups["y2"] or groups["y3"]
        number = groups["n1"] or groups["n2"] or groups["n3"]
        out.bgbl.append(BgblRef(rel, lineno, int(year), int(number), part, verified_on))


def extract_text(text: str, rel: str, out: Extraction | None = None) -> Extraction:
    """Norm citations and BGBl. references of one file."""
    out = out if out is not None else Extraction()
    verified_on = frontmatter_verified_on(text)
    for lineno, raw in enumerate(text.split("\n"), start=1):
        line = raw.rstrip("\r")
        if len(line) > MAX_LINE_CHARS:
            out.skipped.append(short(f"{rel}:{lineno}: Zeile zu lang uebersprungen", 300))
            continue
        scan_line(line, rel, lineno, verified_on, out)
        scan_bgbl(line, rel, lineno, verified_on, out)
    return out


def scan_kb_norms(kb_path: Path) -> Extraction:
    """All *.md files below the knowledge directory (symlinks and oversized files are skipped, noted)."""
    out = Extraction()
    for md in sorted(kb_path.rglob("*.md")):
        rel = md.relative_to(kb_path.parent).as_posix()
        text = read_limited(md, rel, out.skipped, base=kb_path)
        if text is not None:
            extract_text(text, rel, out)
    return out
