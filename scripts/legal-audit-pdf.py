#!/usr/bin/env python3
"""
Bundles a LegalAudit.md + all clean/*.md + SUMMARY.md into a single printable HTML
(which can be saved as PDF via Browser-Print) and, if pandoc is available, also directly to PDF.

Usage:
  python legal-audit-pdf.py <audit-directory>
      — audit-directory = path to docs/legal-audit/ oder audits/<name>/

Output:
  <audit-directory>/anwalts-briefing.html    (always)
  <audit-directory>/anwalts-briefing.pdf     (if pandoc is available)
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path


HTML_SHELL = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<title>Anwalts-Briefing — {title}</title>
<style>
  @page {{ margin: 2cm; }}
  body {{ font-family: Georgia, "Times New Roman", serif; line-height: 1.5; max-width: 750px; margin: 0 auto; padding: 2em; color: #111; }}
  h1 {{ page-break-before: always; border-bottom: 3px solid #2c5aa0; padding-bottom: 0.3em; }}
  h1:first-of-type {{ page-break-before: avoid; }}
  h2 {{ color: #2c5aa0; margin-top: 2em; }}
  h3 {{ color: #555; }}
  blockquote {{ border-left: 4px solid #c00; background: #fee; padding: 0.8em 1em; font-style: normal; }}
  code {{ background: #f4f4f4; padding: 2px 5px; border-radius: 3px; font-size: 0.9em; }}
  pre {{ background: #f4f4f4; padding: 1em; border-radius: 4px; overflow-x: auto; font-size: 0.85em; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1em 0; }}
  th, td {{ border: 1px solid #ccc; padding: 0.5em 0.8em; text-align: left; }}
  th {{ background: #f0f4fa; }}
  .meta {{ background: #f8f8f8; padding: 1em; border-radius: 4px; margin-bottom: 2em; font-size: 0.9em; }}
  .toc a {{ color: #2c5aa0; text-decoration: none; }}
  .toc a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
{content}
</body>
</html>
"""


# No scripts, no network, no forms. Inline styles are needed by the shell; images only as data: URI.
CSP = ("default-src 'none'; style-src 'unsafe-inline'; img-src data:; "
       "base-uri 'none'; form-action 'none'")

ALLOWED_TAGS = frozenset(
    "h1 h2 h3 h4 h5 h6 p br hr div span strong em b i del sup sub code pre blockquote "
    "ul ol li dl dt dd table thead tbody tfoot tr th td a img".split())
VOID_TAGS = frozenset({"br", "hr", "img"})
ALLOWED_ATTRS = frozenset({"id", "class", "title", "alt", "align", "colspan", "rowspan", "start"})
SAFE_SCHEMES = frozenset({"http", "https", "mailto"})
_SCHEME_RE = re.compile(r"([^/?#:]*):")
_DATA_IMAGE_RE = re.compile(r"data:image/(?:png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+\Z")
_ALIGN_STYLE_RE = re.compile(r"text-align:\s*(?:left|right|center);?\Z")


def safe_href(value: str) -> str | None:
    """Link target if it is http(s), mailto, a relative path or an in-page anchor; else None."""
    cleaned = re.sub(r"[\x00-\x20\x7f]+", "", value)  # browsers ignore these inside a scheme
    if cleaned.replace("\\", "/").startswith("//"):  # protocol-relative; a UNC path under file://
        return None
    scheme = _SCHEME_RE.match(cleaned)
    if scheme and scheme.group(1).lower() not in SAFE_SCHEMES:
        return None
    # The checks above ran on the strictest reading; spaces inside a path are encoded, not dropped.
    return re.sub(r"[\x00-\x1f\x7f]+", "", value).strip(" ").replace(" ", "%20")


