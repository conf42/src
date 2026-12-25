"""Puts clause 16.9 (the newsletter) into docs/terms-and-conditions.pdf, as pages of its own after 16.8 and before 17.

    pip install pymupdf
    python build/legal/terms_newsletter.py

The terms are the export of a Google Doc, and page 15 ends exactly where clause 17 begins, so no other word moves.
Run again after a change in terms_16_9.html: the old 16.9 pages are replaced. The Google Doc needs the same words.
"""
import pathlib
import tempfile

import pymupdf

import render_privacy

HERE = pathlib.Path(__file__).resolve().parent
PDF = HERE.parents[1] / "docs" / "terms-and-conditions.pdf"


def first_line(page):
    return "".join(page.get_text().split()).replace("\u200b", "")


doc = pymupdf.open(PDF)
start = next(i for i, p in enumerate(doc) if first_line(p).startswith("17LIABILITY"))
old = next((i for i, p in enumerate(doc) if first_line(p).startswith("16.9EMAILS")), start)
if old < start:
    doc.delete_pages(old, start - 1)
part = pathlib.Path(tempfile.mkdtemp()) / "16_9.pdf"
render_privacy.main(HERE / "terms_16_9.html", part)
with pymupdf.open(part) as new:
    doc.insert_pdf(new, start_at=old)
data = doc.tobytes(garbage=3, deflate=True)
doc.close()
PDF.write_bytes(data)
print(PDF.name, len(data), "bytes")
