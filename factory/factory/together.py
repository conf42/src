"""A talk recorded together on conf42.com/record/team (Marek 2026-12-30): 2 to 4 speakers, each at home, talking in a
call. Every page recorded its OWN speaker, so nothing of the call is in any file; here the parts become one talk.

    Auto upload/_parts/<event>/<room>/take-<n>/seat-<n> (<time>)/{<video>.mp4, <slides>.pdf, talk.json, timeline.json}

join() lines the parts up, lays them into the shared layout and mixes the voices; Together.run() then puts ONE ordinary
upload into Auto upload/<event>/ and the intake takes it from there like any other talk (it runs right after this).

Lining up - by clocks, never by what was heard over the call. Every page compared its clock with the room's (timeline
"offsets": [page ms, difference, round trip]) and noted which moment of its file is which moment of its clock ("clock":
[us of sound, page ms]). Two straight lines, so each moment of the talk has one place in each file; slow drift between
computers is in the slope. The files' own notes ("shown") say when each switched between its two pictures:
    show - its slides or screen in the window + its face in the circle
    big  - its camera, full frame
Nobody ever shows at the same time as somebody else, so the picture of the talk follows from the files themselves.

The room's marks (timeline "log"): start (everything before it - ready, the claps, 3-2-1 - is left out), pause / resume
(cut out), view (whose turn), page, stop.

Guardrails: a part missing, a part without clock notes or a silent microphone = nothing is joined, and the event's
problems pill says who and what. Somebody who dropped out for a while: the layout closes up to the people who are there.

    python -m factory together <folder with seat*/ parts> <event short_url> <out.mp4>      (by hand, from local files)
"""
import concurrent.futures
import datetime
import json
import math
import os
import re
import shutil
import subprocess
import tempfile

from . import crosstalk, media, overlay

FPS, RATE, HOP = 60, 48000, 480                          # HOP: the voices are weighed every 10 ms
CHUNK = 60 * FPS                                         # the picture is made in pieces of a minute at most: each piece
                                                         # finds its place in the files again, so drift never adds up
HOLD = 3000                                              # ms: how long a presenter's page may take to hear "Big picture"
FADE = .25                                               # one short, quiet transition between two layouts
WINDOW = (373.1, 203.75, 1532.9, 862.25)                 # where a part's file has its slides (overlays.js 'default') ...
CIRCLE = (188, 188, 159)                                 # ... its face ...
FRAME = (84.87, 47.74, 1750.26, 984.52)                  # ... and its camera while it shows nothing ('no-facecam')
# the same numbers as OV_TEAM in docs/assets/js/overlays.js (tests/test_together.py compares them)
LAYOUTS = {
    "show1": {"kind": "default", "rect": WINDOW, "spots": [CIRCLE]},
    "show2": {"rect": (336.66, 360.95, 1246.68, 701.25), "spots": [(214.5, 214.5, 164.3), (1705.5, 214.5, 164.3)]},
    "show3": {"rect": WINDOW, "spots": [(187, 166, 126), (187, 466, 126), (187, 766, 126)]},
    "show4": {"rect": (336.66, 360.95, 1246.68, 701.25), "spots": [(168, 200, 140), (1752, 200, 140), (168, 536, 140), (1752, 536, 140)]},
    "big1": {"kind": "no-facecam", "spots": [FRAME]},
    "big2": {"spots": [(52, 250, 890, 750), (978, 250, 890, 750)]},
    "big3": {"spots": [(40, 40, 589, 960), (665, 40, 590, 960), (1291, 40, 589, 960)]},
    "big4": {"spots": [(80, 34, 862, 470), (978, 34, 862, 470), (80, 540, 862, 470), (978, 540, 862, 470)]},
}


class Held(RuntimeError):
    """This talk must not be joined as it is; the message says why, in words for the problems pill."""


# ---- the clocks -------------------------------------------------------------------------------------------------

def line(points, span):
    """(a, b): y = a + b * x through [(x, y)], b only when the points cover more than `span` (else 1.0 / flat)."""
    import numpy as np
    x, y = np.array([p[0] for p in points], float), np.array([p[1] for p in points], float)
    if len(x) < 6 or x.max() - x.min() < span:
        return None
    b, a = np.polyfit(x - x[0], y, 1)
    return a - b * x[0], b


