"""The factory pipeline: Drive download -> Descript -> finished MP4 + SRT on the Desktop.

One state file per event (Desktop/video factory - <event>/state.json, synced without links to _db/factory_runs on
every status publish, so a fresh clone on another machine carries on) records every step of every talk, so a run
can be stopped and restarted at any time: finished steps are skipped and a failed talk is retried on its own.

Steps per talk: match -> probe -> upload -> edit -> publish -> download -> srt -> loudness -> qa
"""
import datetime
import filecmp
import glob
import json
import re
import os
import shutil
import subprocess
import threading
import time
import traceback
import zipfile
from concurrent.futures import Future, ThreadPoolExecutor

import requests
import yaml

from . import events, machine, media, proofread, youtube
from . import slides as slides_mod
from .descript import Descript

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO_EXT = (".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi")
SAFETY_COPY = re.compile(r"(?:^|/)([^/]+) - safety copy/$")   # conf42.com/record's 1-minute parts of a recording
SAFETY_PART = re.compile(r"^part \d+\.mp4$", re.I)
SLIDE_EXT = (".pdf", ".pptx", ".ppt", ".key", ".odp")
STEPS = ["render", "health", "upload", "edit", "publish", "download", "srt", "proofread", "chapters", "loudness", "qa"]
class HealthBlocked(RuntimeError):
    """The video is not good enough for a conference talk (no sound, muted, almost no sound): never uploaded."""


MIN_TALK_SECONDS = 30    # a composition shorter than this is a cut-off upload, not a talk
REPO_RUNS = os.path.join(events.REPO, "_db", "factory_runs")   # per event state + YouTube items, and the ledger, in git
LAUNCHES = "LAUNCHES.md"     # per event: a few lines per launch (which machine, what it did) - read it before a launch


def sync_to_repo(short_url, work_dir):
    """Copy this event's state.json (without share/download links, which would expose unlisted videos in the public
    repo, and without the machine heartbeat), its YouTube items and the shared ledger into _db/factory_runs.
    Returns the paths to git add."""
    def clean(v):
        if isinstance(v, dict):
            return {k: clean(x) for k, x in v.items() if not (isinstance(x, str) and x.startswith("http"))}
        if isinstance(v, list):
            return [clean(x) for x in v]
        return v
    dest, paths = os.path.join(REPO_RUNS, short_url), []
    os.makedirs(dest, exist_ok=True)
    try:
        with open(os.path.join(work_dir, "state.json"), encoding="utf-8") as f:
            st = clean(json.load(f))
        for k in ("runner", "run_started"):
            st.pop(k, None)
        st["log"] = (st.get("log") or [])[-50:]
        with open(os.path.join(dest, "state.json"), "w", encoding="utf-8") as f:
            json.dump(st, f, indent=1, ensure_ascii=False)
        paths.append(os.path.join(dest, "state.json"))
    except (OSError, ValueError):
        pass
    if os.path.exists(os.path.join(dest, LAUNCHES)):   # written straight into the repo by Run.launch_log
        paths.append(os.path.join(dest, LAUNCHES))
    items = os.path.join(work_dir, "YouTube items.txt")
    if os.path.exists(items):
        shutil.copyfile(items, os.path.join(dest, "YouTube items.txt"))
        paths.append(os.path.join(dest, "YouTube items.txt"))
    led = {}
    for path in (os.path.join(REPO_RUNS, "ledger.json"), os.path.join(os.path.dirname(work_dir), "ledger.json")):
        try:
            with open(path, encoding="utf-8") as f:
                led.update(json.load(f))
        except (OSError, ValueError):
            pass
    if led:
        with open(os.path.join(REPO_RUNS, "ledger.json"), "w", encoding="utf-8") as f:
            json.dump(led, f, indent=1, ensure_ascii=False)
        paths.append(os.path.join(REPO_RUNS, "ledger.json"))
    return paths


