"""Smaller pages, same pages.

slim_html() drops the indentation and the blank lines of a rendered page. Nothing a browser shows changes:
leading whitespace on a line never renders, except inside <pre> and <textarea>, which are left exactly as
they are. <script> and <style> blocks are left alone too (a template string or a regex may span lines).
"""
import re

from jinja2 import Template

_KEEP = re.compile(r"(<(pre|textarea|script|style)\b[^>]*>.*?</\2\s*>)", re.S | re.I)
_INDENT = re.compile(r"(?m)^[ \t]+")
_TRAIL = re.compile(r"(?m)[ \t]+$")
_BLANK = re.compile(r"\n{2,}")


def _squeeze(text):
    text = _INDENT.sub("", text)
    text = _TRAIL.sub("", text)
    return _BLANK.sub("\n", text)


def slim_html(html):
    parts = _KEEP.split(html)
    out = []
    i = 0
    while i < len(parts):
        out.append(_squeeze(parts[i]))
        if i + 1 < len(parts):
            out.append(parts[i + 1])  # the protected block, untouched
        i += 3  # text, block, tag name
    return "".join(out)


# pages that show text exactly as typed (white-space: pre-wrap) stay as they are
SKIP = {"record.html"}


class SlimTemplate(Template):
    """Jinja template whose .html output is slimmed on the way out (sitemap.xml, .md and the rest are not)."""

    def render(self, *args, **kwargs):
        out = super().render(*args, **kwargs)
        if (self.name or "").endswith(".html") and self.name not in SKIP:
            return slim_html(out)
        return out


def redirect_page(to):
    """A tiny page that forwards to `to` (same shape as the renamed-event and moved-blog-post pages)."""
    return ('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
            '<meta http-equiv="refresh" content="0; url=%(to)s"><link rel="canonical" href="%(to)s"><a href="%(to)s">Moved</a>'
            % {"to": to})