class _Sanitizer(HTMLParser):
    """Rebuilds the HTML from an allowlist; every other tag becomes visible, escaped text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []

    def set_cdata_mode(self, *args, **kwargs) -> None:
        """Parse script/style content like normal markup, so an unclosed tag cannot swallow the rest."""

    def _attributes(self, tag: str, attrs: list[tuple[str, str | None]]) -> str:
        kept = [(name, value or "") for name, value in attrs if name in ALLOWED_ATTRS]
        for name, value in attrs:
            if tag == "a" and name == "href" and safe_href(value or "") is not None:
                kept.append((name, safe_href(value or "")))
            elif tag in ("th", "td") and name == "style" and _ALIGN_STYLE_RE.match(value or ""):
                kept.append((name, value))
        return "".join(f' {name}="{html.escape(value, quote=True)}"' for name, value in kept)

    def _image(self, attrs: list[tuple[str, str | None]]) -> str:
        values = {name: value or "" for name, value in attrs}
        src, alt = values.get("src", ""), values.get("alt", "")
        if _DATA_IMAGE_RE.match(src):
            return f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}">'
        return html.escape(f"[Bild: {alt or 'ohne Beschreibung'} ({src})]")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in ALLOWED_TAGS:
            self.out.append(html.escape(self.get_starttag_text() or f"<{tag}>"))
        elif tag == "img":
            self.out.append(self._image(attrs))
        else:
            self.out.append(f"<{tag}{self._attributes(tag, attrs)}>")

    def handle_endtag(self, tag: str) -> None:
        if tag not in ALLOWED_TAGS:
            self.out.append(html.escape(f"</{tag}>"))
        elif tag not in VOID_TAGS:
            self.out.append(f"</{tag}>")

    def handle_data(self, data: str) -> None:
        self.out.append(html.escape(data))

    def handle_comment(self, data: str) -> None:
        self.out.append(html.escape(f"<!--{data}-->"))

    def handle_decl(self, decl: str) -> None:
        self.out.append(html.escape(f"<!{decl}>"))

    def unknown_decl(self, data: str) -> None:
        self.out.append(html.escape(f"<![{data}]>"))

    def handle_pi(self, data: str) -> None:
        self.out.append(html.escape(f"<?{data}>"))


def sanitize_html(fragment: str) -> str:
    """Raw HTML in the audit files comes from audited third-party code: never pass it through."""
    parser = _Sanitizer()
    parser.feed(fragment)
    parser.close()
    return "".join(parser.out)


def render_markdown(text: str) -> str:
    """Very lightweight MD→HTML. For production quality, prefer pandoc."""
    try:
        import markdown  # type: ignore
        return sanitize_html(markdown.markdown(text, extensions=["tables", "fenced_code", "toc"]))
    except ImportError:
        # Fallback: pre-escaped in <pre>
        escaped = html.escape(text)
        return f"<pre style='white-space: pre-wrap; font-family: inherit;'>{escaped}</pre>"


def collect_sources(audit_dir: Path) -> list[tuple[str, Path]]:
    """Liefert (titel, path) in der Reihenfolge, in der sie im PDF erscheinen sollen."""
    sources: list[tuple[str, Path]] = []

    for name, title in [
        ("SUMMARY.md", "Executive Summary"),
        ("LegalAudit.md", "Legal Audit — Findings"),
    ]:
        p = audit_dir / name
        if p.exists():
            sources.append((title, p))

    clean = audit_dir / "clean"
    if clean.exists():
        for md in sorted(clean.glob("*.md")):
            stem = md.stem
            sources.append((f"Clean Version — {stem}", md))

    return sources


def build_html(audit_dir: Path, project_title: str) -> str:
    sources = collect_sources(audit_dir)
    if not sources:
        raise RuntimeError(f"Keine Audit-Dateien gefunden in {audit_dir}")

    parts = []

    # TOC
    toc_items = []
    for idx, (title, _) in enumerate(sources, start=1):
        safe_anchor = f"doc-{idx}"
        toc_items.append(f'<li><a href="#{safe_anchor}">{html.escape(title)}</a></li>')
    parts.append('<div class="meta">')
    parts.append(f"<h1>Anwalts-Briefing — {html.escape(project_title)}</h1>")
    parts.append(f'<p><strong>Audit-Verzeichnis:</strong> {html.escape(str(audit_dir))}</p>')
    parts.append(f'<p><strong>Dokumente:</strong> {len(sources)}</p>')
    parts.append('<h2>Inhalt</h2>')
    parts.append(f'<ol class="toc">{"".join(toc_items)}</ol>')
    parts.append('</div>')

    # Sections
    for idx, (title, path) in enumerate(sources, start=1):
        safe_anchor = f"doc-{idx}"
        parts.append(f'<section id="{safe_anchor}">')
        parts.append(f"<h1>{html.escape(title)}</h1>")
        md_text = path.read_text(encoding="utf-8", errors="replace")
        parts.append(render_markdown(md_text))
        parts.append(f'<p style="color:#888;font-size:0.8em;margin-top:2em;"><em>Quelle: {html.escape(str(path))}</em></p>')
        parts.append('</section>')

    content = "\n".join(parts)
    return HTML_SHELL.format(csp=html.escape(CSP, quote=False), title=html.escape(project_title), content=content)


def try_pandoc(html_path: Path, pdf_path: Path) -> bool:
    """Versucht HTML→PDF via pandoc. Gibt True bei Erfolg zurueck."""
    if not shutil.which("pandoc"):
        return False
    try:
        subprocess.run(
            ["pandoc", str(html_path), "-o", str(pdf_path), "--pdf-engine=wkhtmltopdf"],
            check=True,
            capture_output=True,
        )
        return True
    except Exception:
        # Versuch 2: ohne wkhtmltopdf (pandoc-eigener Default)
        try:
            subprocess.run(["pandoc", str(html_path), "-o", str(pdf_path)], check=True, capture_output=True)
            return True
        except Exception:
            return False


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("audit_dir", help="Pfad zu docs/legal-audit/ oder audits/<name>/")
    p.add_argument("--title", default=None, help="Projekt-Titel (default: Verzeichnisname)")
    args = p.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    audit_dir = Path(args.audit_dir).expanduser().resolve()
    if not audit_dir.exists():
        print(f"FEHLER: Verzeichnis nicht gefunden: {audit_dir}", file=sys.stderr)
        return 1

    title = args.title or audit_dir.name
    html_text = build_html(audit_dir, title)
    html_path = audit_dir / "anwalts-briefing.html"
    html_path.write_text(html_text, encoding="utf-8")
    print(f"HTML geschrieben: {html_path}")

    pdf_path = audit_dir / "anwalts-briefing.pdf"
    if try_pandoc(html_path, pdf_path):
        print(f"PDF geschrieben: {pdf_path}")
    else:
        print(
            "[Hinweis] pandoc nicht verfuegbar oder fehlgeschlagen. "
            "Oeffne anwalts-briefing.html im Browser und drucke als PDF "
            "(Ctrl+P → 'Als PDF speichern')."
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
