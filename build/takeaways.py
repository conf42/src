"""Key takeaways + chapters for every talk page (audit C7 + C8).

One pass per talk writes both: 3-5 key takeaways and 4-8 chapters (start time + short title). The writing is done
by Claude reading a per-talk bundle (transcript + title + abstract), never by a paid API; this script only prepares
the bundles, checks what was written and merges it into the data the build reads.

Data: _db/takeaways/<event short_url>.json  ->  {talk short_url: {"title", "takeaways": [..], "chapters":
[{"at": "M:SS", "title": ..}], "source", "written"}}. build/events.py (apply_takeaways) puts the takeaways in
talk.transcript.summary (replacing the old AssemblyAI bullets) and the chapters in talk.transcript.chapters; the talk
page shows the takeaways card, chapter stamps inside the transcript and Clip parts in the VideoObject JSON-LD.

Usage (from the repo root, env/bin/python):
  python -m build.takeaways status                 counts: transcripts, written, missing, machine-only
  python -m build.takeaways prepare 40             bundles for the next 40 talks (newest first) in _takeaways_work/
  python -m build.takeaways merge                  validate the filled _takeaways_work/*.json and merge them
  python -m build.takeaways check                  validate every entry already in _db/takeaways/

Queue order: talks with a transcript and no takeaways at all (newest event first), then talks that only have the
2020-2024 machine bullets (AssemblyAI, with errors like "Python 312"), newest first. Done when written == transcripts.
"""
import datetime
import glob
import json
import os
import re
import sys

import yaml

from .shared import read_talk_csv, generate_short_url
from .transcript import parse_srt

DATA_DIR = "./_db/takeaways"
WORK_DIR = "./_takeaways_work"
FACTORY_DIR = "./_db/factory_runs"
AAI_DIR = "./assemblyai"
SRT_DIR = "./srt"

TAKEAWAYS_MIN, TAKEAWAYS_MAX = 3, 5
CHAPTERS_MIN, CHAPTERS_MAX = 4, 8
CHAPTERS_MAX_FACTORY = 20          # the factory's YouTube chapters are reused as they are (Descript wrote up to 14 seen)
CHAPTER_GAP_S = 20                 # YouTube needs 10 s; 20 keeps chapters meaningful
BAD = re.compile(r"(https?://|www\.|@[a-z0-9-]+\.[a-z]|\bsponsored\b|\b\+?\d[\d -]{8,}\d\b)", re.I)


# ---------- time helpers (the factory's format: "M:SS", "H:MM:SS") ----------

def secs(stamp):
    parts = [int(x) for x in stamp.strip().split(":")]
    return parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]


