"""Zoom in (Marek 2026-12-03): a speaker who shares a browser tab or a window instead of the slideshow gets the
window's furniture on every slide - tabs, the address bar, an app's header, dark pillars left and right. The slide
itself is a rectangle inside that picture; this module finds it and cuts to it.

    find(images, hint=None) -> (left, top, right, bottom) as fractions of the picture, or None (nothing to cut)
    cut(image, frame)       -> the picture cut to the frame
    python -m factory zoom <deck.pdf> [out.pdf]      (a deck already made from a shared screen, fixed by hand)

How the frame is found - by the pictures, never by guessing:
1. what changes from slide to slide is the slide; what stays the same on every one is furniture (or the slide's own
   margin). The box around everything that changes is the least the frame must hold.
2. each side of that box moves outwards to the nearest straight line that runs the whole length of the box on
   (nearly) every slide - the edge of the slide against the toolbar or the pillar. No line = the picture's own edge.
3. a frame that cuts almost nothing, or most of the picture, or leaves an odd shape, is no frame: None.
`hint` is where Claude saw the slide on the contact sheets (highlights.py asks); the lines near it win, so a deck
template's own header is not taken for a toolbar. Without Claude's word (the by-hand command) step 1-3 decide alone.

The video gets the same treatment in framing.py: the window's content is cut to the frame, enlarged to fill the
overlay's window, and the event's overlay is laid back over it - camera and sound untouched.
"""
import os
import sys

MIN_IMAGES = 3
SMALL = 640              # the pictures are compared at this width
CHANGED = 14             # a pixel changes from slide to slide: spread (0-255) above this
BUSY = 0.03              # a row / column belongs to the slide: this share of it changes
STEP = 5                 # a line: neighbouring rows differ by this much ...
LINE = 0.72              # ... along this share of the box's length
MIN_CUT = 0.93           # a frame holding more than this share of the picture is not worth a cut
MIN_KEEP = 0.30          # ... and one holding less than this is a mistake
EDGE = 2                 # the cut sits this far inside a line (at SMALL width)
SAME = 0.8               # a strip outside the frame is the furniture: this share of it looks like on the other slides
THICK = 0.02             # ... and only strips at least this thick (share of the picture) are asked
NEAR = 0.06              # a line this close to Claude's hint is the one meant


def _stack(images):
    import numpy as np
    from PIL import Image
    w, h = images[0].size
    size = (SMALL, max(8, int(round(SMALL * h / float(w)))))
    return np.stack([np.asarray(im.convert("RGB").resize(size, Image.BILINEAR), dtype=np.float32)
                     for im in images if abs(im.size[0] / float(im.size[1]) - w / float(h)) < .01])


def _lines(mid, axis, lo, hi):
    """Positions (rows for axis 0, columns for axis 1) where the median picture has a straight step along at least
    LINE of the stretch lo..hi of the other axis."""
    import numpy as np
    a = mid if axis == 0 else mid.transpose(1, 0, 2)
    part = a[:, lo:hi]
    step = np.abs(part[1:] - part[:-1]).max(axis=2) >= STEP          # [n-1, length]
    share = step.mean(axis=1)
    return [i + 1 for i in np.nonzero(share >= LINE)[0]]


def find(images, hint=None):
    """The slide's frame inside pictures of a shared window: (left, top, right, bottom) in 0-1, or None."""
    import numpy as np
    if len(images) < MIN_IMAGES:
        return None
    st = _stack(images)
    if len(st) < MIN_IMAGES:
        return None
    n, h, w = st.shape[:3]
    changed = st.std(axis=0).max(axis=2) > CHANGED
    rows = np.nonzero(changed.mean(axis=1) > BUSY)[0]
    cols = np.nonzero(changed.mean(axis=0) > BUSY)[0]
    if not len(rows) or not len(cols):
        return None
    top, bottom, left, right = int(rows[0]), int(rows[-1]) + 1, int(cols[0]), int(cols[-1]) + 1
    mid = np.median(st, axis=0)

    def out(edge, lines, outward, limit, want=None):
        """The nearest line outwards of `edge` (or the one nearest Claude's hint), else the picture's edge."""
        if want is not None:
            near = [l for l in lines if abs(l - want) <= NEAR * limit]
            return min(near, key=lambda l: abs(l - want)) if near else int(round(want))
        side = [l for l in lines if (l <= edge if outward < 0 else l >= edge)]
        if not side:
            return 0 if outward < 0 else limit
        return max(side) if outward < 0 else min(side)
    hl, ht, hr, hb = [None] * 4 if not hint else (hint[0] * w, hint[1] * h, hint[2] * w, hint[3] * h)
    v = _lines(mid, 1, top, bottom)
    left, right = out(left, v, -1, w, hl), out(right, v, 1, w, hr)
    if right - left < 8:
        return None
    hz = _lines(mid, 0, left, right)
    top, bottom = out(top, hz, -1, h, ht), out(bottom, hz, 1, h, hb)
    # a hair inside each line: the line itself is a soft step, and half of it is still toolbar
    left, top = (left + EDGE if left > 0 else 0), (top + EDGE if top > 0 else 0)
    right, bottom = (right - EDGE if right < w else w), (bottom - EDGE if bottom < h else h)
    left, top, right, bottom = max(0, left), max(0, top), min(w, right), min(h, bottom)
    if right - left < 8 or bottom - top < 8:
        return None
    keep = (right - left) * (bottom - top) / float(w * h)
    shape = (right - left) * images[0].size[0] / float(w) / ((bottom - top) * images[0].size[1] / float(h))
    if keep > MIN_CUT or keep < MIN_KEEP or not 1.1 <= shape <= 2.5:
        return None
    return (left / float(w), top / float(h), right / float(w), bottom / float(h))