class Part:
    """One file of one speaker. pos(T) = where the talk's moment T (room's clock, ms) is in this file, in seconds."""

    def __init__(self, video, timeline, seconds=None):
        import numpy as np
        self.video, self.tl = video, timeline
        self.seat, self.name = int(timeline.get("seat") or 0), str(timeline.get("name") or "")
        self.seconds = float(seconds or timeline.get("seconds") or 0)
        clock = [(c[0] / 1000.0, c[1]) for c in timeline.get("clock") or []]     # (file ms, page ms)
        reads = [r for r in timeline.get("offsets") or [] if r[2] is not None]
        who = self.name or "seat %d" % self.seat
        if len(clock) < 2 or not reads:
            raise Held("%s's part has no clock notes, so it cannot be lined up" % who)
        # the room's clock against the page's: the quickest answers are the honest ones
        best = min(r[2] for r in reads)
        if best > 300:
            raise Held("%s's connection to the room was too slow to line the part up (%d ms)" % (who, best))
        good = [r for r in reads if r[2] <= best * 1.5 + 10]
        fit = line([(r[0], r[1]) for r in good], 600e3)
        off = (lambda p: fit[0] + fit[1] * p) if fit and abs(fit[1]) < 3e-4 else (lambda p, o=float(np.median([r[1] for r in good])): o)
        # the file against the page's clock: a note can only be written late, never early, so the earliest ones count
        late = [(f, p + off(p) - f) for f, p in clock]
        if late[-1][0] - late[0][0] > 300e3:             # minutes long: the least late note of each stretch, then a line
            step, bins = (late[-1][0] - late[0][0]) / max(6, min(20, len(late) // 6)), {}
            for f, d in late:
                k = int((f - late[0][0]) / step)
                if k not in bins or d < bins[k][1]:
                    bins[k] = (f, d)
            pts = list(bins.values())
            m = line(pts, 200e3)
        else:
            m = None
        if m and abs(m[1]) < 1e-3:
            self.a, self.b = m[0], 1.0 + m[1]            # T = a + b * file ms
            self.rough = max(abs(d - (m[0] + m[1] * f)) for f, d in pts)
        else:
            self.a, self.b = min(d for _, d in late), 1.0
            self.rough = float(np.percentile([d - self.a for _, d in late], 50))
        self.best_trip = best
        self.shown = sorted([(s[0] / 1e6, s[1], s[2]) for s in timeline.get("shown") or []]) or [(0.0, "big", "none")]
        self.t0, self.t1 = self.at(0), self.at(self.seconds)

    def at(self, sec):
        return self.a + self.b * sec * 1000.0

    def pos(self, T):
        return (T - self.a) / self.b / 1000.0

    def scene(self, T):
        p, cur = self.pos(T) + .001, self.shown[0][1:]
        for s, name, src in self.shown:
            if s > p:
                break
            cur = (name, src)
        return "show" if cur[0] == "show" and cur[1] != "none" else "big"


# ---- the plan: what is on screen when ----------------------------------------------------------------------------

def marks(parts):
    """The room's log of this take: the longest one any part brought."""
    logs = [p.tl.get("log") or [] for p in parts]
    return sorted(max(logs, key=len) if logs else [], key=lambda m: m["t"])


def kept(parts, log):
    """[(from, to)] in the room's ms: the talk without what came before the start, the pauses and what came after."""
    start = next((m["t"] for m in log if m["type"] == "start"), None) or max(int(p.tl.get("start_at") or 0) for p in parts)
    end = max(p.t1 for p in parts)
    stop = next((m["t"] for m in log if m["type"] == "stop"), None)
    if stop:
        end = min(end, stop + 400)
    if not start or end - start < 1000:
        raise Held("no start mark, or nothing after it")
    out, at, paused = [], start, None
    for m in log:
        if m["type"] == "pause" and paused is None and m["t"] > at:
            paused = m["t"]
        elif m["type"] == "resume" and paused is not None:
            out.append((at, min(paused, end)))
            at, paused = m["t"], None
    out.append((at, min(paused, end) if paused else end))
    return [(a, b) for a, b in out if b - a > 100]


def without(spans, cuts):
    """The spans less the cuts [(from, to)], all in the room's ms."""
    for x, y in cuts:
        spans = [s for a, b in spans for s in ([(a, b)] if y <= a or x >= b else [(a, x), (y, b)]) if s[1] - s[0] > 100]
    return spans


def lag(parts, spans, pieces, room, voices, opts, log):
    """crosstalk.look() on this talk, in the room's time: (spans without the cuts, its report)."""
    starts, at = [], 0.0
    for c in pieces:
        starts.append(at)
        at += c["n"] / FPS

    def when(sec):                                       # a second of the talk -> the room's ms
        i = max(k for k, s in enumerate(starts) if s <= sec + 1e-6)
        return pieces[i]["T"] + (sec - starts[i]) * 1000.0

    def screen(sec):
        T = when(sec)
        c = pieces[max(k for k, s in enumerate(starts) if s <= sec + 1e-6)]
        src = [s[2] for s in c["who"].shown if s[0] <= c["who"].pos(T) + .001] if c["who"] else []
        return bool(src) and src[-1] == "screen"
    rep = crosstalk.look(voices, RATE, screen, model=opts.get("model") or "base", claude=opts.get("claude"), log=log,
                         **{k: opts[k] for k in ("hear", "ask") if k in opts})
    if rep["overlap"] > crosstalk.TOO_MUCH and not opts.get("anyway"):
        raise Held("two people talk at once for %d%% of the talk - the call's lag needs a look" % round(100 * rep["overlap"]))
    cuts, gone, out = [], 0.0, {"overlap": rep["overlap"], "cuts": [], "doubts": [], "failed": rep["failed"]}
    for a, b, kind in rep["cuts"]:
        A, B = when(a), when(b)
        # not across a pause (there the two ends are far apart in the room), and not what Marek wants back
        if abs((B - A) - (b - a) * 1000) > 50 or any(A - 1500 < t < B + 1500 for t in opts.get("keep") or []):
            continue
        cuts.append((A, B))
        out["cuts"].append({"at": round(a - gone, 1), "len": round(b - a, 1), "kind": kind, "T": round((A + B) / 2)})
        gone += b - a
    for a, b, kind in rep["doubts"]:
        before = sum(c[1] - c[0] for c in rep["cuts"] if c[1] <= a)
        out["doubts"].append({"at": round(a - before, 1), "len": round(b - a, 1), "kind": kind})
    return without(spans, cuts), out


def plan(parts, spans, log):
    """The picture in pieces: [{"n": frames, "layout", "who": presenter or None, "faces": [(part, scene)], "T": ms}].
    Everything is counted in whole frames, sound included, so the two can never come apart."""
    seats = sorted({p.seat for p in parts})
    views = [(m["t"], int(m.get("val") or 0)) for m in log if m["type"] == "view"]

    def state(T):
        here = []
        for s in seats:
            p = next((p for p in parts if p.seat == s and p.t0 + 60 <= T <= p.t1 - 60), None)
            if p:
                here.append((p, p.scene(T)))
        if not here:
            return None
        want = next((v for t, v in reversed(views) if t <= T), 0)
        showing = [p for p, s in here if s == "show"]
        who = next((p for p in showing if p.seat == want), None)
        if not who and want and showing:                 # the next one's page is not there yet: the last one stays on
            who = showing[0]
        if not who and not want and showing:             # big picture pressed by somebody else: the presenter's page hears
            since = max([t for t, _ in views if t <= T], default=None)      # it up to a second later, and its file is still
            if since is not None and T - since < HOLD:                      # on the slides until then: so is the talk
                who = showing[0]
            else:                                        # its own press reaches the log a frame or two after its picture
                who = next((p for p in showing if any(v == p.seat and 0 < t - T < 500 for t, v in views)), None)
        return {"who": who, "faces": here, "layout": ("show" if who else "big") + str(len(here))}

    out, ms = [], 1000.0 / FPS
    for a, b in spans:
        total = int((b - a) / ms)
        edges = {0, total}
        for p in parts:                                  # every moment something may change
            edges |= {round((t - a) / ms) for t in [p.at(s[0]) for s in p.shown] + [p.t0 + 60, p.t1 - 60]}
        edges |= {round((t + d - a) / ms) for t, v in views for d in ((0, -500) if v else (0, HOLD))}
        edges = sorted(e for e in edges if 0 <= e <= total)
        for e, f in zip(edges, edges[1:]):
            st = state(a + (e + .5) * ms) or {"who": None, "faces": [], "layout": None}
            key = (st["layout"], id(st["who"]), [(id(p), s) for p, s in st["faces"]])
            if out and out[-1]["key"] == key and out[-1]["span"] == a:
                out[-1]["n"] += f - e
            else:
                out.append(dict(st, key=key, span=a, T=a + e * ms, n=f - e))
    if any(not c["faces"] for c in out):                 # nobody there at all: that stretch is no talk
        out = [c for c in out if c["faces"]]
    if len(out) > 1 and out[0]["n"] <= 12 and not out[0]["who"] and any(s == "show" for _, s in out[0]["faces"]):
        out = out[1:]                                    # the very first frames, a page still turning to the big picture
    done = []
    for c in out:
        while c["n"] > CHUNK * 1.2:                      # minutes on one layout: in pieces
            done.append(dict(c, n=CHUNK))
            c = dict(c, T=c["T"] + CHUNK * ms, n=c["n"] - CHUNK)
        done.append(c)
    return done


# ---- the picture ----------------------------------------------------------------------------------------------------

def even(v):
    return max(2, int(round(v / 2.0)) * 2)


def fit(src, w, h):
    """The middle of src (x, y, w, h) in the shape w : h, as whole even numbers."""
    x, y, sw, sh = src
    cw, ch = (sw, sw * h / w) if sw / sh < w / h else (sh * w / h, sh)
    return even(cw), even(ch), int(x + (sw - cw) / 2), int(y + (sh - ch) / 2)


def picture(c, ov, dest, last=None):
    """One piece of the talk as raw H.264: the faces, the window over them, the overlay with its holes on top."""
    lay = LAYOUTS[c["layout"]]
    cmd = [media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y"]
    g, cur = ["color=c=black:s=1920x1080:r=%d:d=%.4f,format=yuv420p[k0]" % (FPS, c["n"] / FPS + .2)], "k0"
    steady = "fps=%d:start_time=0,tpad=stop_mode=clone:stop_duration=2,setpts=N/%d/TB" % (FPS, FPS)
    for i, (p, scene) in enumerate(c["faces"]):
        cmd += ["-ss", "%.6f" % max(0, p.pos(c["T"])), "-t", "%.4f" % (c["n"] / FPS + .5), "-i", p.video]
        s = lay["spots"][i]
        x, y, w, h = (s[0] - s[2], s[1] - s[2], 2 * s[2], 2 * s[2]) if len(s) == 3 else s
        x, y, w, h = int(x) - int(x) % 2, int(y) - int(y) % 2, even(w + 3), even(h + 3)
        r = CIRCLE[2] - 1.5
        kx, ky = (1, 1) if len(s) == 3 else (w / math.hypot(w, h), h / math.hypot(w, h))   # a panel: what fits inside the
        src = FRAME if scene == "big" else (CIRCLE[0] - r * kx, CIRCLE[1] - r * ky, 2 * r * kx, 2 * r * ky)   # circle, no ring
        both = p is c["who"]
        g.append("[%d:v]%s%s" % (i, steady, ",split=2[w][f%d]" % i if both else "[f%d]" % i))
        g.append("[f%d]crop=%d:%d:%d:%d,scale=%d:%d:flags=bicubic:out_range=tv,format=yuv420p[a%d]" % ((i,) + fit(src, w, h) + (w, h, i)))
        g.append("[%s][a%d]overlay=%d:%d[k%d]" % (cur, i, x, y, i + 1))
        cur = "k%d" % (i + 1)
    if c["who"]:                                         # the window a little larger than its hole: nothing of the
        k, (rx, ry) = lay["rect"][2] / WINDOW[2], lay["rect"][:2]            # part's own overlay shows at its edge
        w, h = even(1536 * k), even(864 * k)
        g.append("[w]crop=1536:864:372:202,scale=%d:%d:flags=bicubic:out_range=tv,format=yuv420p[win]" % (w, h))
        g.append("[%s][win]overlay=%d:%d[kw]" % (cur, round(rx + (372 - WINDOW[0]) * k), round(ry + (202 - WINDOW[1]) * k)))
        cur = "kw"
    n = len(c["faces"])
    cmd += ["-i", ov]
    g.append("[%d:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[ov]" % n)
    g.append("[%s][ov]overlay=0:0:format=yuv420[o]" % cur)
    cur = "o"
    if last:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(FADE + .1), "-i", last]
        g.append("[%d:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,fade=out:st=0:d=%s:alpha=1[was]" % (n + 1, FADE))
        g.append("[o][was]overlay=0:0:format=yuv420:eof_action=pass[x]")
        cur = "x"
    r = media.run(cmd + ["-filter_complex", ";".join(g), "-map", "[%s]" % cur, "-an", "-frames:v", str(c["n"]), "-c:v", "libx264",
                         "-preset", "veryfast", "-crf", "18", "-maxrate", "6M", "-bufsize", "12M", "-bf", "0", "-g", str(2 * FPS),
                         "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                         "-color_range", "tv", "-f", "h264", dest])
    if r.returncode or not os.path.exists(dest) or not os.path.getsize(dest):
        raise RuntimeError("a piece of the picture failed: " + (r.stderr or "")[-400:])
    return dest


def last_frame(piece, n, dest):
    r = media.run([media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", "-r", str(FPS), "-f", "h264", "-i", piece, "-vf",
                   "select=gte(n\\,%d),scale=in_color_matrix=bt709:in_range=tv" % (n - 1), "-frames:v", "1", dest])
    return dest if r.returncode == 0 and os.path.exists(dest) else None


# ---- the voices -----------------------------------------------------------------------------------------------------

def tracks(parts, pieces, tmp):
    """One track per speaker, exactly as long as the picture, cut at the same places: {seat: int16 on disk}."""
    import numpy as np
    total = sum(c["n"] for c in pieces) * RATE // FPS
    raw, out, xf = {}, {}, RATE // 100
    for i, p in enumerate(parts):
        f = os.path.join(tmp, "voice%d.raw" % i)
        r = media.run([media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", "-i", p.video, "-map", "0:a:0", "-ac", "1",
                       "-ar", str(RATE), "-af", "aresample=async=1:first_pts=0", "-f", "s16le", f])
        if r.returncode or not os.path.exists(f) or not os.path.getsize(f):
            raise Held("%s's part has no sound" % p.name)
        raw[id(p)] = np.memmap(f, dtype=np.int16, mode="r")
    up = np.linspace(0, 1, xf, dtype=np.float32)
    for seat in sorted({p.seat for p in parts}):
        t = np.memmap(os.path.join(tmp, "seat%d.raw" % seat), dtype=np.int16, mode="w+", shape=(total,))
        at = 0
        for c in pieces:
            n = c["n"] * RATE // FPS
            p = next((p for p, _ in c["faces"] if p.seat == seat), None)
            for k in range(0, n, 10 * RATE):             # its place in the file is looked up again every 10 seconds
                m = min(10 * RATE, n - k)
                if not p:
                    continue
                s = int(round(p.pos(c["T"] + k * 1000.0 / RATE) * RATE)) - xf
                src, buf = raw[id(p)], np.zeros(m + xf, np.float32)
                a, b = max(0, s), min(len(src), s + m + xf)
                if b > a:
                    buf[a - s:b - s] = src[a:b]
                lo = at + k - xf                         # 10 ms of overlap with what is there: no clicks at a cut
                if lo >= 0:
                    t[lo:lo + xf] = (t[lo:lo + xf] * (1 - up) + buf[:xf] * up).astype(np.int16)
                t[at + k:at + k + m] = buf[xf:].astype(np.int16)
            at += n
        out[seat] = t
    return out, total


def mix(voices, total, names, dest):
    """The voices levelled one by one, then shared out like a sound engineer would: whoever speaks is open, the others'
    microphones go down by as much as they are quieter - so a voice that leaks into another microphone does not come
    twice. Returns the flags. A microphone that never carried its speaker's voice: Held."""
    import numpy as np
    seats, hops = sorted(voices), total // HOP
    rms = np.zeros((len(seats), hops), np.float32)
    for i, s in enumerate(seats):
        for a in range(0, hops, 6000):
            b = min(hops, a + 6000)
            x = voices[s][a * HOP:b * HOP].astype(np.float32).reshape(-1, HOP) / 32768
            rms[i, a:b] = np.sqrt((x * x).mean(axis=1) + 1e-12)
    flags, gain = [], np.ones(len(seats), np.float32)
    for i, s in enumerate(seats):                        # each voice's own level, where it is the loudest one
        own = rms[i][(rms[i] >= rms.max(axis=0)) & (rms[i] > .002)]
        if len(own) < 100 and (rms[i] > .002).sum() < 100:
            raise Held("%s's microphone is silent" % names.get(s, "seat %d" % s))
        level = np.sqrt((np.sort(own)[len(own) // 2:] ** 2).mean()) if len(own) >= 100 else .1
        gain[i] = np.clip(.1 / level, .25, 4)
        if len(own) < 100:
            flags.append("%s hardly speaks, or is much quieter than the others - check the sound" % names.get(s, "seat %d" % s))
    power = (rms * gain[:, None]) ** 2
    hold = np.empty_like(power)                          # opens at once, closes over a third of a second
    cur = power[:, 0]
    fall = np.float32(np.exp(-HOP / RATE / .12))
    for h in range(hops):
        cur = np.maximum(power[:, h], cur * fall)
        hold[:, h] = cur
    share = np.maximum(np.sqrt(hold / (hold.sum(axis=0) + 1e-9)), .06) * gain[:, None]
    p = subprocess.Popen([media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "1",
                          "-i", "-", "-af", "alimiter=limit=0.9:level=0", "-c:a", "aac", "-b:a", "192k", dest], stdin=subprocess.PIPE)
    for a in range(0, total, RATE * 20):
        b = min(total, a + RATE * 20)
        grid, y = np.arange(a, b), np.zeros(b - a, np.float32)
        for i, s in enumerate(seats):
            lo, hi = max(0, a // HOP - 2), min(hops, b // HOP + 3)
            y += voices[s][a:b] / np.float32(32768) * np.interp(grid, np.arange(lo, hi) * HOP + HOP // 2, share[i, lo:hi]).astype(np.float32)
        p.stdin.write(y.astype(np.float32).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("the sound could not be written")
    return flags


# ---- one talk ---------------------------------------------------------------------------------------------------------

def join(parts, slug, dest, tmp, overlays=None, log=print, workers=2, check=None):
    """The parts of one take -> dest (1080p60 mp4). Returns {"seconds", "flags", "order": seats in the order they first
    showed something, "layouts", "lag"}. check: options for the lag check (crosstalk.py), None = leave it out. Raises Held
    when a person has to look first."""
    room = marks(parts)
    spans = kept(parts, room)
    pieces = plan(parts, spans, room)
    if not pieces:
        raise Held("the parts do not overlap")
    names, flags, checked = {p.seat: p.name for p in parts}, [], None
    if check is not None and len({p.seat for p in parts}) > 1:
        first = os.path.join(tmp, "first")               # the voices once as they are, then again without the cuts
        os.makedirs(first, exist_ok=True)
        spans, checked = lag(parts, spans, pieces, room, tracks(parts, pieces, first)[0], check, log)
        pieces = plan(parts, spans, room)
        if checked["failed"]:
            flags.append("not checked for people talking over each other (%s)" % checked["failed"])
    if not any(m["type"] == "stop" for m in room):
        flags.append("the room's notes end before the stop - check the end of the talk")
    for s in sorted(names):
        gone = sum(c["n"] for c in pieces if s not in [p.seat for p, _ in c["faces"]]) / FPS
        if gone > 10:
            flags.append("%s is missing for %d:%02d of the talk" % (names[s], gone // 60, gone % 60))
    layouts = sorted({c["layout"] for c in pieces})
    ovs = dict(overlays or {})
    for l in layouts:
        if l not in ovs:
            ovs[l] = overlay.render(slug, LAYOUTS[l].get("kind", l), os.path.join(tmp, l + ".png"))
    log("together: %d parts, %d pieces, layouts %s" % (len(parts), len(pieces), ", ".join(layouts)))
    voices, total = tracks(parts, pieces, tmp)
    sound = os.path.join(tmp, "voices.m4a")
    flags += mix(voices, total, names, sound)
    files = [os.path.join(tmp, "p%05d.h264" % i) for i in range(len(pieces))]
    futures = []

    def one(i):
        last = None
        if i and (pieces[i]["layout"], pieces[i]["span"]) != (pieces[i - 1]["layout"], pieces[i - 1]["span"]) and pieces[i]["n"] > FADE * FPS:
            futures[i - 1].result()                      # always started earlier, so this can never wait for itself
            last = last_frame(files[i - 1], pieces[i - 1]["n"], os.path.join(tmp, "last%05d.png" % i))
        return picture(pieces[i], ovs[pieces[i]["layout"]], files[i], last)
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for i in range(len(pieces)):
            futures.append(ex.submit(one, i))
        try:
            for f in futures:
                f.result()
        except Exception:
            ex.shutdown(cancel_futures=True)
            raise
    whole = os.path.join(tmp, "picture.h264")
    with open(whole, "wb") as out:
        for f in files:
            with open(f, "rb") as x:
                shutil.copyfileobj(x, out, 8 << 20)
            os.remove(f)
    r = media.run([media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", "-r", str(FPS), "-f", "h264", "-i", whole, "-i", sound,
                   "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", dest])
    want = sum(c["n"] for c in pieces) / FPS
    bad = "ffmpeg: " + r.stderr[-300:] if r.returncode else media.verify(dest, want)
    if bad:
        raise RuntimeError("the joined video is not right: " + bad)
    order = []
    for c in pieces:
        if c["who"] and c["who"].seat not in order:
            order.append(c["who"].seat)
    return {"seconds": round(want, 1), "flags": flags, "order": order, "layouts": layouts, "lag": checked,
            "lined_up": {p.name: {"trip_ms": round(p.best_trip), "rough_ms": round(p.rough, 1), "drift_ppm": round((p.b - 1) * 1e6)} for p in parts}}


def one_deck(decks, dest):
    """The speakers' decks as one PDF, in the order they first showed them."""
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    for d in decks:
        for page in PdfReader(d).pages:
            w.add_page(page)
    with open(dest, "wb") as f:
        w.write(f)
    return dest


# ---- the Drive side -----------------------------------------------------------------------------------------------------

def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


class Together:
    """Together(drive, sorter).run(slugs), before the intake. The state is in intake.json under "teams":
    {"<room>/take-<n>": {"talk", "names", "status": waiting | joined | held | replaced, "reason", "missing", "since"}}."""

    def __init__(self, drive, sorter, log=print, dry_run=False, workers=2, check=None):
        self.d, self.sorter, self.log, self.dry_run, self.workers, self.check = drive, sorter, log, dry_run, workers, check
        self.failed = []

    def run(self, slugs=None):
        top = next((f for f in self.d.children(self.d.root, folders_only=True) if f["name"] == "_parts"), None)
        for evf in self.d.children(top["id"], folders_only=True) if top else []:
            slug = evf["name"]
            if slugs and slug not in slugs:
                continue
            st = self.sorter.load(slug)
            teams = st.setdefault("teams", {})
            try:
                for room in self.d.children(evf["id"], folders_only=True):
                    self.room(slug, room, teams)
            except Exception as e:                       # noqa: BLE001 - one team must not stop the pass
                self.failed.append("%s, a team recording: %s: %s" % (slug, type(e).__name__, str(e)[:300]))
            if not self.dry_run and teams:
                self.sorter.save(slug, st)

    def room(self, slug, room, teams):
        """Only the newest take counts: a team that records again replaces what it had."""
        takes = sorted((t for t in self.d.children(room["id"], folders_only=True) if re.match(r"take-\d+$", t["name"])),
                       key=lambda t: int(t["name"][5:]))
        for t in takes[:-1]:
            old = teams.get(room["name"] + "/" + t["name"])
            if old and old.get("status") in ("waiting", "held"):
                old.update(status="replaced", reason="a newer take")
        if not takes:
            return
        key, take = room["name"] + "/" + takes[-1]["name"], takes[-1]
        rec = teams.setdefault(key, {"since": now().isoformat(), "status": "waiting"})
        ups = []
        for f in self.d.children(take["id"], folders_only=True):
            files = {x["name"]: x for x in self.d.children(f["id"])}
            try:
                info = json.loads(self.d.text(files["talk.json"]["id"])) if "talk.json" in files else {}
            except ValueError:
                info = {}
            if info.get("part"):
                ups.append((f, files, info))
        done = [u for u in ups if u[2].get("status") == "complete" and "timeline.json" in u[1]]
        have = sorted(u[0]["id"] for u in done)
        if rec["status"] in ("joined", "held") and rec.get("parts") == have:
            return
        lines, seen = [], set()
        for f, files, info in done:                      # the same file sent twice counts once
            v = files.get(((info.get("files") or {}).get("video") or {}).get("name"))
            if v and v.get("md5Checksum") not in seen:
                seen.add(v.get("md5Checksum"))
                lines.append((f, files, info, v, json.loads(self.d.text(files["timeline.json"]["id"]))))
        team = max((l[4].get("team") or [] for l in lines), key=len, default=[])
        missing = [m["name"] for m in team if m["seat"] not in {int(l[4].get("seat") or 0) for l in lines}]
        talk = next((u[2]["talk"] for u in ups if (u[2].get("talk") or {}).get("k")), None) or (ups[0][2].get("talk") if ups else {}) or {}
        rec.update(names=[m["name"] for m in team], k=talk.get("k") or "", talk=" & ".join(talk.get("names") or []) or None)
        if not lines or missing or len({l[4]["seat"] for l in lines}) < 2:
            rec.update(status="waiting", missing=missing or ["everybody else"])
            self.log("together: %s / %s waits for %s" % (slug, key, ", ".join(rec["missing"])))
            return
        rec.update(missing=[], parts=have)
        if self.dry_run:
            self.log("together: %s / %s would be joined (%d parts)" % (slug, key, len(lines)))
            return
        with tempfile.TemporaryDirectory(prefix="together-") as tmp:
            try:
                self.make(slug, key, lines, talk, rec, tmp)
                rec.pop("reason", None)
            except Held as e:
                rec.update(status="held", reason=str(e))
                self.log("together: %s / %s HELD: %s" % (slug, key, e))
            except Exception as e:                       # noqa: BLE001 - tried again next pass
                rec.update(status="waiting", parts=[], reason="%s: %s" % (type(e).__name__, str(e)[:300]))
                self.failed.append("%s, the team recording of %s: %s" % (slug, " & ".join(rec["names"]), rec["reason"]))

    def make(self, slug, key, lines, talk, rec, tmp):
        parts, decks = [], {}
        for i, (f, files, info, v, tl) in enumerate(lines):
            p = os.path.join(tmp, "part%d.mp4" % i)
            self.d.download(v["id"], p, int(v.get("size") or 0), self.log)
            parts.append(Part(p, tl, media.probe(p)["duration"]))
            s = files.get(((info.get("files") or {}).get("slides") or {}).get("name"))
            if s and parts[-1].seat not in decks:
                decks[parts[-1].seat] = self.d.download(s["id"], os.path.join(tmp, "deck%d.pdf" % parts[-1].seat), int(s.get("size") or 0))
        parts.sort(key=lambda p: (p.seat, p.t0))
        out = os.path.join(tmp, "talk.mp4")
        check = None if self.check is None else dict(self.check, anyway=rec.get("anyway"), keep=rec.get("keep"))
        rep = join(parts, slug, out, tmp, log=self.log, workers=self.workers, check=check)
        info = lines[0][2]
        label = (info.get("event") or {}).get("label") or slug
        names = talk.get("names") or rec["names"]
        base = re.sub(r'[\\/:*?"<>|]+', " ", " & ".join(names))[:120] + " - " + label
        files = {"video": {"name": base + ".mp4", "size": os.path.getsize(out), "status": "complete"}}
        shown = [decks[s] for s in rep["order"] if s in decks]
        folder = self.d.folder(self.d.folder(self.d.root, slug), "%s (team %s%s)" % (
            " & ".join(names)[:120], key.replace("/", " "), " again-%d" % rec["again"] if rec.get("again") else ""))   # joined again: a new folder, or the intake calls it done
        self.d.upload(out, folder, base + ".mp4", log=self.log)
        if shown:
            try:
                deck = one_deck(shown, os.path.join(tmp, "deck.pdf"))
                self.d.upload(deck, folder, base + ".pdf", log=self.log)
                files["slides"] = {"name": base + ".pdf", "size": os.path.getsize(deck), "status": "complete"}
            except Exception as e:                       # noqa: BLE001 - a deck that cannot be read never stops the talk
                rep["flags"].append("the decks could not be put into one PDF (%s)" % str(e)[:120])
        # talk.json last: the intake only looks at folders that have one
        new = {"event": info.get("event"), "talk": dict(talk, names=names), "typed": " & ".join(names), "matched": bool(talk.get("k")),
               "meta": {"seconds": rep["seconds"]}, "status": "complete", "files": files, "created_at": now().isoformat(),
               "team": {"key": key, "names": rec["names"], "flags": rep["flags"], "lined_up": rep["lined_up"]}}
        tj = os.path.join(tmp, "talk.json")
        with open(tj, "w", encoding="utf-8") as f:
            json.dump(new, f, indent=1, ensure_ascii=False)
        self.d.upload(tj, folder, "talk.json", log=self.log)
        rec.update(status="joined", at=now().isoformat(), seconds=rep["seconds"], flags=rep["flags"], lined_up=rep["lined_up"], lag=rep["lag"])
        self.log("together: %s / %s joined: %s, %d min" % (slug, key, " & ".join(rec["names"]), rep["seconds"] // 60))


def waiting_talks(teams):
    """The talks a team is recording or that wait for a look: a copy from elsewhere must not slip past them."""
    return {r["talk"] for r in (teams or {}).values() if r.get("status") in ("waiting", "held") and r.get("talk")}


def answer(slug, key, what, times=()):
    """Marek's word on a team recording: "anyway" = join it although they talk over each other a lot; "keep" = put the
    cuts at these times (seconds of the finished video) back. The next pass joins the parts again."""
    from . import intake
    p = os.path.join(intake.REPO_RUNS, slug, "intake.json")
    with open(p, encoding="utf-8") as f:
        st = json.load(f)
    rec = st["teams"][key]
    if what == "anyway":
        rec["anyway"] = True
    elif what == "keep":
        for t in times:
            c = min((rec.get("lag") or {}).get("cuts") or [], key=lambda c: abs(c["at"] - t), default=None)
            if not c or abs(c["at"] - t) > 2:
                raise SystemExit("no cut at %d:%02d" % (t // 60, t % 60))
            rec["keep"] = sorted(set(rec.get("keep") or []) | {c["T"]})
    else:
        raise SystemExit("anyway, or keep <m:ss> ...")
    rec.update(status="waiting", parts=[], again=int(rec.get("again") or 0) + 1)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(st, f, indent=1, ensure_ascii=False, sort_keys=True)
        f.write("\n")


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    top, slug, dest = argv[:3]
    parts = []
    for d in sorted(os.listdir(top)):
        t = os.path.join(top, d, "timeline.json")
        if os.path.exists(t):
            v = next(os.path.join(top, d, f) for f in os.listdir(os.path.join(top, d)) if f.endswith(".mp4"))
            with open(t, encoding="utf-8") as f:
                parts.append(Part(v, json.load(f), media.probe(v)["duration"]))
    with tempfile.TemporaryDirectory(prefix="together-") as tmp:
        print(json.dumps(join(parts, slug, dest, tmp), indent=1, ensure_ascii=False))
    return 0
