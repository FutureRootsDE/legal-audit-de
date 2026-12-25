"""scripts/legal-audit-pdf.py: raw HTML from audit files must never become active content."""
from __future__ import annotations

import importlib.util
import re
import sys
import tempfile
import types
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock

import support

_spec = importlib.util.spec_from_file_location("legal_audit_pdf", support.SCRIPTS / "legal-audit-pdf.py")
pdf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pdf)

PAYLOAD = """<script>alert(1)</script>
<img src=x onerror=alert(1)>
<a href="javascript:alert(1)" onclick="alert(1)">klick</a>
<iframe src="https://evil.example/"></iframe>
<svg onload=alert(1)></svg><style>@import url(https://evil.example/x.css);</style>
"""


class _Tags(HTMLParser):
    def __init__(self, document: str) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict]] = []
        self.feed(document)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class SanitizerTests(unittest.TestCase):
    def assert_inert(self, document: str) -> None:
        for tag, attrs in _Tags(document).tags:
            self.assertNotIn(tag, {"script", "iframe", "svg", "object", "embed", "form", "link", "base"})
            self.assertFalse([name for name in attrs if name.startswith("on")], attrs)
            self.assertNotIn("script:", (attrs.get("href") or "").lower())
            if tag == "img":
                self.assertTrue(attrs["src"].startswith("data:image/"))

    def test_active_content_becomes_visible_text(self):
        clean = pdf.sanitize_html(PAYLOAD)
        self.assert_inert(clean)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", clean)
        self.assertIn("<a>klick</a>", clean)

    def test_unsafe_link_targets_are_dropped(self):
        for target in ("javascript:alert(1)", "JaVaScRiPt:alert(1)", "java\tscript:alert(1)", " \x01javascript:alert(1)",
                       "vbscript:x", "data:text/html,x", "file:///etc/passwd", "//evil.example/x", "\\\\evil\\share"):
            self.assertIsNone(pdf.safe_href(target), target)
        self.assertEqual(pdf.sanitize_html('<a href="javascript&colon;alert(1)">x</a>'), "<a>x</a>")

    def test_normal_links_are_kept(self):
        for target in ("https://example.de/a?b=1&c=2", "mailto:a@example.de", "#f-001", "clean/F-001.md", "a/b:c"):
            self.assertEqual(pdf.safe_href(target), target)

    def test_unclosed_script_does_not_swallow_the_rest(self):
        self.assertIn("<h2>Danach</h2>", pdf.sanitize_html("<script><h2>Danach</h2>"))

    def test_attribute_values_cannot_break_out(self):
        clean = pdf.sanitize_html("""<p title='"><script>alert(1)</script>'>x</p>""")
        self.assert_inert(clean)

    def test_markdown_structure_is_kept(self):
        source = ('<h2 id="a">T</h2>\n<table>\n<tr><td style="text-align: right;">1 &amp; 2</td></tr>\n</table>\n'
                  '<pre><code class="language-html">&lt;script&gt;</code></pre>')
        self.assertEqual(pdf.sanitize_html(source), source)

    def test_remote_and_local_images_become_text(self):
        self.assertEqual(pdf.sanitize_html('<img alt="Logo" src="https://t.example/p.gif">'),
                         "[Bild: Logo (https://t.example/p.gif)]")

    def build(self, modules: dict) -> str:
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(sys.modules, modules):
            (Path(tmp) / "LegalAudit.md").write_text(PAYLOAD, encoding="utf-8")
            return pdf.build_html(Path(tmp), "Projekt <script>")

    def test_document_is_inert_with_and_without_the_markdown_package(self):
        # The stub passes raw HTML through, exactly like the real package does.
        stub = types.SimpleNamespace(markdown=lambda text, extensions: text)
        for module in (stub, None):
            with self.subTest(markdown=module is not None):
                document = self.build({"markdown": module})
                self.assert_inert(document)
                self.assertIn("&lt;script&gt;alert(1)", document)

    def test_document_has_a_restrictive_csp_before_the_styles(self):
        document = self.build({"markdown": None})
        policy = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)">', document)
        self.assertIn("default-src 'none'", policy.group(1))
        self.assertNotIn("script-src", policy.group(1))
        self.assertLess(policy.start(), document.index("<style>"))


if __name__ == "__main__":
    unittest.main()