def holds(image, frame, furniture):
    """Does this picture carry the frame? Each strip outside it (top, bottom, left, right - the thick ones) must be
    the furniture seen on the other slides (the same tabs, the same pillars). A slide shown full-screen for once, or a demo between the slides, has something
    else there and is left as it is. furniture = the median picture, from outside()."""
    import numpy as np
    from PIL import Image
    h, w = furniture.shape[:2]
    a = np.asarray(image.convert("RGB").resize((w, h), Image.BILINEAR), dtype=np.float32)
    l, t, r, b = int(round(frame[0] * w)), int(round(frame[1] * h)), int(round(frame[2] * w)), int(round(frame[3] * h))
    same = np.abs(a - furniture).max(axis=2) < 24
    strips = [same[:t, :], same[b:, :], same[t:b, :l], same[t:b, r:]]
    thick = [t / float(h), (h - b) / float(h), l / float(w), (w - r) / float(w)]
    seen = [float(x.mean()) for x, k in zip(strips, thick) if k >= THICK and x.size]
    return bool(seen) and min(seen) >= SAME


def outside(images):
    """The median of the pictures at the comparing size: what every slide has around it."""
    import numpy as np
    return np.median(_stack(images), axis=0)


def cut(image, frame):
    w, h = image.size
    return image.crop((int(round(frame[0] * w)), int(round(frame[1] * h)), int(round(frame[2] * w)), int(round(frame[3] * h))))


def apply(images, hint=None):
    """(the pictures cut to the slide where they carry its frame, the frame or None)."""
    frame = find(images, hint)
    if not frame:
        return images, None
    furniture = outside(images)
    return [cut(im, frame) if holds(im, frame, furniture) else im for im in images], frame


# ---- by hand: a deck already made ---------------------------------------------------------------------------------

def pdf_pages(path):
    """The pages of a deck made of pictures (one picture a page, as highlights.deck() writes them), without the
    white bars deck() put above and below a screen that was not 16:9 - the same cut on every page."""
    import numpy as np
    from pypdf import PdfReader
    out = []
    for p in PdfReader(path).pages:
        ims = list(p.images)
        if len(ims) != 1:
            raise RuntimeError("page %d is not one picture - this is not a deck rebuilt from a screen" % (len(out) + 1))
        out.append(ims[0].image.convert("RGB"))
    if len({im.size for im in out}) != 1:
        return out
    low = np.min([np.asarray(im).min(axis=2) for im in out], axis=0)     # white on every page = the page's own bar
    h, w = low.shape
    rows, cols = np.nonzero(low.min(axis=1) < 246)[0], np.nonzero(low.min(axis=0) < 246)[0]
    if len(rows) and len(cols) and (rows[-1] - rows[0] + 1, cols[-1] - cols[0] + 1) != (h, w):
        box = (int(cols[0]), int(rows[0]), int(cols[-1]) + 1, int(rows[-1]) + 1)
        out = [im.crop(box) for im in out]
    return out


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    from . import highlights
    src = argv[0]
    dest = argv[1] if len(argv) > 1 else os.path.splitext(src)[0] + " (zoomed).pdf"
    pages = pdf_pages(src)
    out, frame = apply(pages)
    if not frame:
        print("no frame found in %d pages - nothing to cut" % len(pages))
        return 1
    cutn = sum(1 for a, b in zip(pages, out) if a.size != b.size)
    highlights.deck(out, {"title": os.path.splitext(os.path.basename(src))[0]}, dest)
    print("frame %s - %d of %d pages cut -> %s" % (" ".join("%.3f" % v for v in frame), cutn, len(pages), dest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
