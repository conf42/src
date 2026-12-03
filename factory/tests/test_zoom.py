"""Zoom in + branding in post (zoom.py, framing.py): the frame is found from pictures alone - no Chrome, no Claude."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw  # noqa: E402

from factory import framing, zoom  # noqa: E402

FAILED = []


def check(name, ok):
    print(("ok    " if ok else "FAIL  ") + name)
    if not ok:
        FAILED.append(name)


def slide(i, size=(1280, 720), dark=False):
    """A slide: its own background, a title, boxes that differ from slide to slide, a page number."""
    im = Image.new("RGB", size, (16, 26, 46) if dark else (232, 234, 242))
    d = ImageDraw.Draw(im)
    w, h = size
    d.rectangle([w * .08, h * .12, w * (.3 + .05 * (i % 7)), h * .2], fill=(250, 90, 50))
    for k in range(3 + i % 3):
        d.rectangle([w * (.08 + .22 * k), h * (.3 + .04 * (i % 5)), w * (.26 + .22 * k), h * (.55 + .05 * (i % 4))],
                    fill=(60 + 40 * k, 120, 200 - 30 * i % 200), outline=(10, 10, 10), width=3)
    d.rectangle([w * .9, h * .05, w * (.92 + .005 * i), h * .08], fill=(90, 90, 90))
    d.rectangle([0, h - 6, w * (i + 1) / 14.0, h], fill=(250, 90, 50))
    return im


def in_browser(sl, size=(1920, 1200)):
    """The slide inside a browser tab: tab strip, address bar, a header, dark pillars left and right."""
    im = Image.new("RGB", size, (14, 24, 42))
    d = ImageDraw.Draw(im)
    w, h = size
    d.rectangle([0, 0, w, 40], fill=(214, 226, 251))
    d.rectangle([60, 6, 360, 40], fill=(255, 255, 255))
    d.rectangle([0, 40, w, 96], fill=(255, 255, 255))
    d.rectangle([80, 50, w - 300, 86], fill=(233, 238, 250))
    d.rectangle([0, 96, w, 150], fill=(255, 255, 255))
    d.ellipse([w - 200, 110, w - 176, 134], fill=(40, 170, 80))
    top, left, right = 152, 150, w - 150
    im.paste(sl.resize((right - left, h - top)), (left, top))
    return im, (left / float(w), top / float(h), right / float(w), 1.0)


def close(a, b, tol=.012):
    return a is not None and all(abs(x - y) <= tol for x, y in zip(a, b))


def main():
    pages, want = [], None
    for i in range(12):
        im, want = in_browser(slide(i, dark=i % 4 == 3))
        pages.append(im)
    frame = zoom.find(pages)
    check("a browser tab around the slides: the frame is the slide (%s)" % (frame and " ".join("%.3f" % v for v in frame)), close(frame, want))
    out, _ = zoom.apply(pages)
    check("every slide is cut - the dark ones too, whose background is the pillars' colour",
          all(o.size != p.size for o, p in zip(out, pages)))
    check("the cut slide has no toolbar left: its top row is the slide's own background",
          max(abs(a - b) for a, b in zip(out[0].getpixel((out[0].size[0] // 2, 1)), (232, 234, 242))) < 12)
    furniture = zoom.outside(pages)
    full = slide(5, (1920, 1200))
    check("a slide shown full-screen for once is left as it is", not zoom.holds(full, frame, furniture))

    bars = []
    for i in range(10):
        im = Image.new("RGB", (1920, 1080), (0, 0, 0))
        im.paste(slide(i, (1440, 1080)), (240, 0))
        bars.append(im)
    f2 = zoom.find(bars)
    check("black pillars beside the slides are cut off", close(f2, (240 / 1920.0, 0, 1680 / 1920.0, 1)))
    check("slides that fill the picture: nothing to cut", zoom.find([slide(i, (1920, 1080)) for i in range(10)]) is None)
    check("too few pictures: nothing is cut", zoom.find(pages[:2]) is None)
    check("one picture only differs in a corner (a cursor, a clock): nothing to cut",
          zoom.find([_dot(i) for i in range(8)]) is None)

    check("plain bars are not a frame of the recording's own", not framing.branded(bars))
    over = []
    for i in range(8):
        im = Image.new("RGB", (1920, 1080))
        d = ImageDraw.Draw(im)
        for y in range(0, 1080, 4):
            d.rectangle([0, y, 1920, y + 4], fill=(40 + y // 12, 60 + y // 16, 150 - y // 20))
        d.rectangle([0, 1040, 1920, 1080], fill=(250, 250, 250))
        im.paste(slide(i, (1700, 940)), (110, 60))
        over.append(im)
    check("a static, patterned border is a frame of its own: left alone", framing.branded(over))

    class Cfg(dict):
        pass
    keep = framing.confirm
    framing.confirm = lambda images, frame, cfg, tmp: True
    cut, fr = framing.cut_deck(pages, Cfg(), skip={2})
    check("a rebuilt deck: slides cut, the one Claude already cropped is left", fr is not None and cut[2].size == pages[2].size
          and cut[3].size != pages[3].size)
    framing.confirm = lambda images, frame, cfg, tmp: False
    cut, fr = framing.cut_deck(pages, Cfg())
    check("Claude says the surroundings belong to the slides: nothing is cut", fr is None and all(a is b for a, b in zip(cut, pages)))
    framing.confirm = lambda images, frame, cfg, tmp: None
    check("Claude cannot be asked: nothing is cut", framing.cut_deck(pages, Cfg())[1] is None)
    framing.confirm = keep

    print()
    print("ALL PASSED" if not FAILED else "%d FAILED: %s" % (len(FAILED), "; ".join(FAILED)))
    return 1 if FAILED else 0


def _dot(i):
    im = Image.new("RGB", (1280, 720), (240, 240, 240))
    ImageDraw.Draw(im).rectangle([1200 + i, 690, 1220 + i, 700], fill=(0, 0, 0))
    return im


if __name__ == "__main__":
    sys.exit(main())
