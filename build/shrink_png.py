#!/usr/bin/env python3
"""Smaller PNGs on the published site, same addresses.

    python -m build.shrink_png [--cached-only] [--jobs N] [--prune]

The generated pictures (teaser cards and YouTube thumbnails in docs/<event>/conf42-*.png) and the splash pictures
(docs/assets/splash/*.png) were 500 MB of a site that has to stay under GitHub Pages' 1 GB. Each is reduced to a
256-colour palette with pngquant (quality floor 85: a picture that cannot keep that quality is left alone), then
packed losslessly with oxipng when it is installed. A result that is not smaller is never used.

Only the published copy in docs/ changes. The files in the repo, the teaser cache and the JPEG / WebP versions made
from them are untouched; logos and the brand kit are never looked at.

Content-addressed cache: .cache/shrunk/<sha1 of the original bytes + VERSION>.png (an empty file means "keep the
original"). CI keeps .cache/ between runs with actions/cache; --prune drops entries unused for 14 days.

  --cached-only   the deploy job: swap in the pictures whose key is cached, shrink nothing (so a deploy never waits)
  (no flag)       the render job: shrink what is new, save it to the cache; the next deploy picks it up
"""
import glob
import hashlib
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

VERSION = "1"   # bump to redo every picture (changed tool settings)
BASE_FOLDER = os.environ.get("SITE_DOCS", "./docs")
CACHE_DIR = os.path.join(os.environ.get("SITE_CACHE_DIR", ".cache"), "shrunk")
PATTERNS = ["*/conf42-*.png", "assets/splash/*.png"]
QUALITY = "85-98"
PRUNE_DAYS = 14


def pictures():
    found = []
    for pattern in PATTERNS:
        found += glob.glob(os.path.join(BASE_FOLDER, pattern))
    return sorted(found)


def key_of(path):
    h = hashlib.sha1(VERSION.encode())
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def shrink(path, cached):
    """Write the smaller picture to `cached`; an empty file when the original is the best there is."""
    tmp = cached + ".tmp.png"
    try:
        # exit 98: not smaller; 99: the quality floor cannot be met. Either way the original stays.
        r = subprocess.run(["pngquant", "--quality", QUALITY, "--skip-if-larger", "--strip", "--force", "--output", tmp, path],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode != 0 or not os.path.exists(tmp):
            shutil.copyfile(path, tmp)
        if shutil.which("oxipng"):
            subprocess.run(["oxipng", "-q", "-o", "2", "--strip", "safe", tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.getsize(tmp) < os.path.getsize(path):
            os.replace(tmp, cached)
        else:
            open(cached, "wb").close()
    except Exception as e:   # never fails the job: the original picture simply stays
        print("  could not shrink %s: %s" % (path, e))
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def main():
    # docs/assets/splash is tracked: outside CI this would rewrite repo files, so it only runs when asked to
    if not os.environ.get("GITHUB_ACTIONS") and not os.environ.get("SITE_DOCS"):
        print("shrink_png: CI only (it rewrites the pictures in docs/); set SITE_DOCS to try it on a copy")
        return
    cached_only = "--cached-only" in sys.argv
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 4
    os.makedirs(CACHE_DIR, exist_ok=True)
    todo = [(p, os.path.join(CACHE_DIR, key_of(p) + ".png")) for p in pictures()]
    missing = [(p, c) for p, c in todo if not os.path.exists(c)]
    made = 0
    if missing and not cached_only:
        if not shutil.which("pngquant"):
            print("pngquant is not installed: nothing shrunk")
        else:
            with ThreadPoolExecutor(max_workers=jobs) as pool:
                list(pool.map(lambda pc: shrink(*pc), missing))
            made = sum(1 for _, c in missing if os.path.exists(c))
    before = after = swapped = 0
    now = time.time()
    for path, cached in todo:
        size = os.path.getsize(path)
        before += size
        if os.path.exists(cached):
            os.utime(cached, (now, now))   # in use: --prune keeps it
            if os.path.getsize(cached) > 0:
                shutil.copyfile(cached, path)
                swapped += 1
        after += os.path.getsize(path)
    if "--prune" in sys.argv:
        for f in glob.glob(os.path.join(CACHE_DIR, "*.png")):
            if now - os.path.getmtime(f) > PRUNE_DAYS * 86400:
                os.remove(f)
    waiting = sum(1 for _, c in todo if not os.path.exists(c))
    print("PNGs: %d pictures, %d smaller copies used, %.0f MB -> %.0f MB; %d shrunk now, %d waiting for the render job"
          % (len(todo), swapped, before / 2**20, after / 2**20, made, waiting))
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write("made=%d\nwaiting=%d\n" % (made, waiting))


if __name__ == "__main__":
    main()
