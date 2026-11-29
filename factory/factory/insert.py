"""A clip put into a finished talk (Marek 2026-11-29).

A speaker who could not show a demo while recording sends it as its own clip and says where it goes ("right after
slide 8"). The clip cannot go through Descript with the talk: it has no words, so Studio Sound would take its sound
away and the "shorten every gap" edit would cut it to a second. So it goes in AFTER the edit and the loudness pass,
into the finished video, and the transcript and the chapters after that point move on by the clip's length.

Where: two small reference pictures (64x36, grey) of the talk's picture just before and just after the point, taken
from the recording by hand. The finished video is searched for the place where the picture goes from the one to the
other - the edit moves every time in the talk, so a time from the recording would be wrong.

    talks.<k>.insert = {"id": Drive file id of the clip, "name": its file name, "before": ..., "after": ... (PNG file
                        names in _db/factory_runs/<event>/inserts/), "title": the chapter's name}
    -> "at" and "seconds" are added when it is done.

    python -m factory insert-refs <video> <seconds> <out prefix>     the two reference pictures, from a recording
"""
import os
import re
import subprocess

from . import media

W, H = 64, 36


def _grey(video, vf, start=None, dur=None):
    """The video's frames as W x H grey pictures (bytes), through `vf`."""
    cmd = [media.tool("ffmpeg"), "-v", "error"] + (["-ss", "%.3f" % start] if start else []) + (["-t", "%.3f" % dur] if dur else []) + \
          ["-i", video, "-an", "-vf", "%s,scale=%d:%d,format=gray" % (vf, W, H), "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return [raw[i:i + W * H] for i in range(0, len(raw) - W * H + 1, W * H)]


def _png(path):
    from PIL import Image
    return Image.open(path).convert("L").resize((W, H)).tobytes()


def _diff(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / float(W * H)


def refs(video, at, prefix):
    """The two reference pictures around `at` seconds of a recording: 1 s before and 1 s after."""
    from PIL import Image
    out = []
    for name, t in (("before", max(0, at - 1.0)), ("after", at + 1.0)):
        f = _grey(video, "fps=1", t, 1)
        if not f:
            raise RuntimeError("no picture at %.1f s of %s" % (t, video))
        p = "%s_%s.png" % (prefix, name)
        Image.frombytes("L", (W, H), f[0]).save(p)
        out.append(p)
    return out


def locate(video, before_png, after_png, limit=14.0):
    """Seconds into the finished video where the picture goes from `before` to `after`. Raises when no place fits."""
    before, after = _png(before_png), _png(after_png)
    step = 4
    fr = _grey(video, "fps=%d" % step)
    db, da = [_diff(f, before) for f in fr], [_diff(f, after) for f in fr]
    best = None
    for i in range(step, len(fr) - step):
        if not (db[i - 1] < da[i - 1] and da[i] < db[i]):   # the picture changes sides here
            continue
        score = sum(db[i - step:i]) / step + sum(da[i:i + step]) / step
        if best is None or score < best[0]:
            best = (score, i)
    if best is None or best[0] > limit:
        raise RuntimeError("the place for the clip was not found in the finished video (best fit %s)"
                           % ("none" if best is None else "%.1f" % best[0]))
    rough = best[1] / float(step)
    # to the frame: the first one nearer to `after`
    fps = media_fps(video)
    start = max(0, rough - 0.75)
    fine = _grey(video, "fps=%s" % fps, start, 1.5)
    for n, f in enumerate(fine):
        if _diff(f, after) < _diff(f, before):
            return round(start + n / float(fps), 3)
    return rough


def media_fps(video):
    out = media.run([media.tool("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                     "-of", "csv=p=0", video]).stdout.strip().split("/")
    try:
        f = float(out[0]) / float(out[1] if len(out) > 1 else 1)
    except (ValueError, ZeroDivisionError):
        f = 30.0
    return int(round(f)) if 10 <= f <= 120 else 30


def splice(video, clip, at, out):
    """video[0:at] + clip + video[at:], one encode, in the video's own size and frame rate. Returns the clip's length."""
    p = media.probe(video)
    fps, w, h = media_fps(video), p["width"], p["height"]
    length = media.probe(clip)["duration"]
    v = "fps=%d,scale=%d:%d,setsar=1,format=yuv420p" % (fps, w, h)
    a = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    graph = ("[0:v]trim=0:{at},setpts=PTS-STARTPTS,{v}[v0];[0:a]atrim=0:{at},asetpts=PTS-STARTPTS,{a}[a0];"
             "[1:v]setpts=PTS-STARTPTS,{v}[v1];[1:a]asetpts=PTS-STARTPTS,{a}[a1];"
             "[0:v]trim=start={at},setpts=PTS-STARTPTS,{v}[v2];[0:a]atrim=start={at},asetpts=PTS-STARTPTS,{a}[a2];"
             "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]").format(at="%.3f" % at, v=v, a=a)
    part = "%s.%d.part.mp4" % (out, os.getpid())
    r = media.run([media.tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-i", clip, "-filter_complex", graph,
                   "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-g", str(fps * 2),
                   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", part])
    bad = r.stderr[-300:] if r.returncode != 0 else media.verify(part, p["duration"] + length)
    if bad:
        if os.path.exists(part):
            os.remove(part)
        raise RuntimeError("the clip could not be put in: " + bad)
    os.replace(part, out)
    return length


def _t(s):
    h, m, rest = s.strip().replace(".", ",").split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0


def _s(x):
    ms = int(round(x * 1000))
    return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def shift_srt(path, at, by):
    """Every cue from `at` on moves `by` seconds later; a cue across the point ends at it."""
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        blocks = re.split(r"\n\s*\n", f.read().replace("\r\n", "\n").strip())
    out = []
    for b in blocks:
        lines = b.split("\n")
        i = next((k for k, l in enumerate(lines) if "-->" in l), None)
        if i is None:
            continue
        a, z = [_t(x) for x in lines[i].split("-->")]
        if a >= at - 0.05:
            a, z = a + by, z + by
        elif z > at:
            z = at
        out.append("%d\n%s --> %s\n%s" % (len(out) + 1, _s(a), _s(z), "\n".join(lines[i + 1:])))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(out) + "\n")


def shift_chapters(chapters, at, by, title, secs, stamp):
    """[{"at", "title"}] with the clip as its own chapter and everything after it moved on. secs / stamp = the
    pipeline's "m:ss" readers."""
    out, put = [], False
    for c in chapters:
        s = secs(c["at"])
        if s >= at - 5 and not put:
            put = True
            if not out or at - out[-1][0] >= 10:
                out.append((int(round(at)), title))
            if s - at < 10:                              # a chapter that began at the point begins after the clip
                out.append((int(round(at + by)), c["title"]))
                continue
        out.append((s + (int(round(by)) if s >= at - 5 else 0), c["title"]))
    if not put and (not out or at - out[-1][0] >= 10):
        out.append((int(round(at)), title))
    return [{"at": stamp(s), "title": x} for s, x in out]
