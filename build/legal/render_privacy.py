"""Conf42's privacy policy: docs/privacy-policy.pdf from privacy_src.html (this folder), with headless Chrome.

    python build/legal/render_privacy.py [source.html] [output.pdf]

The text is Marek's Google Doc; until December 24 2026 the PDF was that document's export. The source here has the same
words and the same look, so that a change of text can be made in the repo. A change here goes into the Google Doc too.
"""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CHROMES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


def main(src, out):
    chrome = next(c for c in CHROMES if pathlib.Path(c).exists())
    subprocess.run([
        chrome, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.mkdtemp(prefix='privacy-')}",
        "--no-pdf-header-footer", "--virtual-time-budget=8000", f"--print-to-pdf={out}", src.as_uri()],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60, check=True)
    print(out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(pathlib.Path(a[0]).resolve() if a else HERE / "privacy_src.html",
         pathlib.Path(a[1]).resolve() if len(a) > 1 else HERE.parents[1] / "docs" / "privacy-policy.pdf")
