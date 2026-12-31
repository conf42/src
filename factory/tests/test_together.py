"""Talks recorded together (together.py): the clocks, what is on screen when, and a made-up team end to end on a fake
Drive. No Drive, no Descript; ffmpeg makes the parts.   python factory/tests/test_together.py   (from the src repo root)
"""
import json
import os
import random
import re
import shutil
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from factory import events, media, problems, together as T  # noqa: E402

FAILS, T0 = [], 1_800_000_000_000.0                      # T0: the room's clock when the recording starts, ms


def check(what, ok, more=""):
    print("%s  %s %s" % ("ok  " if ok else "FAIL", what, more if not ok else ""))
    if not ok:
        FAILS.append(what)


def notes(seat, name, begin, seconds, wrong=0.0, page_ppm=0.0, sound_ppm=0.0, shown=None, log=None, trip=40, seed=1):
    """A page's timeline: its file starts at the room's moment `begin`; its own clock is `wrong` ms off and runs
    page_ppm fast; the sound card runs sound_ppm fast. Notes come late by a random bit, answers from the room too."""
    rnd = random.Random(seed)
    page = lambda t: (t - T0) * (1 + page_ppm / 1e6) + T0 + wrong
    clock, reads = [], []
    for k in range(1, int(seconds // 5) + 1):
        real = begin + k * 5000
        clock.append([int(k * 5e6 * (1 + sound_ppm / 1e6)), page(real + rnd.expovariate(1 / 6.0))])
    clock.append([int(seconds * 1e6 * (1 + sound_ppm / 1e6)), page(begin + seconds * 1000 + 2)])
    for k in range(int(seconds) + 10):
        real, up, down = begin + k * 1000 - 9000, trip / 2 + rnd.expovariate(1 / 10.0), trip / 2 + rnd.expovariate(1 / 10.0)
        reads.append([page(real), real + (up - down) / 2 - page(real), up + down])
    return {"v": 1, "seat": seat, "name": name, "start_at": T0 + 10000, "clock": clock, "offsets": reads, "gaps": [], "seconds": seconds,
            "shown": shown or [[0, "big", "none"]], "log": log or [], "team": []}


def clocks():
    for name, kw in {"40 minutes, a clock 3 hours off": dict(wrong=1.08e7), "a page clock 60 ppm fast": dict(page_ppm=60, wrong=-5000),
                     "a sound card 90 ppm slow": dict(sound_ppm=-90), "both, on a slow line": dict(page_ppm=-40, sound_ppm=70, trip=160)}.items():
        p = T.Part("x", notes(1, "A", T0, 2400, **kw))
        worst = max(abs(p.pos(T0 + s * 1000) - s * (1 + kw.get("sound_ppm", 0) / 1e6)) * 1000 for s in range(0, 2401, 60))
        check("clocks: %s: within 10 ms all the way (%.1f)" % (name, worst), worst < 10)
    p = T.Part("x", notes(1, "A", T0, 40, wrong=777))
    check("clocks: a short one", abs(p.pos(T0 + 20000) - 20) < .01, p.pos(T0 + 20000))
    for bad in ({"clock": []}, {"offsets": []}):
        try:
            T.Part("x", dict(notes(1, "A", T0, 40), **bad))
            check("clocks: no notes is held", False)
        except T.Held:
            check("clocks: no notes is held", True)


def screens():
    log = [{"t": T0 + 10000, "type": "start"}, {"t": T0 + 20000, "type": "view", "val": 1, "seat": 1}, {"t": T0 + 30000, "type": "view", "val": 2, "seat": 2},
           {"t": T0 + 40000, "type": "pause"}, {"t": T0 + 52000, "type": "resume"}, {"t": T0 + 60000, "type": "view", "val": 0, "seat": 3}, {"t": T0 + 70000, "type": "stop"}]
    # one switches a little after the room's mark, the one before leaves a little later still
    a = T.Part("a", notes(1, "A", T0, 80, shown=[[0, "show", "slides"], [10.05e6, "big", "none"], [20.2e6, "show", "slides"], [30.9e6, "big", "none"]], log=log))
    b = T.Part("b", notes(2, "B", T0, 80, shown=[[0, "big", "none"], [30.4e6, "show", "screen"], [60.8e6, "big", "none"]]))
    c = T.Part("c", notes(3, "C", T0, 45))               # drops out after 45 s ...
    d = T.Part("c2", notes(3, "C", T0 + 55000, 25))      # ... and is back with a second file
    room = T.marks([a, b, c, d])
    spans = T.kept([a, b, c, d], room)
    check("kept: from the start to the stop, without the pause", [(round(x - T0), round(y - T0)) for x, y in spans] == [(10000, 40000), (52000, 70400)], spans)
    pl = T.plan([a, b, c, d], spans, room)
    line, at = [], 0
    for x in pl:
        if not line or line[-1][1:] != (x["layout"], x["who"] and x["who"].seat):
            line.append((round(at / 60, 1), x["layout"], x["who"] and x["who"].seat))
        at += x["n"]
    want = [(0.0, "big3", None), (10.2, "show3", 1), (20.4, "show3", 2), (30.0, "show2", 2), (33.1, "show3", 2), (38.7, "big3", None)]   # B hears "Big picture" 0.7 s late
    check("plan: big, A, B, C away, C back, big", [x[1:] for x in line] == [x[1:] for x in want] and all(abs(x[0] - y[0]) < .15 for x, y in zip(line, want)), line)
    check("plan: whole frames, nothing lost (but the very first ones)", -12 <= at - 48400 * .06 <= 2, at)
    check("plan: never two shows, no piece over a minute", all(x["n"] <= T.CHUNK * 1.2 for x in pl))


def late_presenter():
    """Big picture pressed by somebody else: the presenter's file turns 0.8 s later, and the talk with it."""
    class P:
        def __init__(self, seat, shown):
            self.seat, self.shown, self.t0, self.t1 = seat, shown, 0, 60000

        def at(self, us):
            return us / 1000.0

        def scene(self, T):
            return [s for us, s, _ in self.shown if us / 1000.0 <= T][-1]
    a = P(1, [[0, "show", "slides"], [1050000, "big", "none"], [9980000, "show", "slides"], [20800000, "big", "none"]])
    b = P(2, [[0, "big", "none"]])
    log = [{"t": 10000, "type": "view", "val": 1}, {"t": 20000, "type": "view"}]
    pl = T.plan([a, b], [(1000, 40000)], log)
    check("plan: the big picture waits for the presenter's page", not [c for c in pl if not c["who"] and any(s == "show" for _, s in c["faces"])]
          and [c["layout"] for c in pl] == ["big2", "show2", "big2"], [(c["layout"], c["n"], [s for _, s in c["faces"]]) for c in pl])
    a.shown = a.shown[:3]                                # its connection is gone: it never hears
    pl = T.plan([a, b], [(1000, 40000)], log)
    check("plan: but not for ever", [c["layout"] for c in pl] == ["big2", "show2", "big2"] and abs(pl[1]["n"] - 13 * 60) < 5, [(c["layout"], c["n"]) for c in pl])


def lag():
    """crosstalk.py on made-up voices: false start out, real words in, a long wait shorter, never while a screen is shown."""
    from factory import crosstalk as X
    rate, n = 48000, 200
    rng = np.random.default_rng(1)

    def voice(spells):
        v = rng.normal(0, 20, n * rate)
        for a, b in spells:
            i = np.arange(int(a * rate), int(b * rate))
            v[i] = 8000 * np.sin(2 * np.pi * 180 * i / rate) * (1 + .3 * np.sin(2 * np.pi * 4 * i / rate))
        return v.astype(np.int16)
    # 0-30 A | 30.5 both start | 32-33 "sorry" | 34-70 B | wait 4 s | 74-100 A | wait 5 s (screen) | 105-150 B | 151-199 A
    lines = [(1, 30, 1, "a"), (30.5, 31.5, 1, "so"), (30.6, 31.6, 2, "I"), (32, 33, 2, "sorry, go ahead"), (34, 70, 2, "b"), (74, 100, 1, "c"), (105, 150, 2, "d"), (151, 199, 1, "e")]
    v = {s: voice([(a, b) for a, b, w, _ in lines if w == s]) for s in (1, 2)}
    said = lambda *a: lines                              # noqa: E731
    mark = lambda **k: [dict({"from": 2, "to": 4, "kind": "false start", "sure": True}, **k)]  # noqa: E731
    screen = lambda t: 100 < t < 105                     # noqa: E731

    def go(marks, hear=said, voices=v):
        return X.look(voices, rate, screen, hear=hear, ask=lambda *a: marks, log=lambda *a: None)
    r = go(mark())
    check("lag: the false start and one wait go", [c[2] for c in r["cuts"]] == ["false start", "wait"], r)
    a, b, _ = r["cuts"][0]
    check("lag: ... between the words, not through them", 30 < a < 30.5 and 33 < b < 34, r["cuts"])
    a, b, _ = r["cuts"][-1]
    check("lag: ... and .7 s of the wait stays", abs((74 - 70) - (b - a) - .7) < .1, r["cuts"])
    check("lag: overlap is small here", r["overlap"] < .02, r["overlap"])
    r = go(mark(sure=False))
    check("lag: a doubtful one is listed, not cut", [c[2] for c in r["cuts"]] == ["wait"] and [c[2] for c in r["doubts"]] == ["false start"], r)
    r = go(mark(**{"to": 5}))
    check("lag: nothing over 15 s", [c[2] for c in r["cuts"]] == ["wait"] and len(r["doubts"]) == 1, r)
    r = go(mark(**{"from": 3}))
    check("lag: nobody's unmarked words go with it", [c[2] for c in r["cuts"]] == ["wait"] and len(r["doubts"]) == 1, r)
    r = go([{"from": 0, "to": 99, "kind": "x", "sure": True}, {"from": "2"}, {"from": 4, "to": 2, "kind": "technical", "sure": True}])
    check("lag: nonsense from Claude is ignored", [c[2] for c in r["cuts"]] == ["wait"] and not r["doubts"], r)

    def broken(*a):
        raise RuntimeError("no words")
    r = go(mark(), hear=broken)
    check("lag: no words, no cuts, and it says so", not r["cuts"] and "no words" in r["failed"], r)
    many = [{"from": 2, "to": 4, "kind": "false start", "sure": True}]
    X_SHARE, X.SHARE = X.SHARE, .01
    r = go(many)
    X.SHARE = X_SHARE
    check("lag: never more than its share of the talk", sum(b - a for a, b, _ in r["cuts"]) <= 2 and r["doubts"], r)
    both = {1: v[1], 2: np.roll(v[1], rate // 5)}
    check("lag: two at once all the time is seen", go([], voices=both)["overlap"] > .5)
    quiet = {1: v[1], 2: (v[1] * .05 + rng.normal(0, 20, n * rate)).astype(np.int16)}
    check("lag: a voice leaking into another microphone is not overlap", go([], voices=quiet)["overlap"] < .05, go([], voices=quiet)["overlap"])
    check("lag: the cuts come out of the spans", T.without([(0, 1000), (2000, 5000)], [(300, 400), (2500, 3000)]) == [(0, 300), (400, 1000), (2000, 2500), (3000, 5000)])


def layouts():
    js = open(os.path.join(os.path.dirname(__file__), "..", "..", "docs", "assets", "js", "overlays.js"), encoding="utf-8").read()
    js = js[js.index("var OV_TEAM"):]
    for name, l in T.LAYOUTS.items():
        if name.endswith("1"):
            continue
        row = re.search(name + r": \{(.*)", js).group(1)
        spots = json.loads(re.search(r"(?:faces|panels): (\[\[.*?\]\])", row).group(1))
        rect = re.search(r"rect: (\[.*?\])", row)
        check("layout %s is the recorder's" % name, [list(s) for s in l["spots"]] == spots and (not rect or list(l["rect"]) == json.loads(rect.group(1))))


class Drive:
    """Folders of a real directory, as gdrive.Drive shows them."""

    def __init__(self, top):
        self.root = top

    def children(self, fid, folders_only=False):
        out = []
        for n in sorted(os.listdir(fid)):
            p = os.path.join(fid, n)
            if os.path.isdir(p) or not folders_only:
                out.append({"id": p, "name": n, "size": os.path.getsize(p), "md5Checksum": None if os.path.isdir(p) else str(os.path.getsize(p)) + n})
        return out

    def text(self, fid):
        return open(fid, encoding="utf-8").read()

    def folder(self, parent, name):
        os.makedirs(os.path.join(parent, name), exist_ok=True)
        return os.path.join(parent, name)

    def download(self, fid, dest, size=0, note=None):
        return shutil.copy(fid, dest)

    def upload(self, path, parent, name=None, log=None):
        return shutil.copy(path, os.path.join(parent, name or os.path.basename(path)))


class Sorter:
    def __init__(self):
        self.st = {"items": {}}

    def load(self, slug):
        return self.st

    def save(self, slug, st):
        self.st = json.loads(json.dumps(st))


def part(top, seat, name, freq, colour, log, silent=False):
    """A 12 s part whose file starts seat * 0.7 s after T0: a beep and a white flash on every whole second of the room."""
    d = os.path.join(top, "seat-%d (x)" % seat)
    os.makedirs(d)
    late = seat * .7
    r = media.run([media.tool("ffmpeg"), "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=%s:s=1920x1080:r=60:d=12" % colour, "-f", "lavfi", "-i",
                   "aevalsrc='%s*sin(2*PI*%d*t)*lt(mod(t+%.3f,1),.2)':s=48000:d=12" % (0 if silent else .4, freq, late), "-vf",
                   "drawbox=c=white:t=fill:enable='lt(mod(t+%.3f,1),.12)'" % late, "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac",
                   os.path.join(d, name + ".mp4")])
    assert r.returncode == 0, r.stderr
    tl = dict(notes(seat, name, T0 + late * 1000, 12, wrong=seat * 12345.0, log=log), start_at=T0 + 3000, team=[{"seat": 1, "name": "Ann"}, {"seat": 2, "name": "Bob"}])
    json.dump(tl, open(os.path.join(d, "timeline.json"), "w"))
    json.dump({"event": {"slug": "x2027", "label": "Conf42 X 2027"}, "talk": {"k": "ann_bob", "names": ["Ann", "Bob"], "title": "T"}, "status": "complete",
               "part": {"seat": seat}, "files": {"video": {"name": name + ".mp4"}}}, open(os.path.join(d, "talk.json"), "w"))


def whole():
    from PIL import Image
    top = tempfile.mkdtemp(prefix="together-test-")
    T.overlay.render = lambda slug, kind, dest, d=None: Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)).save(dest) or dest
    log = [{"t": T0 + 3000, "type": "start"}, {"t": T0 + 11000, "type": "stop"}]
    take = os.path.join(top, "_parts", "x2027", "abcdef0123", "take-1")
    os.makedirs(take)
    part(take, 1, "Ann", 500, "0x2040a0", log)
    s = Sorter()
    t = T.Together(Drive(top), s, log=lambda *a: None)
    t.run()
    rec = s.st["teams"]["abcdef0123/take-1"]
    check("one part: waits for Bob, and says so", rec["status"] == "waiting" and rec["missing"] == ["Bob"], rec)
    check("a waiting team owns its talk", T.waiting_talks(s.st["teams"]) == {"Ann & Bob"})
    rec["since"] = "2020-01-01"
    check("after two days it is a problem", any("still waits for Bob" in i["t"] for i in problems.items("x2027", {}, s.st, {})))
    part(take, 2, "Bob", 900, "0xa04020", log)
    t.run()
    rec = s.st["teams"]["abcdef0123/take-1"]
    check("both parts: joined", rec["status"] == "joined" and not t.failed, (rec, t.failed))
    ups = os.listdir(os.path.join(top, "x2027")) if os.path.isdir(os.path.join(top, "x2027")) else []
    check("one ordinary upload", len(ups) == 1, ups)
    if ups:
        up = os.path.join(top, "x2027", ups[0])
        info = json.load(open(os.path.join(up, "talk.json"), encoding="utf-8"))
        check("... that says whose it is", info["talk"]["k"] == "ann_bob" and info["team"]["names"] == ["Ann", "Bob"] and info["status"] == "complete")
        f = os.path.join(up, info["files"]["video"]["name"])
        import subprocess
        a = np.frombuffer(subprocess.run([media.tool("ffmpeg"), "-v", "error", "-i", f, "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
        v = np.frombuffer(subprocess.run([media.tool("ffmpeg"), "-v", "error", "-i", f, "-vf", "scale=192:108", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                                         capture_output=True).stdout, np.uint8).reshape(-1, 108, 192)
        on, seen = {}, {}
        for q, x in ((500, 49), (900, 143)):
            i = np.arange(4 * 48000 - 9600, 4 * 48000 + 9600)
            e = np.abs(np.convolve(a[i] * np.exp(-2j * np.pi * q * i / 48000), np.ones(480) / 480, "same"))
            on[q] = (np.argmax(e > e.max() / 2) - 9600) / 48
            b = v[228:253, 50:58, x - 4:x + 4].mean(axis=(1, 2))
            seen[q] = (np.argmax(b > (b.min() + b.max()) / 2) - 12) * 1000 / 60
        check("the beeps meet: %s ms" % {k: round(x) for k, x in on.items()}, max(abs(x) for x in on.values()) < 40)
        check("the flashes meet: %s ms" % {k: round(x) for k, x in seen.items()}, max(abs(x) for x in seen.values()) < 40)
    before = len(ups)
    t.run()
    check("the next pass does nothing", len(os.listdir(os.path.join(top, "x2027"))) == before)
    # the same talk with a stretch taken out: shorter by just that, sound and picture still together
    rec = s.st["teams"]["abcdef0123/take-1"]
    rec.update(status="waiting", parts=[], again=1)
    look = T.crosstalk.look
    T.crosstalk.look = lambda *a, **k: {"overlap": .01, "cuts": [(1.5, 3.5, "false start")], "doubts": [], "failed": None}
    t.check = {}
    t.run()
    rec = s.st["teams"]["abcdef0123/take-1"]
    check("a cut talk is joined, and the list has no words", rec["status"] == "joined" and set(rec["lag"]["cuts"][0]) == {"at", "len", "kind", "T"}, rec)
    new = [u for u in os.listdir(os.path.join(top, "x2027")) if u not in ups]
    check("... as an upload of its own, so the intake takes it", len(new) == 1, new)
    if new:
        up = os.path.join(top, "x2027", new[0])
        f = os.path.join(up, json.load(open(os.path.join(up, "talk.json"), encoding="utf-8"))["files"]["video"]["name"])
        import subprocess
        a = np.frombuffer(subprocess.run([media.tool("ffmpeg"), "-v", "error", "-i", f, "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
        v = np.frombuffer(subprocess.run([media.tool("ffmpeg"), "-v", "error", "-i", f, "-vf", "scale=192:108", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                                         capture_output=True).stdout, np.uint8).reshape(-1, 108, 192)
        check("... 2 s shorter (8.4 before): %.2f s" % (len(a) / 48000), abs(len(a) / 48000 - 6.4) < .1 and abs(len(v) / 60 - 6.4) < .1, len(v))
        i = np.arange(4 * 48000 - 9600, 4 * 48000 + 9600)
        on = [np.argmax((e := np.abs(np.convolve(a[i] * np.exp(-2j * np.pi * q * i / 48000), np.ones(480) / 480, "same"))) > e.max() / 2) / 48 - 200 for q in (500, 900)]
        seen = [(np.argmax((b := v[228:253, 50:58, x - 4:x + 4].mean(axis=(1, 2))) > (b.min() + b.max()) / 2) - 12) * 1000 / 60 for x in (49, 143)]
        check("... and still together after the cut: %s ms" % [round(x) for x in on + seen], max(abs(x) for x in on + seen) < 40)
    T.crosstalk.look = lambda *a, **k: {"overlap": .3, "cuts": [], "doubts": [], "failed": None}
    rec.update(status="waiting", parts=[])
    t.run()
    rec = s.st["teams"]["abcdef0123/take-1"]
    check("too much at once: held", rec["status"] == "held" and "30%" in rec["reason"], rec)
    T.crosstalk.look, t.check = look, None
    two = os.path.join(top, "_parts", "x2027", "abcdef0123", "take-2")
    os.makedirs(two)
    part(two, 1, "Ann", 500, "0x2040a0", log)
    part(two, 2, "Bob", 900, "0xa04020", log, silent=True)
    t.run()
    rec = s.st["teams"]["abcdef0123/take-2"]
    check("a silent microphone is held, not shipped", rec["status"] == "held" and "Bob" in rec["reason"], rec)
    check("... and it is in the problems pill", any("held" in i["t"] for i in problems.items("x2027", {}, s.st, {})))
    print("(left for the system to clear: %s)" % top)


if __name__ == "__main__":
    clocks(), screens(), late_presenter(), lag(), layouts(), whole()
    print("\n%s" % ("FAILED: " + "; ".join(FAILS) if FAILS else "all good"))
    sys.exit(1 if FAILS else 0)