def settings():
    """settings.yml (shared, in git) overlaid with settings.local.yml (this machine only, git-ignored)."""
    with open(os.path.join(HERE, "settings.yml"), encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    local = os.path.join(HERE, "settings.local.yml")
    if os.path.exists(local):
        with open(local, encoding="utf-8") as f:
            cfg.update(yaml.safe_load(f) or {})
    return cfg


def desktop():
    return machine.desktop()


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


NEGATION = re.compile(r"(\b(not|never|only|without|untouched)\b|n't\b|\bno other\b|\bleft\b.*\balone\b)", re.I)


def strayed_mentions(report, names):
    """Other talks the edit report names in a sentence that is not a denial. The AI editor writes things like "I didn't
    open, edit, or apply settings to the other composition, "Amith Reddy Ravuru"" - that is no stray edit."""
    sents = [x for x in re.split(r"(?<=[.!?])\s+|\n+", report) if x.strip()]
    return [n for n in names if any(n in x and not NEGATION.search(x) for x in sents)]


def write_json(path, data, tries=10):
    """Write via path.tmp and swap it in. On Windows the swap fails with "Access is denied" while another process has
    the file open for a moment (the dashboard polling state.json, a status check): 2026-11-03 one talk's render failed
    3 times on it. Retry for ~10 s before giving up."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    for n in range(tries):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if n == tries - 1:
                raise
            time.sleep(0.2 * (n + 1))


def drive_files(fid, api=None, note=None):
    """The files of a link-shared Drive folder (drive.list_folder), plus - with `api`, a gdrive.Drive - the ones the
    public view does not show: a speaker whose company blocks link sharing (2026-11-03 Scarlett Attensil, 2026-11-15
    Phoebe Wang) is listed for the account that owns the folder, but not for the world."""
    from . import drive
    files = drive.list_folder(fid)
    if api:
        try:
            have = {f["id"] for f in files}
            files += [f for f in api.tree(fid) if f["id"] not in have]
        except Exception as e:                           # noqa: BLE001 - the public view still stands
            if note:
                note("Drive: the folder could not be read through the upload script's access (%s)" % str(e)[:120])
    return files


def drive_size(f, api=None):
    """(size, uploaded, via) of one listed file: the public link's answer, or - when that asks for a sign-in, or the
    file only shows through the API - the API's (via = "api": download it with api.download)."""
    from . import drive, gdrive
    if f.get("via") == "api":
        return f["size"], f["uploaded"], "api"
    try:
        size, up = drive.head(f["id"])
        return size, up, "link"
    except drive.NeedsSignIn:
        if not api:
            raise
        m = api.get(f["id"], "id,size,modifiedTime,createdTime")
        if not m.get("size"):
            raise
        return int(m["size"]), gdrive.stamp(m.get("modifiedTime") or m.get("createdTime")), "api"


class Run:
    def __init__(self, short_url):
        self.cfg = settings()
        self.ev = events.event(short_url)
        self.dir = machine.event_dir(self.cfg, short_url, self.ev["title"])
        self.inp, self.out, self.srt_dir, self.slides_dir = (os.path.join(self.dir, d) for d in ("in", "out", "srt", "slides"))
        self.final_dir = machine.final_folder(self.cfg, self.dir)   # the event's finished videos, in its own folder
        for d in (self.inp, self.out, self.srt_dir, self.slides_dir, self.final_dir):
            os.makedirs(d, exist_ok=True)
        for old in glob.glob(os.path.join(self.out, "*.mp4")):   # finished before 2026-10-13: out/ -> the final folder
            if not os.path.exists(os.path.join(self.final_dir, os.path.basename(old))):
                shutil.move(old, os.path.join(self.final_dir, os.path.basename(old)))
        self.state_path = os.path.join(self.dir, "state.json")
        self.lock = threading.RLock()
        self.plock = threading.Lock()                 # only one talk creates the Descript project
        # uploads go in alphabetical order, so the Descript project lists the talks A-Z (Marek 2026-10-11): a talk
        # uploads only once every earlier name in the run has uploaded, or has failed and dropped out of the order
        self.up_cv, self.up_order, self.up_settled = threading.Condition(), [], set()
        self.state = self._load()
        self.render_futures, self.render_locks = {}, {}
        self.frame_locks = {}
        self.launch = {}                              # how this launch started, for LAUNCHES.md (cmd, sources, drive)
        self.skipped = []                             # files Drive would not hand out this run (for the pages' problems)
        self.on_finished = None                       # called with the talk's key right after it finishes (the cloud
                                                      # factory uploads it to YouTube there and then)

    # ---- state ---------------------------------------------------------------------------
    def _load(self):
        if os.path.exists(self.state_path):
            with open(self.state_path, encoding="utf-8") as f:
                return json.load(f)
        # a fresh machine: start from the copy in the repo (_db/factory_runs), so finished talks and paid edits carry over
        synced = os.path.join(REPO_RUNS, self.ev["short_url"], "state.json")
        if os.path.exists(synced):
            with open(synced, encoding="utf-8") as f:
                return json.load(f)
        return {"event": self.ev, "project_id": None, "talks": {}, "unmatched": [], "log": []}

    def save(self):
        with self.lock:
            self.state["updated"] = now()
            self.state["runner"] = {"pid": os.getpid(), "at": now(),     # heartbeat: the app shows whether a run is alive
                                    "machine": machine.machine_id(), "name": machine.machine_name(self.cfg)}
            write_json(self.state_path, self.state)

    def note(self, msg):
        with self.lock:
            self.state["log"] = (self.state["log"] + ["%s  %s" % (now(), msg)])[-200:]
            print(msg, flush=True)
            self.save()

    def talk(self, key):
        return self.state["talks"][key]

    def set(self, key, step, status, **extra):
        """Step states for the dashboard: running (with started + percent), waiting (in Descript's one-job line,
        with since), done (with took = seconds of real work), failed."""
        with self.lock:
            t = self.talk(key)
            prev = t["steps"].get(step) or {}
            if status == "running" and str(extra.get("label") or "").startswith("Descript is busy"):
                status = "waiting"
            e = {"status": status, "at": now(), **{k: v for k, v in extra.items() if v is not None}}
            if status == "running":
                e["started"] = prev.get("started") if prev.get("status") == "running" and prev.get("started") else now()
            if status == "waiting":
                e["since"] = prev.get("since") if prev.get("status") == "waiting" and prev.get("since") else now()
            if status == "done" and prev.get("started"):
                e["took"] = round((datetime.datetime.now() - datetime.datetime.fromisoformat(prev["started"])).total_seconds())
            t["steps"][step] = e
            t["current"] = step if status in ("running", "waiting") else t.get("current")
            self.save()

    # ---- the ledger of paid Descript edits, shared by all events (factory/local/ledger.json) ----------
    def ledger_path(self):
        return os.path.join(machine.shared_dir(self.cfg), "ledger.json")

    def ledger(self):
        led = {}
        for path in (os.path.join(REPO_RUNS, "ledger.json"), self.ledger_path()):   # the repo copy covers other machines
            try:
                with open(path, encoding="utf-8") as f:
                    led.update(json.load(f))
            except (OSError, ValueError):
                pass
        return led

    def record_edit(self, composition_id, key, credits):
        with self.lock:
            led = self.ledger()
            led[composition_id] = {"event": self.ev["short_url"], "speakers": key, "credits": credits, "at": now()}
            with open(self.ledger_path(), "w", encoding="utf-8") as f:
                json.dump(led, f, indent=1, ensure_ascii=False)

    # ---- redo: a newer upload replaces a finished talk (Marek 2026-10-13) -------------------
    def redo(self, key, why):
        """Start a talk again from scratch with its new source video. The old Descript composition is never reused
        (it is the old video); the old finished file moves to <event>/out/replaced/ (kept, never deleted) so a stale
        video can't be uploaded to YouTube by mistake. Called with self.lock held or from match()."""
        t = self.talk(key)
        old_final = os.path.join(self.final_dir, "%s - %s.mp4" % (key, self.ev["title"]))
        if os.path.exists(old_final):
            os.makedirs(os.path.join(self.out, "replaced"), exist_ok=True)
            shutil.move(old_final, os.path.join(self.out, "replaced", "%s %s" % (now().replace(":", "-"), os.path.basename(old_final))))
        for leftover in (os.path.join(self.dir, "mp4", key + ".mp4"), os.path.join(self.dir, "mp4", key + ".health.mp4"),
                         os.path.join(self.dir, "mp4", key + ".framed.mp4"),
                         os.path.join(self.out, "_descript", key + ".mp4")):
            if os.path.exists(leftover):
                os.remove(leftover)                     # intermediate files of the old video
        if t.get("composition_id"):
            t.setdefault("broken_compositions", []).append(t["composition_id"])
        for k in ("probe", "resolution", "composition_id", "finished", "trim", "drive_newer", "redo_newer", "error", "retry", "current",
                  "needs_new_video", "highlights", "reslide", "framing"):
            t.pop(k, None)
        t["steps"] = {}
        t.setdefault("redone", []).append({"at": now(), "why": why})
        self.note("%s: %s - doing it again" % (key, why))
        self.save()

    def drive_check(self, listing):
        """Compare the event's Drive folder with what the factory did. listing: [{title, id, createdTime, modifiedTime,
        fileSize, mimeType}] (the Drive folder as Claude's Drive connector or the Drive API lists it). A video uploaded
        after its talk's last pass is flagged (drive_newer) - redo it by passing the new file to `match` / `run`.
        Returns {"newer": [...], "new": [...], "same": n}."""
        talk_list, rep = events.talks(self.ev), {"newer": [], "new": [], "same": 0}
        for f in listing:
            mime, name = f.get("mimeType") or "", f.get("title") or f.get("name") or ""
            if not mime.startswith("video/"):
                continue                                 # Google Vids projects, docs, decks
            t, _ = events.match(name, talk_list)
            if not t:
                continue
            key, up = t["speakers"], max(f.get("createdTime") or "", f.get("modifiedTime") or "")
            mine = self.state["talks"].get(key)
            if not mine:
                rep["new"].append({"speakers": key, "file": name, "uploaded": up})
                continue
            last = mine.get("finished") or mine.get("matched_at")
            # the very upload this talk was made from (same Drive id + stamp, fetched before the pass): local naive
            # times from another time zone would otherwise make it look newer
            seen = self.state.get("drive_fetched", {}).get(f.get("id")) or {}
            if last and seen.get("uploaded") == up and (seen.get("fetched") or seen.get("seen") or "~") <= last:
                last = None
            last_utc = datetime.datetime.fromisoformat(last).astimezone(datetime.timezone.utc).isoformat() if last else ""
            with self.lock:
                mine["drive"] = {"id": f.get("id"), "file": name, "uploaded": up, "size": f.get("fileSize")}
                if last_utc and up and datetime.datetime.fromisoformat(up.replace("Z", "+00:00")) > datetime.datetime.fromisoformat(last_utc):
                    mine["drive_newer"] = {"id": f.get("id"), "file": name, "uploaded": up}
                    rep["newer"].append({"speakers": key, "file": name, "uploaded": up, "last_pass": last})
                else:
                    mine.pop("drive_newer", None)
                    rep["same"] += 1
        self.save()
        return rep

    def edited_lengths(self, d, pid, key):
        """{composition name: duration} of the OTHER talks already edited, taken before an edit starts. Those must not
        move; talks still waiting for their own edit may change legitimately (Descript queues one job per project)."""
        try:
            comps = d.project(pid).get("compositions", [])
        except Exception:                                # noqa: BLE001 - the check is a guard, not a step
            return {}
        ts = self.state["talks"]
        return {c.get("name"): c.get("duration") for c in comps
                if c.get("name") != key and c.get("name") in ts
                and (ts[c["name"]].get("steps", {}).get("edit") or {}).get("status") == "done"}

    def changed_lengths(self, d, pid, before):
        """The already-edited talks whose composition length moved during this edit (> 0.5 s): real evidence that the
        AI editor strayed, unlike a name in its report (2026-11-03: "I didn't open ... Amith" paused a whole run)."""
        if not before:
            return []
        try:
            now_ = {c.get("name"): c.get("duration") for c in d.project(pid).get("compositions", [])}
        except Exception:                                # noqa: BLE001
            return []
        return [k for k, v in before.items() if v and now_.get(k) and abs(now_[k] - v) > 0.5]

    def drive_fetch(self, link=None, want=None, api=None):
        """Pull the event's Drive upload folder (shared as "anyone with the link") straight from Drive: list it, download
        every video and deck that is new or changed since the last fetch into <event>/drive/, and flag the talks
        (drive_check). The folder is remembered, so later fetches need no link. Returns the downloaded paths, which go
        to collect / match like a Drive zip.
        want(name, size, uploaded, earlier fetch or None) lets the caller decide per file: True = download it whatever
        the last fetch says, False = leave it alone (not recorded, so drive_check still sees it), "ignore" = not ours
        at all (another source has this talk, or it is another event's file: drive_check never sees it), None = the
        rules below. The cloud factory uses it (cloud.legacy_want): its runner starts empty every time.
        api (a gdrive.Drive, the cloud factory's): files the public view hides or won't hand out (the owner's company
        blocks link sharing) are listed and downloaded through it; everything else goes the public way as before."""
        from . import drive
        fid = drive.folder_id(link) if link else self.state.get("drive_folder")
        if not fid:
            raise ValueError("no Drive folder for %s yet: pass the folder link once" % self.ev["short_url"])
        with self.lock:
            self.state["drive_folder"] = fid
        ddir = os.path.join(self.dir, "drive")
        os.makedirs(ddir, exist_ok=True)
        fetched = self.state.setdefault("drive_fetched", {})
        # files this machine already has (earlier zips, renamed sources, decks and their originals), by size: an event
        # that ran before this command existed is not downloaded again
        have = set()
        for d in (self.inp, self.slides_dir, os.path.join(self.dir, "slides originals"), ddir):
            for f in glob.glob(os.path.join(d, "*")):
                if os.path.isfile(f) and not f.endswith(".part"):
                    have.add(os.path.getsize(f))
        # and every video a finished pass was made from, wherever it ran: a fresh machine starting from the repo's state
        # does not download the whole event again (2026-11-04: platform2026 ran on Windows, then Cynthia on the Mac)
        for t in self.state["talks"].values():
            have.update(t.get("sizes_seen") or [])
        listing, got = [], []
        safety = {}                                      # name -> its "<name> - safety copy" parts (conf42.com/record)
        for f in drive_files(fid, api, self.note):
            name = f["title"]
            m = SAFETY_COPY.search(f.get("folder") or "")
            if m and SAFETY_PART.match(name):
                safety.setdefault(m.group(1), []).append(f)
                continue
            if not name.lower().endswith(VIDEO_EXT + SLIDE_EXT):
                continue                                 # Google Vids projects, docs, images
            try:
                size, up, via = drive_size(f, api)
            except Exception as e:                       # noqa: BLE001 - one odd file must not stop the fetch
                self.note("Drive: %s skipped (%s)" % (name, e))
                self.skipped.append("%s (%s)" % (name, str(e)[:120]))
                continue
            old = fetched.get(f["id"])
            verdict = want(name, size, up, old) if want else None
            if verdict == "ignore":
                continue
            listing.append({"title": name, "id": f["id"], "createdTime": up, "modifiedTime": up, "fileSize": str(size),
                            "mimeType": "video/mp4" if name.lower().endswith(VIDEO_EXT) else "application/octet-stream"})
            if verdict is False:
                continue
            if verdict is None and old and old.get("size") == size and old.get("uploaded") == up:
                continue                                 # unchanged since the last fetch
            if verdict is None and not old and size in have:
                fetched[f["id"]] = {"file": name, "size": size, "uploaded": up, "seen": now()}
                continue                                 # already here from a zip
            self.note("Drive: downloading %s (%.0f MB)%s" % (name, size / 1e6, " - through the upload script's access (not link-shared)" if via == "api" else ""))
            dest = os.path.join(ddir, os.path.basename(name))
            (api.download if via == "api" else drive.download)(f["id"], dest, size, self.note)
            fetched[f["id"]] = {"file": name, "size": size, "uploaded": up, "fetched": now(), "pending": True}
        got += self.drive_safety_copies(drive, ddir, safety, listing, fetched)
        # everything downloaded and not yet handed to a run (also from a fetch whose run never got to it)
        for v in fetched.values():
            p = os.path.join(ddir, os.path.basename(v["file"]))
            if v.pop("pending", False) and os.path.exists(p):
                got.append(p)
        self.save()
        rep = self.drive_check(listing)
        self.launch["drive"] = "%d files, %d downloaded%s, %d up to date, %d newer, %d new" % (
            len(listing), len(got), (" (%s)" % ", ".join(os.path.basename(p) for p in got)) if got else "",
            rep["same"], len(rep["newer"]), len(rep["new"]))
        self.note("Drive: %d files in the folder, %d downloaded, %d talks up to date, %d newer, %d new"
                  % (len(listing), len(got), rep["same"], len(rep["newer"]), len(rep["new"])))
        return got

    def drive_safety_copies(self, drive, ddir, safety, listing, fetched):
        """A conf42.com/record recording that never reached Stop (dead laptop, closed tab) leaves "<Name> - safety
        copy/part 001.mp4 …" next to it, one part a minute. When a speaker sends that folder and no "<Name>.mp4", the
        parts are joined the way the recorder's own Rebuild does it (the first in full, the rest from their first moof)
        into "<Name> (recovered).mp4", which then runs like any upload. Returns the rebuilt files."""
        mains = {os.path.splitext(x["title"])[0].strip().lower() for x in listing if x["title"].lower().endswith(VIDEO_EXT)}
        out = []
        for who, parts in sorted(safety.items()):
            if who.strip().lower() in mains:
                continue                                 # the main file is saved every minute too: it is the one to use
            pdir = os.path.join(ddir, who + " - safety copy")
            os.makedirs(pdir, exist_ok=True)
            new = False
            for f in sorted(parts, key=lambda f: f["title"]):
                try:
                    size, up = drive.head(f["id"])
                except Exception as e:                   # noqa: BLE001
                    self.note("Drive: %s/%s skipped (%s)" % (who, f["title"], e))
                    continue
                p, old = os.path.join(pdir, f["title"]), fetched.get(f["id"])
                if old and old.get("size") == size and old.get("uploaded") == up and os.path.exists(p):
                    continue
                self.note("Drive: downloading %s - safety copy/%s (%.0f MB)" % (who, f["title"], size / 1e6))
                drive.download(f["id"], p, size, self.note)
                fetched[f["id"]] = {"file": who + " - safety copy/" + f["title"], "size": size, "uploaded": up,
                                    "fetched": now()}
                new = True
            dest = os.path.join(ddir, who + " (recovered).mp4")
            paths = sorted(glob.glob(os.path.join(pdir, "part *.mp4")))
            if paths and (new or not os.path.exists(dest)):
                media.join_parts(paths, dest)
                self.note("Drive: %s sent only the recorder's safety copy - %d parts joined into %s"
                          % (who, len(paths), os.path.basename(dest)))
                out.append(dest)
        return out

    # ---- 1. collect: unzip Drive downloads, split videos and slides ----------------------
    def collect(self, sources):
        for src in sources:
            files = []
            if os.path.isdir(src):
                files = [os.path.join(src, f) for f in os.listdir(src)]
            for z in (files if files else [src]):
                if z.lower().endswith(".zip"):
                    with zipfile.ZipFile(z) as zf:
                        for info in zf.infolist():
                            name = os.path.basename(info.filename)
                            if not name:
                                continue
                            dest = self.inp if name.lower().endswith(VIDEO_EXT) else self.slides_dir if name.lower().endswith(SLIDE_EXT) else None
                            if dest and not os.path.exists(os.path.join(dest, name)):
                                self.note("unzipping %s" % name)
                                with zf.open(info) as a, open(os.path.join(dest, name), "wb") as b:
                                    shutil.copyfileobj(a, b, 16 << 20)
                elif z.lower().endswith(VIDEO_EXT) and os.path.dirname(os.path.abspath(z)) != self.inp:
                    shutil.copy2(z, self.inp)
                elif z.lower().endswith(SLIDE_EXT) and os.path.dirname(os.path.abspath(z)) != self.slides_dir \
                        and not os.path.exists(os.path.join(self.slides_dir, os.path.basename(z))):
                    shutil.copy2(z, self.slides_dir)     # loose decks (a folder of files, not a Drive zip)

    # ---- 2. match: one video per talk, named after the speaker(s) exactly as on the site ---
    def match(self):
        talk_list = events.talks(self.ev)
        with self.lock:
            self.state["talks_in_csv"] = [t["speakers"] for t in talk_list if not t.get("banished")]
            self.state["unmatched"] = []
            for path in sorted(glob.glob(os.path.join(self.inp, "*"))):
                if not path.lower().endswith(VIDEO_EXT):
                    continue
                own = next((t for t in self.state["talks"].values() if t["source"] == os.path.basename(path)), None)
                if own:
                    # (a fresh cloud runner: an older version that was uploaded under the talk's own name is not the source)
                    if own.get("source_size") and os.path.getsize(path) != own["source_size"] and \
                            os.path.getsize(path) in (own.get("sizes_seen") or []) and not own["steps"]:
                        os.remove(path)
                    continue
                t, why = events.match(path, talk_list)
                if not t:
                    self.state["unmatched"].append({"file": os.path.basename(path), "why": why})
                    continue
                key = t["speakers"]
                if key in self.state["talks"]:
                    mine = self.state["talks"][key]
                    old = os.path.join(self.inp, mine["source"])
                    seen = set(mine.get("sizes_seen") or []) | ({os.path.getsize(old)} if os.path.exists(old) else set())
                    size = os.path.getsize(path)
                    if size in seen:
                        # a version we already had (a download unzipped again), an extra clip set aside before, or -
                        # on a fresh cloud runner - an older version than the one the talk is made from
                        stale = size in [x.get("size") for x in mine.get("extras") or []] or \
                            (mine.get("source_size") and size != mine["source_size"])
                        wrong_old = os.path.exists(old) and mine.get("source_size") and not mine["steps"] and \
                            size == mine["source_size"] != os.path.getsize(old)   # an older version sits under the talk's name
                        if (os.path.exists(old) and not wrong_old) or stale:
                            os.remove(path)
                        else:                            # not on this machine (a fresh cloud runner): it is the
                            canonical = key + os.path.splitext(path)[1].lower()   # source again, nothing redone
                            os.replace(path, os.path.join(self.inp, canonical))
                            mine["source"] = canonical
                        continue
                    mine["sizes_seen"] = sorted(seen | {size})
                    # two videos for one talk are not always two versions: a speaker who could not show a demo while
                    # recording sends the demo as its own clip (2026-11-29: a silent 5-minute clip replaced the
                    # 13-minute talk and the talk then failed on "no sound track"). A video with no sound, or one
                    # much shorter than the talk, never replaces it - it is set aside and said on the factory page
                    lesser = self.lesser(path, old if os.path.exists(old) else None, mine)
                    if lesser:
                        mine.setdefault("extras", []).append({"file": os.path.basename(path), "size": size, "why": lesser, "at": now()})
                        os.remove(path)                  # our copy only (the speaker's file stays on Drive)
                        continue
                    if os.path.exists(old):
                        was = self.lesser(old, path, {})
                        if was:                          # the other way round: the clip came first, this is the talk
                            mine.setdefault("extras", []).append({"file": mine.get("source_name") or mine["source"],
                                                                  "size": os.path.getsize(old), "why": was, "at": now()})
                    mine["source_size"], mine["source_name"] = size, os.path.basename(path)
                    # a different video for a talk we already have = the speaker uploaded a new version: it replaces
                    # the old one and the talk is done again from scratch (Marek 2026-10-13)
                    canonical = key + os.path.splitext(path)[1].lower()
                    if os.path.exists(old) and os.path.abspath(old) != os.path.abspath(os.path.join(self.inp, canonical)):
                        os.remove(old)                  # the source copy only (the speaker's file stays on Drive)
                    os.replace(path, os.path.join(self.inp, canonical))
                    self.state["talks"][key]["source"] = canonical
                    self.redo(key, "new version of the video (%s)" % os.path.basename(path))
                    continue
                canonical = key + os.path.splitext(path)[1].lower()
                name = os.path.basename(path)
                if name != canonical:
                    os.replace(path, os.path.join(self.inp, canonical))   # rename in place: the Desktop mirrors the site
                size = os.path.getsize(os.path.join(self.inp, canonical))
                self.state["talks"][key] = {"speakers": key, "name1": t["name1"], "title": t["title"], "source": canonical,
                                            "matched": why, "matched_at": now(), "steps": {}, "current": None, "error": None,
                                            "sizes_seen": [size], "source_size": size, "source_name": name}
            self.save()

    @staticmethod
    def lesser(path, current, mine):
        """Why `path` must not replace the talk's video (None = it may): it has no sound track, or it is under 60 %
        of the length of the video the talk has now (`current` on this machine, else the length in the state)."""
        if not media.has_sound(path):
            return "no sound track"
        have = media.probe(current)["duration"] if current else float((mine.get("probe") or {}).get("duration") or 0)
        got = media.probe(path)["duration"]
        if current and not media.has_sound(current):
            return None
        if have and got and got < 0.6 * have:
            return "much shorter (%d min against %d min)" % (round(got / 60), round(have / 60))
        return None

    def ship(self):
        """Every finished talk goes to the site by itself (Marek 2026-10-29): its transcript to src/srt/ and its deck
        to conf42/static/slides/ (the repo next to src), committed and pushed. The site links both by name, so nothing
        else is needed. Only what is new or changed is copied; a talk that is not finished ships nothing. Off with
        settings `ship: false`. Returns {"srt": [...], "slides": [...]}."""
        out = {"srt": [], "slides": [], "highlights": [], "rebuilt": []}
        if str(self.cfg.get("ship", True)).lower() in ("false", "0", "no"):
            return out
        done = {k: t for k, t in self.state["talks"].items() if t.get("finished")}
        self.proofread_finished(done)                  # nothing goes to the site unproofread (Marek 2026-10-29)
        done = {k: t for k, t in done.items() if k != events.TEST_TALK}   # the test talk never reaches the site
        jobs = []
        site_srt = os.path.join(events.REPO, "srt")
        if os.path.isdir(site_srt):
            files = [os.path.join(self.srt_dir, ("%s_%s.srt" % (self.ev["short_url"], t["name1"])).replace(" ", "_"))
                     for t in done.values()]
            jobs.append(("srt", events.REPO, site_srt, files, "transcripts"))
        elif done:
            self.note("transcripts not shipped: this checkout has no srt/ (git sparse-checkout add srt)")
        static = os.path.join(os.path.dirname(events.REPO), "static")
        if os.path.isdir(os.path.join(static, "slides")):
            files = [os.path.join(self.slides_dir, "%s - %s.pdf" % (k, self.ev["title"])) for k in done]
            jobs.append(("slides", static, os.path.join(static, "slides"), files, "slides"))
            # Talk Highlights live next to the decks, under their own name (the site shows them where slides would be);
            # a talk that got a deck after all loses them here - slides in, then no highlights
            from . import highlights
            files = [os.path.join(self.dir, "highlights", highlights.name_for(k, self.ev)) for k in done
                     if not os.path.exists(os.path.join(self.slides_dir, "%s - %s.pdf" % (k, self.ev["title"])))]
            jobs.append(("highlights", static, os.path.join(static, "slides"), files, "talk highlights"))
            # ... and a deck rebuilt from a shared screen (highlights.py) ships under the deck's own name, so the
            # site shows it as the talk's slides - until the speaker's own deck, which has that name too, replaces it
            files = [os.path.join(self.dir, "highlights", highlights.deck_name(k, self.ev)) for k in done
                     if not os.path.exists(os.path.join(self.slides_dir, "%s - %s.pdf" % (k, self.ev["title"])))]
            jobs.append(("rebuilt", static, os.path.join(static, "slides"), files, "slides rebuilt from the shared screen"))
        elif done:
            self.note("slides not shipped: no conf42/static repo next to this one")
        git = lambda repo, *a: subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, timeout=300,
                                              encoding="utf-8", errors="replace")
        for kind, repo, dest, files, label in jobs:
            new = []
            # files copied by an earlier ship whose commit never happened are identical but untracked: they ship too
            # (2026-11-03: a ship that failed after copying left 24 transcripts uncommitted, and later ships skipped
            # them as "already there")
            st = git(repo, "status", "--porcelain", "--untracked-files=all", "--", os.path.relpath(dest, repo))
            pending = {os.path.basename(l[3:].strip().strip('"')) for l in st.stdout.splitlines() if l.strip()}
            for f in files:
                if not os.path.exists(f):
                    continue
                if os.path.getsize(f) > 95 * 1024 * 1024:    # GitHub refuses 100 MB, and the whole push with it
                    self.note("%s not shipped: %s is %d MB - over what the site's repo takes" % (label, os.path.basename(f), os.path.getsize(f) >> 20))
                    continue
                to = os.path.join(dest, os.path.basename(f))
                if os.path.exists(to) and filecmp.cmp(f, to, shallow=False):
                    if os.path.basename(to) in pending:
                        new.append(to)
                    continue
                shutil.copy2(f, to)
                new.append(to)
            if not new:
                continue
            git(repo, "pull", "--rebase", "--autostash", "-q")
            git(repo, "add", *[os.path.relpath(x, repo) for x in new])
            git(repo, "commit", "-q", "-m", "%s: %s (%d file%s, factory)" % (self.ev["title"], label, len(new),
                                                                          "" if len(new) == 1 else "s"))
            r = git(repo, "push", "-q")
            if r.returncode != 0:                      # one retry after a fresh rebase (GitHub resets now and then)
                git(repo, "pull", "--rebase", "--autostash", "-q")
                r = git(repo, "push", "-q")
            out[kind] = [os.path.basename(x) for x in new]
            self.note("shipped %d %s to the site%s" % (len(new), label, "" if r.returncode == 0
                                                         else " (commit made, push failed: %s)" % r.stderr[-200:]))
        return out

    # ---- the picture put right before the edit: zoom in to the slide, the overlay added (framing.py, 2026-12-03) --
    def framed(self, key):
        return os.path.join(self.dir, "mp4", key + ".framed.mp4")

    def src(self, key):
        """The video the talk is made from: its original in in/, or that with the picture put right (framing.py)."""
        f = self.framed(key)
        return f if os.path.exists(f) else os.path.join(self.inp, self.talk(key)["source"])

    def team(self, key):
        """Recorded by 2 to 4 people at home and joined (together.py): the picture is right as it is."""
        from . import intake
        return key in intake.team_talks(self.ev["short_url"])

    def frame_step(self, key):
        """Once per talk, before the render and the upload. Never fails the talk; what was done or why not is in
        t["framing"]. On a new runner (the file is gone, the talk not uploaded yet) it is simply done again."""
        from . import framing, highlights
        t = self.talk(key)
        with self.frame_locks.setdefault(key, threading.Lock()):
            was = t.get("framing") or {}
            if key == events.TEST_TALK or self.team(key) or str(self.cfg.get("framing", True)).lower() in ("false", "0", "no") \
                    or not highlights.since(self.cfg, self.ev):
                return
            if was and not was.get("retry") and (not was.get("done") or os.path.exists(self.framed(key))):
                return
            video = os.path.join(self.inp, t.get("source") or "-")
            if not os.path.isfile(video):
                return
            with self.lock:
                t["current"] = "picture"
                self.save()
            os.makedirs(os.path.dirname(self.framed(key)), exist_ok=True)
            rep = framing.make(video, self.ev["short_url"], self.framed(key), self.cfg, lambda m: self.note("%s: %s" % (key, m)))
            with self.lock:
                t["framing"] = rep
                self.save()
            if rep.get("retry"):
                self.note("%s: picture not put right this time - %s" % (key, rep.get("none")))

    # ---- slides put back into a talk whose screen never moved (reslide.py, Marek 2026-11-16) -------------------
    def reslide_step(self, key, raw, srt_path):
        """Once per talk, on Descript's export with its own transcript. Never fails the talk; what was decided is in
        the talk's state (t["reslide"]) and, when slides were put back, in its QA flags."""
        from . import reslide
        t = self.talk(key)
        if t.get("reslide") or key == events.TEST_TALK or self.team(key) or str(self.cfg.get("reslide", True)).lower() in ("false", "0", "no"):
            return
        pdf = os.path.join(self.slides_dir, "%s - %s.pdf" % (key, self.ev["title"]))
        if not os.path.exists(pdf):
            return
        talk = next((x for x in events.talks(self.ev) if x["speakers"] == key), {})
        rep = reslide.make(raw, pdf, srt_path, self.ev["short_url"], {"title": talk.get("title"), "speakers": key}, self.cfg, None, self.note)
        with self.lock:
            t["reslide"] = rep
            self.save()
        if rep.get("frozen") and not rep.get("done"):
            self.note("%s: the slides never change, and they could not be put back (%s)" % (key, rep.get("none")))

    # ---- Talk Highlights: a slide-less talk's interesting screen moments as a PDF (Marek 2026-11-16) -----------
    def highlights_step(self, key):
        """highlights.py does the work; the result (the PDF's name, or why there is none) is kept in the talk's state.
        Made once, from the talk's original video while it is on this machine; a redone talk gets new ones."""
        from . import highlights
        t = self.talk(key)
        if not highlights.since(self.cfg, self.ev) or (t.get("highlights") and not (t["highlights"] or {}).get("retry")) or self.team(key):
            return
        with self.lock:
            t["current"] = "highlights"
            self.save()
        rep = highlights.make(self, key, self.note)
        with self.lock:
            t["highlights"] = rep
            self.save()
        if rep.get("none"):
            self.note("%s: no Talk Highlights - %s" % (key, rep["none"]))

    # ---- proofread: Descript's transcript, checked for software-engineering words (Marek 2026-10-29) ----------
    def srt_path(self, t):
        return os.path.join(self.srt_dir, ("%s_%s.srt" % (self.ev["short_url"], t["name1"])).replace(" ", "_"))

    def proofread_step(self, key, srt_path):
        """Glossary + Claude fix the misheard words in the talk's transcript (see proofread.py). The Descript original
        is kept in srt/descript/, the fixes go to srt/proofread/<file>.json. Never fails the talk: without Claude the
        glossary fixes stand and the step is "partial" - ship tries Claude again."""
        t = self.talk(key)
        self.set(key, "proofread", "running", label="Claude reads the transcript")
        keep = os.path.join(self.srt_dir, "descript", os.path.basename(srt_path))
        if not os.path.exists(keep):
            os.makedirs(os.path.dirname(keep), exist_ok=True)
            shutil.copy2(srt_path, keep)
        row = next((x for x in events.talks(self.ev) if x["speakers"] == key or x["name1"] == t["name1"]), None)
        rep = proofread.proofread_file(srt_path, proofread.talk_context(self.ev, row), self.cfg)
        os.makedirs(os.path.join(self.srt_dir, "proofread"), exist_ok=True)
        with open(os.path.join(self.srt_dir, "proofread", os.path.basename(srt_path) + ".json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, indent=1, ensure_ascii=False)
        note = "%d fixes (%d glossary, %d Claude)" % (len(rep["fixes"]), rep["glossary"], rep["claude"])
        if rep["partial"]:
            note += " - glossary only: %s" % (rep["error"] or "Claude off in settings")
        self.set(key, "proofread", "done", fixes=len(rep["fixes"]), partial=rep["partial"], note=note)
        return rep

    def proofread_finished(self, done):
        """Finished talks whose transcript was never proofread (finished before 2026-10-29) or only by the glossary:
        proofread now, a few at a time, before ship copies them."""
        todo = [k for k, t in done.items() if os.path.exists(self.srt_path(t))
                and ((t["steps"].get("proofread") or {}).get("status") != "done" or t["steps"]["proofread"].get("partial"))]
        if not todo:
            return
        def one(k):
            try:
                self.proofread_step(k, self.srt_path(self.talk(k)))
            except Exception as ex:
                self.set(k, "proofread", "failed", error=str(ex)[:300])
        with ThreadPoolExecutor(int(self.cfg.get("proofread_parallel", 4))) as pool:
            list(pool.map(one, todo))

    def slides(self, talk_list=None):
        """Decks: match, one per talk, convert to PDF, rename for the site, compress under the limit (see slides.py).
        The report goes to slides.json (not state.json, so it never races a video run)."""
        rep = slides_mod.prepare(self.slides_dir, self.ev, talk_list or events.talks(self.ev),
                                 float(self.cfg.get("slides_max_mb", 5)))
        with open(os.path.join(self.dir, "slides.json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, indent=1, ensure_ascii=False)
        return rep

    # ---- 3.-9. one talk through Descript and back ----------------------------------------
    def process(self, key):
        t, cfg, d = self.talk(key), self.cfg, Descript()
        done = lambda s: (t["steps"].get(s) or {}).get("status") == "done"
        if not done("upload"):
            self.frame_step(key)                         # zoom in to the slide / the overlay added, before anything is rendered
        src = self.src(key)
        final = os.path.join(self.final_dir, "%s - %s.mp4" % (key, self.ev["title"]))
        raw = os.path.join(self.out, "_descript", key + ".mp4")      # Descript's download, before the loudness pass
        srt_path = os.path.join(self.srt_dir, ("%s_%s.srt" % (self.ev["short_url"], t["name1"])).replace(" ", "_"))
        progress = lambda step: (lambda label, percent=None: self.set(key, step, "running", label=label, percent=percent))
        try:
            with self.lock:
                t["error"] = None
            if "probe" not in t:
                t["probe"] = media.probe(src)
                t["resolution"] = media.pick_resolution(t["probe"]["width"], t["probe"]["height"], cfg["max_resolution"])
                self.save()
            # credit guard 1: a composition with this name already in the Descript project -> reuse it, never re-upload
            if not done("upload") and not self.state["project_id"]:
                with self.plock:
                    if not self.state["project_id"]:
                        self.state["project_id"] = d.find_project(cfg["project_name"].format(**self.ev))
            if not done("upload") and self.state["project_id"]:
                bad = set(t.get("broken_compositions") or [])
                existing = {c["name"]: c for c in d.project(self.state["project_id"]).get("compositions", [])
                            if c["id"] not in bad and (c.get("duration") or 0) >= MIN_TALK_SECONDS}
                if key in existing:
                    t["composition_id"] = existing[key]["id"]
                    self.set(key, "upload", "done", note="already in Descript, reused")
                    self.upload_settled(key)
            # render: a lean H.264/AAC mp4 (GPU) instead of the camera file - smaller, faster upload (Marek 2026-09-28)
            if done("upload") and not done("render"):
                self.set(key, "render", "done", note="not needed, already uploaded")
            if done("upload") and not done("health"):
                self.set(key, "health", "done", note="not needed, already uploaded")
            if not done("render"):
                fut = self.render_futures.get(key)
                if fut:
                    fut.result()                             # rendered in parallel at the start of the run
                else:
                    self.render_step(key)
            up = os.path.join(self.dir, "mp4", key + ".mp4")
            if not done("upload") and (t["steps"].get("render") or {}).get("file") == key + ".mp4":
                bad = media.verify(up, (t.get("probe") or {}).get("duration"))
                if bad:                                     # e.g. written into by a leftover ffmpeg: render it again
                    self.note("%s: rendered mp4 is damaged (%s) - rendering again" % (key, bad))
                    if os.path.exists(up):
                        os.remove(up)
                    t["steps"].pop("render", None)
                    self.render_step(key)
            if not os.path.exists(up) or (t["steps"].get("render") or {}).get("file") != key + ".mp4":
                up = src
            if not done("upload") and not done("health"):
                self.health_step(key, src, up)
            fixed = os.path.join(self.dir, "mp4", (t["steps"].get("health") or {}).get("file") or "-")
            if not done("upload") and os.path.exists(fixed):
                up = fixed                                   # the talk with its setup cut / sound fixed
            if not done("upload"):
                self.upload_turn(key)
                self.set(key, "upload", "running", label="uploading %.0f MB" % (os.path.getsize(up) / 1e6), percent=0)
                with self.plock:                                 # the first upload creates (or finds) the project
                    if not self.state["project_id"]:
                        self.state["project_id"] = d.find_project(cfg["project_name"].format(**self.ev))
                    if not self.state["project_id"]:
                        pid, cid, _ = d.import_file(up, key, project_name=cfg["project_name"].format(**self.ev),
                                                    on_progress=progress("upload"))
                        self.state["project_id"] = pid
                        self.save()
                        created = True
                    else:
                        created = False
                if not created:
                    again = len(t.get("broken_compositions") or [])
                    pid, cid, _ = d.import_file(up, key, project_id=self.state["project_id"], on_progress=progress("upload"),
                                                media_name=key if not again else "%s (upload %d)" % (key, again + 1))
                comp = next((c for c in d.project(self.state["project_id"]).get("compositions", []) if c["id"] == cid), {})
                if (comp.get("duration") or 0) < MIN_TALK_SECONDS:  # the file arrived broken: never build on it
                    self.forget_composition(key, cid)
                    raise RuntimeError("Descript got no usable video from the upload (%.0f s) - uploading again"
                                       % (comp.get("duration") or 0))
                t["composition_id"] = cid
                self.set(key, "upload", "done")
                self.upload_settled(key)
            pid, cid = self.state["project_id"], t["composition_id"]
            # credit guard 2: never pay for the same edit twice - the ledger of paid edits (survives a lost state file)
            # or a composition already shorter than its media (filler words / gaps were cut) means it's edited
            if not done("edit"):
                paid = self.ledger().get(cid)
                if not paid:
                    pr = d.project(pid)
                    comp = next((c for c in pr.get("compositions", []) if c["id"] == cid), {})
                    mfs = pr.get("media_files") or {}       # "<key>", or "<key>.mp4" / "<key> (upload 2).mp4" since 2026-11-03
                    mf = mfs.get(key) or next((v for n, v in mfs.items() if n.startswith((key + ".", key + " ("))), None) or {}
                    media_len = mf.get("duration") or 0
                    if comp and media_len and comp.get("duration", media_len) < media_len * 0.99:
                        paid = {"note": "composition already shorter than its media"}
                if paid:
                    self.set(key, "edit", "done", note="already edited in Descript, skipped (%s)" % (paid.get("note") or paid.get("at")))
            if not done("edit"):
                if self.state.get("edits_paused"):          # an earlier edit cost too much: no more paid edits this run
                    raise RuntimeError("edits paused: " + self.state["edits_paused"])
                self.set(key, "edit", "running")
                before = self.edited_lengths(d, pid, key)
                prompt = cfg["edit_prompt"]
                if self.team(key):                       # a word cut out of one voice would cut the others' picture
                    prompt = prompt.replace("Remove all filler words.", "Keep the filler words.")
                j = d.edit(pid, cid, prompt.format(composition=key, **cfg), on_progress=progress("edit"))
                credits = float(j["result"].get("ai_credits_used") or 0)
                self.record_edit(cid, key, credits)
                self.set(key, "edit", "done", report=j["result"].get("agent_response", ""), credits=credits, job_id=j.get("job_id"))
                cap = float(cfg.get("max_edit_credits") or 0)
                report = str(j["result"].get("agent_response") or "")
                others = strayed_mentions(report, [k for k in self.state["talks"] if k != key])
                changed = self.changed_lengths(d, pid, before)
                if re.search(r"\ball \d+ (clips|compositions)\b", report, re.I) or others or changed:   # it strayed into other talks
                    with self.lock:
                        self.state["edits_paused"] = "%s's edit %s - the AI editor may have edited other talks; check it in Descript, then clear edits_paused in state.json" % (
                            key, ("changed the length of " + ", ".join(changed)) if changed else
                            ("report mentions " + (", ".join(others) or "all clips")))
                    self.note("EDITS PAUSED: " + self.state["edits_paused"])
                elif cap and credits > cap:                 # an unusually expensive edit
                    with self.lock:
                        self.state["edits_paused"] = "%s's edit cost %.1f AI credits (limit %g) - check it in Descript, then clear edits_paused in state.json" % (key, credits, cap)
                    self.note("EDITS PAUSED: " + self.state["edits_paused"])
            if not done("publish"):
                self.set(key, "publish", "running")
                j = d.publish(pid, cid, t["resolution"], cfg["publish_access"], on_progress=progress("publish"))
                self.set(key, "publish", "done", job_id=j.get("job_id"), share_url=j["result"].get("share_url"),
                         download_url=j["result"].get("download_url"), expires=j["result"].get("download_url_expires_at"))
            if not done("download"):
                self.set(key, "download", "running")
                os.makedirs(os.path.dirname(raw), exist_ok=True)
                with requests.get(t["steps"]["publish"]["download_url"], stream=True, timeout=600) as r:
                    r.raise_for_status()
                    with open(raw + ".part", "wb") as f:
                        for chunk in r.iter_content(16 << 20):
                            f.write(chunk)
                os.replace(raw + ".part", raw)
                self.set(key, "download", "done")
            if not done("srt"):
                self.set(key, "srt", "running")
                with open(srt_path, "wb") as f:
                    f.write(d.srt(pid, cid))
                os.makedirs(os.path.join(self.srt_dir, "descript"), exist_ok=True)   # Descript's own, before proofread
                shutil.copy2(srt_path, os.path.join(self.srt_dir, "descript", os.path.basename(srt_path)))
                self.set(key, "srt", "done", file=os.path.basename(srt_path))
            if not done("proofread"):
                self.proofread_step(key, srt_path)
            if not done("chapters"):
                self.chapters_step(key, d)
            if not done("loudness"):
                self.reslide_step(key, raw, srt_path)   # a screen stuck on one slide: the deck put back by the transcript
                self.set(key, "loudness", "running", label="ffmpeg to %s LUFS" % cfg["loudness_lufs"])
                trim = self.plan_trim(key, raw, srt_path)
                media.normalize(raw, final, cfg["loudness_lufs"], cfg["true_peak_db"], trim.get("start"), trim.get("end"))
                self.apply_trim(key, srt_path)
                self.insert_step(key, final, srt_path)   # a clip the speaker sent to go inside the talk (insert.py)
                self.set(key, "loudness", "done", file=os.path.basename(final),
                         note="trimmed %.1f s at the start, %.1f s at the end" % (trim.get("start") or 0, trim.get("tail") or 0)
                         if trim.get("start") or trim.get("tail") else None)
            if not done("qa"):
                self.set(key, "qa", "running")
                lufs, peak = media.loudness(final)
                out = media.probe(final)
                hc = t["steps"].get("health") or {}           # the setup the health check cut is not the edit's cut
                sent = ((hc.get("end") or t["probe"]["duration"]) - (hc.get("start") or 0)) if hc.get("file") else t["probe"]["duration"]
                cut = 100 * (1 - out["duration"] / sent) if sent else 0
                flags = []
                if lufs is None or abs(lufs - cfg["loudness_lufs"]) > cfg["qa_loudness_tolerance"]:
                    flags.append("loudness %s LUFS" % lufs)
                if cut > cfg["qa_max_cut_percent"]:
                    flags.append("edit removed %.0f%% of the talk" % cut)
                if out["height"] and t["probe"]["height"] and min(out["width"], out["height"]) < 480:
                    flags.append("low resolution")
                ins = t.get("insert") or {}
                if ins.get("at") is not None:
                    flags.append("the speaker's clip (%d min) was put in at %s - check the join" % (round(ins["seconds"] / 60), _stamp(int(ins["at"]))))
                    cut = 100 * (1 - (out["duration"] - ins["seconds"]) / sent) if sent else 0
                jump = media.early_cut(final)               # opens on the speaker's setup (OBS, a desktop)?
                if jump is not None:
                    flags.append("picture changes at 0:%04.1f - check the start (setup screen?)" % jump)
                self.set(key, "qa", "done", lufs=lufs, peak=peak, minutes_before=round(t["probe"]["duration"] / 60, 1),
                         minutes_after=round(out["duration"] / 60, 1), cut_percent=round(cut, 1), flags=flags)
            self.highlights_step(key)                   # a talk without slides: its Talk Highlights (never fails it)
            with self.lock:
                t["current"] = None
                t["finished"] = now()
                self.save()
            self.note("done: %s" % key)
            if self.on_finished:
                try:
                    self.on_finished(key)
                except Exception as ex:                 # noqa: BLE001 - what follows a finished talk never fails it
                    self.note("after %s: %s" % (key, ex))
            self.publish()
        except Exception as ex:
            if "no video content" in str(ex) and t.get("composition_id"):
                self.forget_composition(key, t["composition_id"])
            with self.lock:
                t["error"] = "%s: %s" % (t.get("current") or "?", ex)
                cur = t.get("current")
                if cur:
                    t["steps"][cur] = {"status": "failed", "at": now(), "error": str(ex)[:500]}
                self.save()
            self.note("FAILED %s at %s: %s" % (key, t.get("current"), ex))
            traceback.print_exc()

    # ---- video health check, before the upload (Marek 2026-10-17) -----------------------------------
    def health_step(self, key, src, up):
        """Check the rendered talk locally before it costs Descript minutes and credits: sound on one channel only or
        two channels cancelling out is fixed, setup junk at the start / end (clicking around, the desktop before the
        slides, "stop sharing") is cut when nobody talks over it, and a talk with no usable sound is stopped here -
        it needs a new video from the speaker. The fixed talk is mp4/<key>.health.mp4, made in one encode from the
        speaker's original file, so the picture loses nothing."""
        t = self.talk(key)
        if not self.cfg.get("health_check", True):
            self.set(key, "health", "done", note="switched off in settings")
            return
        if self.team(key):                               # starts at the agreed moment, its sound was looked at when it was joined
            self.set(key, "health", "done", note="recorded as a team: checked when the parts were joined")
            return
        self.set(key, "health", "running", label="checking the sound and the start / end of the video")
        rep = media.health(up, self.cfg)
        info = {k: rep.get(k) for k in ("fixes", "flags", "start", "end", "length", "sound_percent", "audio")}
        if rep["block"]:
            with self.lock:
                t["needs_new_video"] = "; ".join(rep["block"])
            self.set(key, "health", "failed", **info)
            raise HealthBlocked("%s - not uploaded; ask the speaker for a new video" % "; ".join(rep["block"]))
        out = None
        if rep["start"] or rep["end"]:
            self.set(key, "health", "running", label="cutting the setup off: " + "; ".join(rep["fixes"]), percent=0)
            out = media.render(src, os.path.join(self.dir, "mp4", key + ".health.mp4"), start=rep["start"],
                               end=rep["end"], af=rep["af"], force=True,
                               on_progress=lambda label, percent=None: self.set(key, "health", "running",
                                                                                label="cutting the setup off - " + label, percent=percent))
        elif rep["af"]:
            self.set(key, "health", "running", label="fixing the sound: " + "; ".join(rep["fixes"]))
            out = media.fix_audio(up, os.path.join(self.dir, "mp4", key + ".health.mp4"), rep["af"])
        with self.lock:
            t.pop("needs_new_video", None)
        self.set(key, "health", "done", file=os.path.basename(out) if out else None,
                 note="; ".join(rep["fixes"] + rep["flags"]) or "all good", **info)
        if rep["fixes"]:
            self.note("%s: %s" % (key, "; ".join(rep["fixes"])))

    def chapters_step(self, key, d=None):
        """YouTube chapters from Descript's AI editor (read-only prompt, about 6 AI credits), cleaned to YouTube's
        rules and collected in <event>/chapters.txt. A reply that cannot be used is flagged, never fatal."""
        t, d = self.talk(key), d or Descript()
        self.set(key, "chapters", "running", label="Descript is writing chapters")
        row = next((r for r in youtube.talk_rows(self.ev) if r["speakers"] == key), None)
        room = youtube.budget(self.ev, self.cfg, key) if row else None
        text, res = d.chapters(self.state["project_id"], t["composition_id"], key,
                               on_progress=lambda label, percent=None: self.set(key, "chapters", "running",
                                                                                label=label, percent=percent),
                               title=row["title"] if row and len(row["title"]) > (room or 0) else None, title_room=room)
        m = re.search(r"^\s*TITLE:\s*(.+?)\s*$", text, re.M | re.I)
        if m and not t.get("yt_title"):
            with self.lock:
                t["yt_title"] = m.group(1).strip().strip('"')
        if res.get("project_changed"):
            self.note("%s: the chapters job reported a change to the project - check it in Descript" % key)
        length = (((t["steps"].get("qa") or {}).get("minutes_after") or 0) * 60) or None
        chapters, problem = youtube_chapters(text, length)
        self.set(key, "chapters", "done", chapters=chapters, credits=res.get("ai_credits_used"),
                 note=problem or "%d chapters" % len(chapters), raw=None if chapters else text[:500])
        if (t.get("trim") or {}).get("applied"):        # the video was trimmed already: move them with it
            self.shift_chapters(key)
        self.write_chapters()

    # ---- trim to the speech (Marek 2026-10-13) --------------------------------------------
    def plan_trim(self, key, raw, srt_path):
        """Where the finished video starts and ends: `trim_lead_seconds` before the first word and `trim_tail_seconds`
        after the last one (from the talk's transcript), when that cuts something worth cutting. Decided once and
        kept in state, so a retried loudness step cuts the same and the transcript is shifted only once."""
        t, cfg = self.talk(key), self.cfg
        if "trim" in t:
            return t["trim"]
        trim = {}
        cues = srt_cues(srt_path) if cfg.get("trim_to_speech", True) and os.path.exists(srt_path) else []
        if cues:
            lead, tail = float(cfg.get("trim_lead_seconds", 0.3)), float(cfg.get("trim_tail_seconds", 1.0))
            start = cues[0][0] - lead
            if 0.5 <= start <= 300:
                trim["start"] = round(start, 3)
            length = media.probe(raw)["duration"]
            end = cues[-1][1] + tail
            if length and length - end > 1.5:
                trim["end"], trim["tail"] = round(end, 3), round(length - end, 1)
        with self.lock:
            t["trim"] = trim
            self.save()
        return trim

    def apply_trim(self, key, srt_path):
        """After the trimmed render: move the transcript and the chapters to the new start (once)."""
        t = self.talk(key)
        trim = t.get("trim") or {}
        if trim.get("applied"):
            return
        if trim.get("start") and os.path.exists(srt_path):
            shift_srt(srt_path, trim["start"])
        with self.lock:
            trim["applied"] = True
            self.save()
        self.shift_chapters(key)

    def insert_step(self, key, final, srt_path):
        """talks.<k>.insert: the clip goes into the finished video where the picture matches its two reference
        pictures; the transcript and the chapters after it move on. A clip that cannot be put in fails the talk - it
        must not go out without it unnoticed."""
        from . import insert
        t = self.talk(key)
        ins = t.get("insert")
        if not ins:
            return
        self.set(key, "loudness", "running", label="putting the speaker's clip in")
        folder = os.path.join(self.dir, "inserts")
        os.makedirs(folder, exist_ok=True)
        clip = os.path.join(folder, os.path.basename(ins["name"]))
        if not os.path.exists(clip):
            from . import gdrive
            gdrive.Drive().download(ins["id"], clip, 0, self.note)
        refs = os.path.join(REPO_RUNS, self.ev["short_url"], "inserts")
        at = insert.locate(final, os.path.join(refs, ins["before"]), os.path.join(refs, ins["after"]))
        seconds = insert.splice(final, clip, at, final)
        if os.path.exists(srt_path):
            insert.shift_srt(srt_path, at, seconds)
        with self.lock:
            ins["at"], ins["seconds"] = at, round(seconds, 2)
            step = t["steps"].get("chapters") or {}
            if step.get("chapters"):
                step["chapters"] = insert.shift_chapters(step["chapters"], at, seconds, ins.get("title") or "Demo", _secs, _stamp)
            self.save()
        self.write_chapters()
        self.note("%s: the speaker's clip (%d s) is in at %s" % (key, seconds, _stamp(int(at))))

    def shift_chapters(self, key):
        t = self.talk(key)
        step, off = t["steps"].get("chapters") or {}, (t.get("trim") or {}).get("start") or 0
        if not off or not step.get("chapters") or step.get("trimmed"):
            return
        out = []
        for i, c in enumerate(step["chapters"]):
            sec = 0 if i == 0 else max(0, _secs(c["at"]) - int(round(off)))
            if out and sec - out[-1][0] < 10:
                continue
            out.append((sec, c["title"]))
        with self.lock:
            step["chapters"], step["trimmed"] = [{"at": _stamp(s), "title": x} for s, x in out], off
            self.save()

    def chapters_pass(self):
        """Chapters for finished talks that do not have them yet (talks processed before the step existed)."""
        todo = [k for k, t in self.state["talks"].items()
                if t.get("finished") and t.get("composition_id") and (t["steps"].get("chapters") or {}).get("status") != "done"]
        if todo:
            self.note("chapters for %d finished talk(s)" % len(todo))
        for k in todo:
            try:
                self.chapters_step(k)
            except Exception as ex:
                self.set(k, "chapters", "failed", error=str(ex)[:300])
                self.note("chapters failed for %s: %s" % (k, ex))
        self.write_chapters()

    def write_chapters(self):
        """<event>/YouTube items.txt: per talk, in the order of the event CSV, the YouTube title (<= 100 characters)
        and the description (abstract / event / CFP / Discord links + chapters), ready to paste."""
        rows_yt, out = youtube.talk_rows(self.ev), ["%s - YouTube items" % self.ev["title"],
                                                   "Per talk: the TITLE line goes in the YouTube title, everything under "
                                                   "DESCRIPTION into the description.", ""]
        ready, missing = 0, []
        for r in rows_yt:
            t = self.state["talks"].get(r["speakers"])
            ch = ((t or {}).get("steps", {}).get("chapters") or {}).get("chapters") if t else None
            if not ch:
                if t or not r["banished"]:              # a banished talk without a video is simply gone
                    missing.append(r["speakers"])
                continue
            title, lines = youtube.block(self.ev, self.cfg, r, ch, t.get("yt_title"))
            ready += 1
            out += ["=" * 78, "%s - %s" % (r["speakers"], r["title"]), "=" * 78,
                    "TITLE (%d of %d characters)" % (len(title), int((self.cfg.get("youtube") or {}).get("title_max") or 100)),
                    lines[0], "", "DESCRIPTION"] + lines[2:] + ["", ""]
        if missing:
            out += ["(not ready yet - no video or chapters: %s)" % ", ".join(missing)]
        with open(os.path.join(self.dir, "YouTube items.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        old = os.path.join(self.dir, "chapters.txt")
        if os.path.exists(old):
            os.remove(old)
        return ready

    def forget_composition(self, key, cid):
        """A composition without real video (cut-off upload): mark it broken, redo render/upload/edit/publish."""
        with self.lock:
            t = self.talk(key)
            t.setdefault("broken_compositions", [])
            if cid not in t["broken_compositions"]:
                t["broken_compositions"].append(cid)
            t["composition_id"] = None
            for step in ("upload", "edit", "publish", "download", "srt", "proofread", "loudness", "qa"):
                t["steps"].pop(step, None)
            if (t["steps"].get("render") or {}).get("note", "").startswith("not needed"):
                t["steps"].pop("render", None)
            self.save()
        self.note("%s: Descript composition %s has no video (broken upload) - will upload again" % (key, cid[:8]))

    def render_step(self, key):
        """Render one talk's source to a lean mp4 (GPU). Safe to call from the parallel pre-render pool."""
        t = self.talk(key)
        with self.render_locks.setdefault(key, threading.Lock()):
            if (t["steps"].get("render") or {}).get("status") == "done":
                return
            self.frame_step(key)
            src = self.src(key)
            self.set(key, "render", "running", label="rendering to mp4", percent=0)
            lean = os.path.join(self.dir, "mp4", key + ".mp4")
            os.makedirs(os.path.dirname(lean), exist_ok=True)
            used = media.render(src, lean, on_progress=lambda label, percent=None: self.set(
                key, "render", "running", label=label, percent=percent))
            # "source" when the render was not smaller: the source may be named like the lean file ("Kevin Brown.mp4")
            self.set(key, "render", "done", file=os.path.basename(used) if used != src else "source",
                     note="%.0f MB -> %.0f MB" % (os.path.getsize(src) / 1e6, os.path.getsize(used) / 1e6))

    def render_scheduler(self, need, slots, pool):
        """Start renders smallest first, up to `slots` at once. Three always run on the 5090 (two elsewhere) unless it
        runs hot; more start only while the GPU has headroom (encoder < 95 %, below 83 C, 2 GB VRAM free). Measured
        2026-09-28: the 5090's NVENC tops out near 940 fps in total, so extra sessions share it rather than add speed.
        The load is kept in state for the dashboard."""
        running = []
        def run_one(k):
            try:
                self.render_step(k)
                self.render_futures[k].set_result(True)
            except Exception as ex:
                self.render_futures[k].set_exception(ex)
        for k in need:
            while True:
                running = [f for f in running if not f.done()]
                g = media.gpu_status()
                with self.lock:
                    self.state["gpu"] = dict(g or {}, renders=len(running), slots=slots, at=now())
                roomy = g and (g["encoder"] or 0) < 95 and (g["temp"] or 0) < 83 and \
                    ((g["vram_total"] or 0) - (g["vram_used"] or 0)) > 2048
                base = min(3 if g and "5090" in g["name"] else 2, slots)   # the 5090's NVENC is saturated by ~3
                cool = not g or (g["temp"] or 0) < 83
                if (len(running) < base and cool) or (len(running) < slots and (roomy or not g)):
                    break
                time.sleep(5)
            running.append(pool.submit(run_one, k))
            time.sleep(3)                                 # let the new session show up in the encoder load
        while any(not f.done() for f in running):         # keep the GPU numbers fresh until the last render ends
            g = media.gpu_status()
            with self.lock:
                self.state["gpu"] = dict(g or {}, renders=sum(not f.done() for f in running), slots=slots, at=now())
            time.sleep(5)
        with self.lock:
            self.state["gpu"] = dict(media.gpu_status() or {}, renders=0, slots=slots, at=now())

    def kill_orphan_ffmpeg(self):
        """ffmpeg keeps running when its factory process is killed; left alone it keeps writing into this event's
        files. Close every ffmpeg working in this event's folder whose parent process is gone."""
        try:
            import psutil
        except ImportError:
            return
        mine = os.path.normcase(self.dir)
        for p in psutil.process_iter(["name", "cmdline", "ppid"]):
            try:
                if "ffmpeg" not in (p.info["name"] or "").lower():
                    continue
                if not any(mine in os.path.normcase(a) for a in (p.info["cmdline"] or [])):
                    continue
                if p.info["ppid"] and psutil.pid_exists(p.info["ppid"]):
                    continue
                p.kill()
                self.note("closed a leftover ffmpeg (pid %d) from a stopped run" % p.pid)
            except Exception:
                continue

    def check_compositions(self, keys):
        """Before a run: any talk whose Descript composition holds no real video gets a fresh upload."""
        if not self.state.get("project_id"):
            return
        comps = {c["id"]: c for c in Descript().project(self.state["project_id"]).get("compositions", [])}
        for k in keys:
            cid = self.talk(k).get("composition_id")
            if cid and (comps.get(cid, {}).get("duration") or 0) < MIN_TALK_SECONDS:
                self.forget_composition(k, cid)

    def upload_turn(self, key):
        """Wait until every talk before this one (A-Z) has uploaded or dropped out."""
        with self.up_cv:
            if key not in self.up_order:
                return
            before = self.up_order[:self.up_order.index(key)]
            ready = lambda: all(k in self.up_settled for k in before)
            if not ready():
                self.set(key, "upload", "running", label="waiting - uploads go in alphabetical order")
                self.up_cv.wait_for(ready)

    def upload_settled(self, key):
        with self.up_cv:
            self.up_settled.add(key)
            self.up_cv.notify_all()

    def process_with_retries(self, key, attempts=3, pause=120):
        """A failed talk is retried by the run itself (Descript hiccups, a dropped upload); only a talk that failed
        every attempt keeps its error for Marek. Out of credits (402) or paused edits are not retried."""
        t = self.talk(key)
        for n in range(1, attempts + 1):
            with self.lock:
                t["queued"] = None
                t["retry"] = None
            self.process(key)
            err = t.get("error") or ""
            if err or (t["steps"].get("upload") or {}).get("status") == "done":
                self.upload_settled(key)                 # a failed talk never holds up the uploads after it
            if "402" in err:                             # the factory's one email: "Need more Descript credits" (Marek 2026-11-13)
                from . import alerts
                alerts.credits_out(self.ev["title"], key, self.note)
            if not err or n == attempts or "402" in err or "edits paused" in err or err.startswith("health:"):
                return
            with self.lock:
                t["retry"] = "failed (%s) - trying again automatically in %d min, attempt %d of %d" % (
                    err[:120], pause // 60, n + 1, attempts)
                self.save()
            self.note("%s failed, retrying in %d min (attempt %d of %d)" % (key, pause // 60, n + 1, attempts))
            time.sleep(pause)

    def publish(self, force=False):
        """Push the progress to the unlisted page conf42.com/factory, at most every status_publish_minutes."""
        every = float(self.cfg.get("status_publish_minutes", 20)) * 60
        last = getattr(self, "_last_publish", 0)
        if not force and (every <= 0 or datetime.datetime.now().timestamp() - last < every):
            return
        self._last_publish = datetime.datetime.now().timestamp()
        try:
            from . import app
            self.note("status page: %s" % app.publish_status())
        except Exception as ex:
            self.note("status page not updated: %s" % ex)

    def run(self, only=None, force=False):
        # machine lock: one computer per event (two would cancel each other's Descript uploads)
        from . import app
        holder = app.lock_holder(self.ev["short_url"])
        if holder and not force:
            msg = ("%s is already being processed on %s (last seen %s). Stop it there first, or start this one with "
                   "--force if that machine is off." % (self.ev["title"], holder.get("name") or "another machine", holder.get("at")))
            self.note("NOT STARTED: " + msg)
            self.launch_log([], started=now(), refused=msg)
            raise SystemExit(msg)
        self.state["run_started"] = started = now()
        self.save()
        self.publish(force=True)                     # claims the lock (and updates conf42.com/factory)
        keys = [k for k, t in self.state["talks"].items() if not t.get("finished") and (not only or k in only)]
        def size(k):
            try:
                return os.path.getsize(os.path.join(self.inp, self.state["talks"][k]["source"]))
            except (OSError, KeyError):
                return 0
        keys.sort(key=lambda k: k.casefold())        # A-Z: the Descript project lists talks in upload order (was smallest first)
        with self.up_cv:
            self.up_order = list(keys)
            self.up_settled = {k for k in keys if (self.talk(k)["steps"].get("upload") or {}).get("status") == "done"}
        with self.lock:                              # a fresh queue: stale "running" steps and old errors are gone
            for i, k in enumerate(keys):
                t = self.state["talks"][k]
                for step in list(t["steps"]):
                    if (t["steps"][step] or {}).get("status") in ("running", "failed"):
                        del t["steps"][step]
                t.update(current=None, error=None, retry=None, queued=i + 1, size_mb=round(size(k) / 1e6),
                         minutes=round((t.get("probe") or {}).get("duration", 0) / 60, 1) or None)
            self.save()
        self.note("processing %d talk(s), %d at a time" % (len(keys), self.cfg["parallel_talks"]))
        if self.state.get("project_id"):             # uploads left hanging by a stopped run block the whole project
            try:
                gone = Descript().cancel_orphan_uploads(self.state["project_id"])
                if gone:
                    self.note("cancelled %d Descript upload(s) left over from a stopped run" % len(gone))
            except Exception as ex:
                self.note("could not check for leftover Descript uploads: %s" % ex)
        self.kill_orphan_ffmpeg()
        try:
            self.check_compositions(keys)
        except Exception as ex:
            self.note("could not check the Descript compositions: %s" % ex)
        need = [k for k in keys if (self.talk(k)["steps"].get("render") or {}).get("status") != "done"
                and (self.talk(k)["steps"].get("upload") or {}).get("status") != "done"]
        slots = media.render_slots(self.cfg.get("render_parallel", "auto"))
        render_pool = ThreadPoolExecutor(max_workers=slots)
        self.render_futures = {k: Future() for k in need}
        if need:
            self.note("rendering %d talk(s) to mp4, up to %d at a time (GPU-watched)" % (len(need), slots))
            threading.Thread(target=self.render_scheduler, args=(need, slots, render_pool), daemon=True).start()
        stop = threading.Event()
        def beat():                                  # keep the heartbeat fresh while Descript jobs are quiet
            while not stop.wait(30):
                self.save()
        threading.Thread(target=beat, daemon=True).start()
        with ThreadPoolExecutor(max_workers=max(1, int(self.cfg["parallel_talks"]))) as pool:
            list(pool.map(self.process_with_retries, keys))
        stop.set()
        render_pool.shutdown(wait=True)
        try:
            self.chapters_pass()
        except Exception as ex:
            self.note("chapters pass failed: %s" % ex)
        shipped = None
        try:
            shipped = self.ship()
        except Exception as ex:                          # the whole traceback: "[WinError 2]" alone was not enough (2026-11-03)
            import traceback
            self.note("shipping transcripts / slides failed: %s | %s" % (ex, " / ".join(
                traceback.format_exc().strip().splitlines()[-6:])))
        self.note("run finished")
        self.launch_log(keys, started=started, shipped=shipped)
        with self.lock:
            self.state["runner"] = {"pid": None, "at": now(), "finished": True}
            write_json(self.state_path, self.state)
        self.publish(force=True)                     # also commits LAUNCHES.md

    def launch_log(self, keys, started, shipped=None, refused=None):
        """A short entry per launch, newest first, in _db/factory_runs/<event>/LAUNCHES.md (Marek 2026-11-04: the event
        ran on Windows, then on the Mac, and Claude had to piece together from Descript what was already done). Claude
        reads it before every launch; it is in git, so both machines see it."""
        try:
            lines = ["## %s · %s · %s" % (started[:16].replace("T", " "), machine.machine_name(self.cfg),
                                          self.launch.get("cmd") or "run")]
            if self.launch.get("sources"):
                lines.append("- sources: " + ", ".join(os.path.basename(x) for x in self.launch["sources"]))
            if self.launch.get("drive"):
                lines.append("- Drive: " + self.launch["drive"])
            if refused:
                lines.append("- NOT STARTED: " + refused)
            else:
                ts = self.state["talks"]
                out = []
                for k in keys:
                    t = ts.get(k) or {}
                    flags = (t["steps"].get("qa") or {}).get("flags") or [] if t.get("steps") else []
                    out.append(k + (" - done" if t.get("finished") else " - FAILED: %s" % (t.get("error") or "unfinished"))
                               + (" (flags: %s)" % ", ".join(map(str, flags)) if flags else ""))
                lines.append("- processed: " + ("; ".join(out) if out else "nothing new"))
                lines.append("- finished before, untouched: %d" % sum(1 for k, t in ts.items() if t.get("finished") and k not in keys))
                if shipped is None:
                    lines.append("- ship: FAILED (see state.json log)")
                else:
                    lines.append("- ship: %d transcripts, %d decks" % (len(shipped.get("srt", [])), len(shipped.get("slides", []))))
                errs = [x.split("  ", 1)[-1] for x in self.state.get("log", []) if x[:19] >= started[:19]
                        and any(w in x for w in ("failed", "FAILED", "paused", "could not"))]
                if errs:
                    lines.append("- problems: " + " | ".join(errs[-5:]))
            if self.state.get("project_id"):
                try:
                    p = Descript().project(self.state["project_id"])
                    lines.append("- Descript project %s: %d compositions, %d published" % (
                        p.get("name") or self.state["project_id"], len(p.get("compositions", [])), len(p.get("publishes", []))))
                except Exception as ex:                  # noqa: BLE001 - the log must never stop a run
                    lines.append("- Descript project: not read (%s)" % ex)
            dest = os.path.join(REPO_RUNS, self.ev["short_url"])
            os.makedirs(dest, exist_ok=True)
            path = os.path.join(dest, LAUNCHES)
            old = open(path, encoding="utf-8").read().split("\n", 2)[-1].lstrip("\n") if os.path.exists(path) else ""
            head = "# %s - factory launches (newest first, written by the factory)\n\n" % self.ev["title"]
            with open(path, "w", encoding="utf-8") as f:
                f.write(head + "\n".join(lines) + "\n\n" + old)
        except Exception as ex:                          # noqa: BLE001
            self.note("launch log not written: %s" % ex)


def proofread_site(short_url, only=None, push=True, log=print):
    """Proofread the transcripts an event already has on the site (src/srt/<short_url>_*.srt), in place, then commit
    and push the changed ones - for talks shipped before the proofread step existed, or by hand. The fixes are listed
    in _db/factory_runs/<short_url>/proofread.json. Returns that report."""
    cfg, ev = settings(), events.event(short_url)
    site_srt = os.path.join(events.REPO, "srt")
    talk_list = events.talks(ev)
    rows = {("%s_%s" % (short_url, t["name1"])).replace(" ", "_"): t for t in talk_list}
    files = sorted(glob.glob(os.path.join(site_srt, short_url + "_*.srt")))
    if only:
        files = [f for f in files if only.replace(" ", "_").lower() in os.path.basename(f).lower()]

    def row(path):                                  # file names can be cut short: "Alagar_Raja_Govindasa"
        stem = os.path.splitext(os.path.basename(path))[0]
        return rows.get(stem) or next((t for k, t in rows.items() if k.startswith(stem) or stem.startswith(k)), None)

    def one(path):
        r = proofread.proofread_file(path, proofread.talk_context(ev, row(path)), cfg)
        log("  %-55s %2d fixes (%d glossary, %d Claude)%s" % (r["file"], len(r["fixes"]), r["glossary"], r["claude"],
                                                             " PARTIAL: " + str(r["error"]) if r["partial"] else ""))
        return r

    log("%s: proofreading %d transcripts" % (ev["title"], len(files)))
    with ThreadPoolExecutor(int(cfg.get("proofread_parallel", 4))) as pool:
        reps = list(pool.map(one, files))
    dest = os.path.join(REPO_RUNS, short_url, "proofread.json")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    old = {}
    if os.path.exists(dest):
        with open(dest, encoding="utf-8") as f:
            old = {r["file"]: r for r in json.load(f)}
    old.update({r["file"]: dict(r, at=now()) for r in reps})
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(sorted(old.values(), key=lambda r: r["file"]), f, indent=1, ensure_ascii=False)
    git = lambda *a: subprocess.run(["git", "-C", events.REPO] + list(a), capture_output=True, text=True, timeout=300)
    changed = [l[3:] for l in git("status", "--porcelain", "--", "srt", os.path.relpath(dest, events.REPO)).stdout.splitlines()
               if l[3:].startswith("srt/" + short_url + "_") or l[3:].endswith("proofread.json")]
    if push and changed:
        git("add", *changed)
        git("commit", "-q", "-m", "%s: transcripts proofread (%d fixes in %d files, factory)" % (
            ev["title"], sum(len(r["fixes"]) for r in reps), sum(1 for r in reps if r["fixes"])))
        git("pull", "--rebase", "--autostash", "-q")
        if git("push", "-q").returncode != 0:
            git("pull", "--rebase", "--autostash", "-q")
            git("push", "-q")
    return reps


def _srt_time(s):
    h, m, rest = s.strip().split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0


def _srt_stamp(x):
    ms = int(round(x * 1000))
    return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def srt_cues(path):
    """[(start, end)] seconds of every cue in an SRT file."""
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return [(_srt_time(a), _srt_time(b)) for a, b in re.findall(r"(\d+:\d+:\d+,\d+)\s*-->\s*(\d+:\d+:\d+,\d+)", f.read())]


def shift_srt(path, by):
    """Move every cue `by` seconds earlier (the video was trimmed at the start); cues that end before 0 are dropped,
    the rest renumbered."""
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        blocks = re.split(r"\n\s*\n", f.read().replace("\r\n", "\n").strip())
    out = []
    for b in blocks:
        lines = b.split("\n")
        i = next((k for k, l in enumerate(lines) if "-->" in l), None)
        if i is None:
            continue
        a, z = [_srt_time(x) - by for x in lines[i].split("-->")]
        if z <= 0:
            continue
        out.append("%d\n%s --> %s\n%s" % (len(out) + 1, _srt_stamp(max(0, a)), _srt_stamp(z), "\n".join(lines[i + 1:])))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(out) + "\n")


def _secs(stamp):
    parts = [int(x) for x in stamp.split(":")]
    return parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]


def _stamp(sec):
    return "%d:%02d:%02d" % (sec // 3600, sec % 3600 // 60, sec % 60) if sec >= 3600 else "%d:%02d" % (sec // 60, sec % 60)


def youtube_chapters(text, length=None):
    """Chapter lines -> [{"at", "title"}] that YouTube accepts: first at 0:00, ascending, >= 10 s apart, inside the
    video, at least 3. Returns (chapters, problem or None)."""
    found = []
    for line in (text or "").splitlines():
        m = re.match(r"^[-*\s]*\(?(\d{1,2}(?::\d{2}){1,2})\)?[\s:\-]*(.+)$", line.strip())
        if m and m.group(2).strip():
            found.append((_secs(m.group(1)), m.group(2).strip().strip("-").strip()))
    found.sort()
    out = []
    for sec, title in found:
        if length and sec >= length - 5:
            continue
        if out and sec - out[-1][0] < 10:
            continue
        out.append((sec, title))
    if out and out[0][0] != 0:
        out[0] = (0, out[0][1])
    if len(out) < 3:
        return [], "Descript gave %d usable chapter(s) - YouTube needs 3+" % len(out)
    return [{"at": _stamp(s), "title": t} for s, t in out], None


def summary(state):
    talks = state.get("talks", {})
    fin = [k for k, t in talks.items() if t.get("finished")]
    failed = [k for k, t in talks.items() if t.get("error")]
    running = {k: t.get("current") for k, t in talks.items() if t.get("current") and not t.get("error")}
    flagged = {k: t["steps"]["qa"]["flags"] for k, t in talks.items() if (t["steps"].get("qa") or {}).get("flags")}
    for k, t in talks.items():
        for f in (t["steps"].get("health") or {}).get("flags") or []:
            flagged.setdefault(k, []).append(f)
    for k, t in talks.items():
        if t.get("drive_newer"):
            flagged.setdefault(k, []).append("newer video on Drive (%s) - redo" % t["drive_newer"]["uploaded"][:16])
    return {"matched": len(talks), "in_csv": len(state.get("talks_in_csv", [])), "finished": fin, "failed": failed,
            "running": running, "flagged": flagged, "unmatched": state.get("unmatched", []),
            "missing_videos": [s for s in state.get("talks_in_csv", []) if s not in talks],
            "needs_new_video": {k: t["needs_new_video"] for k, t in talks.items() if t.get("needs_new_video")}}