def stamp(sec):
    sec = int(sec)
    return "%d:%02d:%02d" % (sec // 3600, sec % 3600 // 60, sec % 60) if sec >= 3600 else "%d:%02d" % (sec // 60, sec % 60)


# ---------- the talk list ----------

def srt_path(event_short, name1):
    return (SRT_DIR + "/" + "%s_%s" % (event_short, name1) + ".srt").replace(" ", "_")


def transcript_of(event, talk):
    """(kind, path) of the transcript the talk page shows, the same lookup as build/events.py: AssemblyAI json+srt
    by YouTube id first (kind "aai", has machine bullets), else srt/<event>_<Name1>.srt (kind "srt")."""
    yid = (talk.get("YouTube") or "").split("/")[-1]
    if yid and os.path.exists(os.path.join(AAI_DIR, yid + ".json")):
        p = os.path.join(AAI_DIR, yid + ".srt")
        return ("aai", p if os.path.exists(p) else None)
    p = srt_path(event["short_url"], talk.get("Name1", ""))
    if os.path.exists(p):
        return ("srt", p)
    return (None, None)


def all_talks():
    with open("metadata.yml") as f:
        meta = yaml.load(f, Loader=yaml.FullLoader)
    out = []
    for event in meta.get("events", []):
        if "external_url" in event or not event.get("db_path") or not event.get("short_url"):
            continue
        event["year"] = str(event["date"].year)
        try:
            talks = read_talk_csv(event["db_path"])
        except Exception:
            continue
        for i, talk in enumerate(talks):
            if not (talk.get("Title") and talk.get("Name1")):
                continue
            kind, path = transcript_of(event, talk)
            if not kind:
                continue
            out.append(dict(event=event, talk=talk, order=i, kind=kind, srt=path,
                            short_url=generate_short_url(event, talk)))
    out.sort(key=lambda t: (t["event"]["date"], -t["order"]), reverse=True)
    return out


def load_data(event_short):
    p = os.path.join(DATA_DIR, event_short + ".json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_data(event_short, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(os.path.join(DATA_DIR, event_short + ".json"), "w", encoding="utf-8") as f:
        json.dump(dict(sorted(data.items())), f, ensure_ascii=False, indent=1)
        f.write("\n")


def factory_chapters(event_short, talk):
    p = os.path.join(FACTORY_DIR, event_short, "state.json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        state = json.load(f)
    for t in (state.get("talks") or {}).values():
        if (t.get("name1") or "").strip().casefold() == talk.get("Name1", "").strip().casefold():
            ch = ((t.get("steps") or {}).get("chapters") or {}).get("chapters")
            return ch or None
    return None


# ---------- validation ----------

def validate(entry, length_s=None, factory=False):
    """Problems with one written entry ([] = fine)."""
    errs = []
    tk = entry.get("takeaways") or []
    if not (TAKEAWAYS_MIN <= len(tk) <= TAKEAWAYS_MAX):
        errs.append("%d takeaways (want %d-%d)" % (len(tk), TAKEAWAYS_MIN, TAKEAWAYS_MAX))
    for x in tk:
        if not isinstance(x, str) or not (30 <= len(x.strip()) <= 300):
            errs.append("takeaway length: %r" % (x,)[:80])
        elif BAD.search(x) or "*" in x or x.strip().startswith(("-", "#")):
            errs.append("takeaway has a link/contact/markdown/'sponsored': %r" % x[:80])
        elif not x.strip().endswith((".", "!", "?")):
            errs.append("takeaway is not a full sentence: %r" % x[:80])
    ch = entry.get("chapters") or []
    hi = CHAPTERS_MAX_FACTORY if factory else CHAPTERS_MAX
    if not (CHAPTERS_MIN <= len(ch) <= hi):
        errs.append("%d chapters (want %d-%d)" % (len(ch), CHAPTERS_MIN, hi))
    prev = None
    for i, c in enumerate(ch):
        at, title = (c or {}).get("at", ""), ((c or {}).get("title") or "").strip()
        if not re.match(r"^\d{1,2}(:\d{2}){1,2}$", at or ""):
            errs.append("chapter time %r" % at)
            continue
        s = secs(at)
        if i == 0 and s != 0:
            errs.append("first chapter must start at 0:00")
        if prev is not None and s - prev < (10 if factory else CHAPTER_GAP_S):
            errs.append("chapter %s too close to the one before" % at)
        if length_s and i and not factory and s >= length_s - 5:   # factory chapters match the YouTube video, which can run longer than the srt
            errs.append("chapter %s is after the end of the talk (%s)" % (at, stamp(length_s)))
        if not (2 <= len(title) <= 70) or BAD.search(title):
            errs.append("chapter title %r" % title)
        prev = s
    return errs


def srt_chunks(path):
    if not path or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", errors="replace") as f:
        try:
            return parse_srt(f.read())
        except Exception:
            return []


# ---------- commands ----------

def cmd_status():
    talks = all_talks()
    written = machine = missing = 0
    cache = {}
    for t in talks:
        ev = t["event"]["short_url"]
        data = cache.setdefault(ev, load_data(ev))
        if t["short_url"] in data:
            written += 1
        elif t["kind"] == "aai":
            machine += 1
        else:
            missing += 1
    print("transcripts: %d  written: %d  machine-only (AssemblyAI bullets): %d  missing: %d" %
          (len(talks), written, machine, missing))
    print("C7/C8 done when written == transcripts")
    return dict(transcripts=len(talks), written=written, machine=machine, missing=missing)


def queue(n):
    talks = all_talks()
    cache = {}
    todo = [t for t in talks if t["short_url"] not in cache.setdefault(t["event"]["short_url"], load_data(t["event"]["short_url"]))]
    todo.sort(key=lambda t: 0 if t["kind"] == "srt" else 1)   # stable: newest first inside each group
    return todo[:n]


def bundle_text(t, chunks, fch):
    talk, ev = t["talk"], t["event"]
    speakers = ", ".join(x for x in [talk.get("Name1"), talk.get("Name2")] if x)
    lines = ["# %s" % talk["Title"].strip(), "",
             "- talk: %s  (event %s, %s)" % (t["short_url"], ev["name"], ev["date"]),
             "- speakers: %s" % speakers,
             "- length: %s" % (stamp(chunks[-1]["end_precise_s"]) if chunks else "unknown"),
             "- result file: %s/%s.json" % (WORK_DIR, t["short_url"]), "",
             "## Abstract (the speaker's own words: use its spelling of names, products, versions)", "",
             (talk.get("Abstract") or "").strip(), ""]
    if fch:
        lines += ["## Factory chapters (already on YouTube: keep them as they are, they are prefilled)", ""]
        lines += ["%s %s" % (c["at"], c["title"]) for c in fch] + [""]
    lines += ["## Transcript (machine-made: words may be misheard; [m:ss] = start of the paragraph)", ""]
    para, start = [], None
    for c in chunks:
        if c.get("para_break") and para:
            lines.append("[%s] %s" % (stamp(start), " ".join(para)))
            para, start = [], None
        if start is None:
            start = c["timestamp_s"]
        para.append(c["text"].strip())
    if para:
        lines.append("[%s] %s" % (stamp(start), " ".join(para)))
    return "\n".join(lines) + "\n"


def cmd_prepare(n):
    os.makedirs(WORK_DIR, exist_ok=True)
    picked = queue(n)
    for t in picked:
        chunks = srt_chunks(t["srt"])
        fch = factory_chapters(t["event"]["short_url"], t["talk"])
        with open(os.path.join(WORK_DIR, t["short_url"] + ".md"), "w", encoding="utf-8") as f:
            f.write(bundle_text(t, chunks, fch))
        stub = dict(event=t["event"]["short_url"], short_url=t["short_url"], title=t["talk"]["Title"].strip(),
                    length_s=int(chunks[-1]["end_precise_s"]) if chunks else None,
                    source="factory+claude" if fch else "claude",
                    takeaways=[], chapters=fch or [])
        p = os.path.join(WORK_DIR, t["short_url"] + ".json")
        if not os.path.exists(p):
            with open(p, "w", encoding="utf-8") as f:
                json.dump(stub, f, ensure_ascii=False, indent=1)
        print("%s  %-6s %s" % (t["short_url"], "factory" if fch else "", t["talk"]["Title"].strip()[:70]))
    print("%d bundle(s) in %s (fill takeaways + chapters in each .json, then: python -m build.takeaways merge)" %
          (len(picked), WORK_DIR))


def cmd_merge():
    files = sorted(glob.glob(os.path.join(WORK_DIR, "*.json")))
    ok = bad = 0
    changed = {}
    for p in files:
        with open(p, encoding="utf-8") as f:
            e = json.load(f)
        if not e.get("takeaways"):
            print("skip (not written yet): %s" % os.path.basename(p))
            continue
        e["takeaways"] = [x.strip() for x in e["takeaways"]]
        e["chapters"] = [dict(at=c["at"].strip(), title=c["title"].strip()) for c in e.get("chapters") or []]
        errs = validate(e, e.get("length_s"), factory=e.get("source") == "factory+claude")
        if errs:
            bad += 1
            print("NOT merged %s:\n  %s" % (e.get("short_url"), "\n  ".join(errs)))
            continue
        data = changed.get(e["event"]) or load_data(e["event"])
        data[e["short_url"]] = dict(title=e["title"], takeaways=e["takeaways"], chapters=e["chapters"],
                                    source=e.get("source", "claude"), written=datetime.date.today().isoformat())
        changed[e["event"]] = data
        ok += 1
        for ext in (".json", ".md"):
            os.remove(os.path.join(WORK_DIR, e["short_url"] + ext))
    for ev, data in changed.items():
        save_data(ev, data)
    print("merged %d, not merged %d, files touched: %s" % (ok, bad, ", ".join(
        os.path.join(DATA_DIR, ev + ".json") for ev in sorted(changed)) or "none"))
    return bad == 0


def cmd_check():
    bad = n = 0
    for p in sorted(glob.glob(os.path.join(DATA_DIR, "*.json"))):
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        for k, e in data.items():
            n += 1
            errs = validate(e, factory=e.get("source") == "factory+claude")
            if errs:
                bad += 1
                print("%s %s: %s" % (os.path.basename(p), k, "; ".join(errs)))
    print("%d entries, %d with problems" % (n, bad))
    return bad == 0


# ---------- used by the build (build/events.py) ----------

_DATA_CACHE = {}


def apply_takeaways(event, talk):
    """Written takeaways + chapters onto talk["transcript"] (no-op without a transcript or an entry)."""
    tr = talk.get("transcript")
    if not isinstance(tr, dict):
        return
    ev = event.get("short_url")
    if ev not in _DATA_CACHE:
        _DATA_CACHE[ev] = load_data(ev)
    entry = _DATA_CACHE[ev].get(talk.get("short_url"))
    if not entry:
        return
    tr["summary"] = list(entry.get("takeaways") or [])
    chunks = tr.get("chunks") or []
    chapters = []
    for c in entry.get("chapters") or []:
        s = secs(c["at"])
        chapters.append(dict(at=c["at"], title=c["title"], s=s))
    for i, c in enumerate(chapters):
        c["end_s"] = chapters[i + 1]["s"] if i + 1 < len(chapters) else None
        # the first transcript cue at or after the chapter start carries the chapter stamp in the panel
        for chunk in chunks:
            if chunk["timestamp_s"] >= c["s"] and not chunk.get("chapter"):
                chunk["chapter"] = c
                break
    tr["chapters"] = chapters


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "status":
        cmd_status()
    elif cmd == "prepare":
        cmd_prepare(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    elif cmd == "merge":
        sys.exit(0 if cmd_merge() else 1)
    elif cmd == "check":
        sys.exit(0 if cmd_check() else 1)
    else:
        print(__doc__)
        sys.exit(2)
