"""The cloud factory (Marek 2026-11-13): one pass in GitHub Actions (.github/workflows/factory-cloud.yml).

    python -m factory cloud [<short_url> ...|all] [--dry-run] [--no-claude] [--no-youtube]

1. intake: tidy the new conf42.com/record uploads in Drive "Auto upload" (intake.py) - accepted talks land in the
   event's in/ + slides/, named after the talk.
2. factory: for every event that came through Auto upload (or that is named), the normal pipeline (pipeline.Run:
   render/health, Descript upload + edit + publish + download, SRT + proofread, chapters, loudness, QA, slides, ship).
   A fresh runner has no source files: talks that are not in Descript yet get theirs again from Drive (the intake
   record keeps the file id), talks already uploaded to Descript need none.
3. youtube: a talk goes up to YouTube the moment it is finished (Marek 2026-11-16: "as they are finished, rather
   than batched in the end"), unlisted, with title / description / chapters / thumbnail / captions / playlist
   (ytupload.py; skipped until it is configured). The pass ends with one more sweep for anything left over.
4. the run state, intake.json and conf42.com/factory are committed + pushed (app.publish_status does the status).
5. what needs a look goes to _db/factory_runs/problems.json, which the factory's pages show as a yellow pill
   (problems.py; Marek 2026-11-16: "any failed runs and problems should be printed out in the factory").

Old upload folders (Marek 2026-11-13, MLOps 2026): an event whose speakers were sent the earlier link-shared Drive
folder ("Talks - your talk video recording" + "Slides - your deck in .pdf", free file names) has that folder in
settings.yml `cloud_drive_folders`. Each pass reads it after the intake, like `python -m factory drive` on a PC:
files are matched to the lineup by the speaker's name in the file name, new ones are downloaded and go through the
same pipeline. A talk that came through Auto upload ignores the old folder (the new way wins); a new version of a
talk that is already in Descript is never redone by itself (flagged "newer video on Drive - redo"); a deck that
names no speaker is opened and matched by its first slide (legacy_content - the video called like it goes with it);
what still names nobody is listed in the pass summary and left alone. Nothing in that folder is ever moved or deleted.

The same talk in several places (Marek 2026-11-15): speakers upload twice to be safe - through conf42.com/record
AND by hand, or into the old folder as well. That is normal, not a problem. One source owns a talk, in this order:
    1. conf42.com/record (Auto upload: accepted, or held for Marek)
    2. the Manual upload folder (settings cloud_manual_folder; one folder for every event, files matched by the
       speaker's name against the lineups of the events around today, a conference named in the file name decides)
    3. the event's old upload folder (cloud_drive_folders)
A lower source's video of an owned talk is ignored without a flag; its deck is only taken when the owner brought none.

--dry-run: intake decides but moves nothing and writes nothing into the factory; no Descript, no YouTube.
The lock is the same as on the PCs (_db/factory.json, one machine per event); the cloud's machine id is "cloud".
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import tempfile
import threading
import traceback

from . import app, drive as linkdrive, events, gdrive, intake, pipeline, sheetcsv, together


def summary_md(lines):
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def legacy_folders(cfg, slugs=None):
    """{short_url: Drive folder id} - the events with an old link-shared upload folder (settings cloud_drive_folders)."""
    return {s: linkdrive.folder_id(str(link)) for s, link in (cfg.get("cloud_drive_folders") or {}).items()
            if link and (not slugs or s in slugs)}


def manual_folder(cfg):
    link = str(cfg.get("cloud_manual_folder") or "").strip()
    return linkdrive.folder_id(link) if link else None


def active_events(cfg, base=()):
    """{short_url: event} the Manual upload folder is read for: the events of this pass (base) and every event from
    cloud_manual_days_after days ago to cloud_manual_days_before days ahead."""
    today, out = datetime.date.today(), {}
    after, before = int(cfg.get("cloud_manual_days_after", 45)), int(cfg.get("cloud_manual_days_before", 75))
    for e in events.all_events():
        slug = e["short_url"]
        try:
            day = datetime.date.fromisoformat(str(e.get("date", ""))[:10])
        except ValueError:
            day = None
        if slug in base or (day and -after <= (day - today).days <= before):
            try:
                ev = events.event(slug)
                if os.path.exists(ev["db_path"]):
                    out[slug] = ev
            except KeyError:
                pass
    return out


def sheet_first(active, slugs=None, today=None):
    """The events whose sheet tab goes to the site CSV at the start of a pass: the ones named for this pass, else
    those that have started (the factory's own events - a future lineup ships when Marek says so)."""
    if slugs:
        return {s: ev for s, ev in active.items() if s in slugs}
    today = today or datetime.date.today()
    out = {}
    for s, ev in active.items():
        try:
            if datetime.date.fromisoformat(str(ev.get("date", ""))[:10]) <= today:
                out[s] = ev
        except ValueError:
            pass
    return out


def _tagged(name, ev):
    """Does a file name carry the event's short tag - its short_url ("chaos2026") or the first word of its name with
    the year ("Chaos-2026", "Chaos 2026")?"""
    raw = re.sub(r"[^a-z0-9]+", " ", name.lower())
    year = str(ev.get("year") or str(ev.get("date", ""))[:4])
    first = (events._norm(ev.get("name", "")).split() or [""])[0]
    tags = {str(ev.get("short_url", "")).lower()} | ({first + year, first + " " + year} if first and year else set())
    return any(t and re.search(r"(^| )%s( |$)" % re.escape(t), raw) for t in tags)


def deck_pages(path):
    """(first slide's text, the first pages' text) of a PDF or PPTX deck; ("", "") when it cannot be read."""
    try:
        if path.lower().endswith(".pdf"):
            from pypdf import PdfReader
            pages = [(p.extract_text() or "") for p in PdfReader(path).pages[:5]]
        elif path.lower().endswith(".pptx"):
            import html
            import zipfile
            with zipfile.ZipFile(path) as z:
                pages = []
                for i in range(1, 6):
                    try:
                        xml = z.read("ppt/slides/slide%d.xml" % i).decode("utf-8", "ignore")
                    except KeyError:
                        break
                    pages.append(html.unescape(" ".join(re.findall(r"<a:t>([^<]*)</a:t>", xml))))
        else:
            return "", ""
    except Exception:                                    # noqa: BLE001 - a deck that won't open says nothing
        return "", ""
    first = pages[0] if pages else ""
    if len(events.telling(first)) < 3 and len(pages) > 1:    # a cover that is one picture: the next page counts too
        first = " ".join(pages[:2])
    return first, " ".join(pages)


SCANNED = []                                             # (slug, talk, first slide) of the decks opened this pass
MANUAL_READ_MAX = 120 * 1024 * 1024                      # decks above this are not opened to see whose they are
READS = {}                                               # what opening a deck said last time (deck_reads.json)
READS_PATH = os.path.join(intake.REPO_RUNS, "deck_reads.json")
READS_KEEP_DAYS = 120


def reads_load():
    """The decks already opened on earlier passes: a deck is fetched and read once, not on every pass. Kept in the
    repo without file names or Drive ids (a hash of them), only the lineup's own speaker name."""
    try:
        with open(READS_PATH, encoding="utf-8") as f:
            READS.update(json.load(f))
    except (OSError, ValueError):
        pass


def reads_save():
    today = datetime.date.today()
    for k in [k for k, v in READS.items()
              if (today - datetime.date.fromisoformat(v.get("seen", "2000-01-01"))).days > READS_KEEP_DAYS]:
        del READS[k]
    try:
        old = open(READS_PATH, encoding="utf-8").read()
    except OSError:
        old = ""
    new = json.dumps(READS, indent=1, sort_keys=True) + "\n"
    if READS and {k: dict(v, seen="") for k, v in READS.items()} != \
            {k: dict(v, seen="") for k, v in (json.loads(old) if old.strip() else {}).items()}:
        with open(READS_PATH, "w", encoding="utf-8") as f:
            f.write(new)


def whose(f, pool, read, cache=None):
    """(talk, why, first slide) - the talk of pool a deck is, by its content. pool: talks, each with _slug. The answer
    is remembered for this very file and this very list of talks, so the deck is not fetched again next pass; a
    changed lineup or a changed file is read afresh. A deck that could not be read is not remembered."""
    cache = READS if cache is None else cache
    sig = "|".join(str(f.get(k) or "") for k in ("id", "size", "fileSize", "modifiedDate", "modifiedTime", "md5Checksum"))
    key = hashlib.sha1(sig.encode()).hexdigest()[:20]
    lineup = hashlib.sha1(json.dumps(sorted((t.get("_slug") or "", t["speakers"], t.get("title") or "", t.get("abstract") or "")
                                            for t in pool)).encode()).hexdigest()[:20]
    today = datetime.date.today().isoformat()
    hit = cache.get(key)
    if hit and hit.get("lineup") == lineup:
        t = next((t for t in pool if t["speakers"] == hit.get("talk") and (t.get("_slug") or "") == hit.get("slug", "")), None)
        if t or not hit.get("talk"):
            hit["seen"] = today
            return t, hit.get("why") or "read on an earlier pass: no talk it clearly is", ""
    first, more = read(f)
    t, why = events.by_content(first, more, pool)
    if t:
        cache[key] = {"lineup": lineup, "talk": t["speakers"], "slug": t.get("_slug") or "", "why": why, "seen": today}
    elif first.strip() or more.strip():
        cache[key] = {"lineup": lineup, "seen": today}
    return t, why, first


def manual_reader(api=None):
    """read(file) -> (first slide, first pages) for the Manual upload folder's decks: the file is fetched to a
    throw-away folder, read, and gone."""
    def read(f):
        ext = os.path.splitext(f["title"])[1].lower()
        if ext not in (".pdf", ".pptx"):
            return "", ""
        try:
            size = int(f.get("size") or f.get("fileSize") or 0)
        except (TypeError, ValueError):
            size = 0
        if size > MANUAL_READ_MAX:
            return "", ""
        tmp = tempfile.mkdtemp(prefix="manual-read-")
        try:
            dest = os.path.join(tmp, "deck" + ext)
            (api.download if api else linkdrive.download)(f["id"], dest, size)
            return deck_pages(dest)
        except Exception:                                # noqa: BLE001 - not read = left for Marek, as before
            return "", ""
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return read


def manual_claims(files, active, read=None):
    """Which event each file of the Manual upload folder belongs to. files: [{title, ...}] (linkdrive.list_folder),
    active: {slug: event}. Returns ({slug: {talk key: {"video": bool, "deck": bool}}}, {title: slug},
    [lines about the files nobody takes]). A file goes to an event when a speaker of its lineup is in the file name;
    when the name fits several events, the conference named in the file name decides. A file the name does not
    settle is opened (read(file) -> (first slide, first pages), decks only): its first slide is compared with the
    titles and abstracts of the lineups' talks, the purged ones too, and a video called like that deck goes with it.
    What is still unclear is left for Marek (never guessed)."""
    lineups = {s: events.talks(ev) for s, ev in active.items()}
    claims, owner, left = {}, {}, []
    doubt = []                                           # (file, {slug: talk} the name fits - or {} for nobody)

    def take(name, slug, t, video):
        owner[name] = slug
        c = claims.setdefault(slug, {}).setdefault(t["speakers"], {"video": False, "deck": False})
        c["video" if video else "deck"] = True

    def base(name):
        return re.sub(r"[^a-z0-9]+", " ", os.path.splitext(name)[0].lower()).strip()
    names = [f["title"] for f in files]
    files = list(files) + [None]                         # None: the name pass is over, the doubtful ones are opened
    for f in files:
        if f is None:
            settled = {}                                 # {base name: (slug, talk)} - for the video beside a deck
            for g, fits in doubt:
                if not read or g["title"].lower().endswith(pipeline.VIDEO_EXT):
                    continue
                pool = [(s, t) for s, t in fits.items()] or \
                       [(s, t) for s, tl in lineups.items() for t in tl if t["speakers"] != events.TEST_TALK]
                t, why, first = whose(g, [dict(t, _slug=s) for s, t in pool], read)
                if t:
                    settled[base(g["title"])] = (t["_slug"], t, why)
                    if first:                            # read this pass (not remembered): its title is looked at too
                        SCANNED.append((t["_slug"], t, first))
            for g, fits in doubt:
                name = g["title"]
                hit = settled.get(base(name))
                if hit:
                    slug, t, why = hit
                    events.alias(name, t["speakers"])
                    take(name, slug, t, name.lower().endswith(pipeline.VIDEO_EXT))
                    left.append("- by its content: `%s` is %s (%s): %s" % (name, t["speakers"], slug, why))
                elif fits:
                    left.append("- left: `%s` - the speaker is on %s and the file names no single conference" % (name, " and ".join(sorted(fits))))
                else:
                    left.append("- left: `%s` - no speaker of an upcoming or recent lineup in the file name" % name)
            break
        name = f["title"]
        video = name.lower().endswith(pipeline.VIDEO_EXT)
        if not video and not name.lower().endswith(pipeline.SLIDE_EXT):
            continue
        stem = " %s " % events._norm(os.path.splitext(name)[0])
        fits = {s: events.match(name, tl)[0] for s, tl in lineups.items()}
        fits = {s: t for s, t in fits.items() if t and t["speakers"] != events.TEST_TALK}
        if len(fits) > 1:
            named = [s for s in fits if " %s " % events._norm(active[s]["name"]) in stem]
            if len(named) != 1:                          # "Chaos-2026", "Chaos2026", "chaos2026": the short name + year
                named = [s for s in fits if _tagged(name, active[s])]
            if len(named) != 1:                          # the file carries one of the talks' titles (4+ words in a row)
                runs = {s: events.title_run(stem.strip(), t.get("title", "")) for s, t in fits.items()}
                named = [s for s, n in runs.items() if n >= 4 and n == max(runs.values())]
            if len(named) != 1:
                doubt.append((f, fits))
                continue
            fits = {named[0]: fits[named[0]]}
        if not fits:
            doubt.append((f, {}))
            continue
        (slug, t), = fits.items()
        take(name, slug, t, video)
    return claims, owner, left


def auto_owned(slug):
    """{talk: {"source": "conf42.com/record", "deck": bool}} - the talks conf42.com/record owns: accepted, or held
    for Marek (a copy from a lower source must not slip past a hold)."""
    p = os.path.join(intake.REPO_RUNS, slug, "intake.json")
    out = {}
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            st = json.load(f)
            for k in together.waiting_talks(st.get("teams")):
                out[k] = {"source": "conf42.com/record/team", "deck": False}
            for r in st.get("items", {}).values():
                if r.get("outcome") in ("accept", "hold") and r.get("talk"):
                    o = out.setdefault(r["talk"], {"source": "conf42.com/record", "deck": False})
                    o["deck"] = o["deck"] or bool(r.get("slides_id"))
    return out


def auto_talks(slug):
    """The talks of an event that came through Auto upload (accepted by the intake)."""
    p = os.path.join(intake.REPO_RUNS, slug, "intake.json")
    if not os.path.exists(p):
        return set()
    with open(p, encoding="utf-8") as f:
        return {r.get("talk") for r in json.load(f).get("items", {}).values() if r.get("outcome") == "accept" and r.get("talk")}


def newest_uploads(run, fid, mine=None, api=None):
    """{talk: upload time of its newest video in the folder} - a talk uploaded several times is made from the last."""
    talk_list, out = events.talks(run.ev), {}
    for f in pipeline.drive_files(fid, api):
        name = f["title"]
        if not name.lower().endswith(pipeline.VIDEO_EXT) or (mine and not mine(name)):
            continue
        t, _ = events.match(name, talk_list)
        if not t:
            continue
        try:
            up = pipeline.drive_size(f, api)[1]
        except Exception:                                # noqa: BLE001 - a file Drive won't describe counts for nothing
            continue
        out[t["speakers"]] = max(out.get(t["speakers"], ""), up or "")
    return out


def legacy_verdict(run, auto, talk_list, name, size, up, old, here="the old folder", newest=None):
    """What the cloud does with one file of an old upload folder or the Manual upload folder: (True / False /
    "ignore" / None for drive_fetch, why). The runner starts empty, so "fetched before" only counts once the talk is
    in Descript. auto = the talks a higher source owns: a set, or {talk: {"source": its name, "deck": it has one}}."""
    video = name.lower().endswith(pipeline.VIDEO_EXT)
    t, _ = events.match(name, talk_list)
    key = t["speakers"] if t else None
    if not key:
        return False, "no speaker of the lineup in the file name - not taken"
    if key in auto:
        own = auto[key] if isinstance(auto, dict) else {"source": "conf42.com/record", "deck": True}
        if video or own.get("deck"):
            return "ignore", "%s came through %s - %s is ignored" % (key, own.get("source"), here)
    mine = run.state["talks"].get(key)
    if not video:
        # a PowerPoint deck on a pass with no converter (the LibreOffice install is slow or fails some days) is left
        # where it is, not fetched and forgotten: the next pass that can convert it takes it (2026-12-03: three decks
        # fetched without a converter never reached the site)
        if name.lower().endswith((".pptx", ".ppt")) and not old:
            from . import machine
            if not machine.pptx_converters():
                return False, "%s: PowerPoint deck - no converter this pass, taken by the next pass that has one" % key
        if mine and mine.get("finished"):
            return None, "%s: deck (talk finished - only a changed deck is taken)" % key
        return True, "%s: deck" % key
    if not mine:
        return None, "%s: new talk" % key
    if size in [x.get("size") for x in mine.get("extras") or []]:
        return "ignore", "%s: an extra clip, not the talk - set aside" % key
    same = bool(old and old.get("size") == size and old.get("uploaded") == up) or size in (mine.get("sizes_seen") or [])
    if mine.get("redo_newer") and mine["redo_newer"] == up:   # Marek said yes to this very upload (redo_newer())
        return True, "%s: new version - redo asked for" % key
    # a talk uploaded again (Marek 2026-12-03: "if it's not the exact same file uploaded twice, then always ship the
    # new version"): the same file changes nothing, a different one is made again - from the newest upload only
    if (mine["steps"].get("upload") or {}).get("status") == "done" or mine.get("finished"):
        if same:
            return None, "%s: already in Descript" % key
        if newest and newest.get(key) and up < newest[key]:
            return "ignore", "%s: an older upload of this talk is ignored - the newest one counts" % key
        return True, "%s: NEW VERSION of a talk that is already made - made again from it" % key
    if os.path.isfile(os.path.join(run.inp, mine.get("source") or "-")):
        return None, "%s: source already here" % key
    return True, "%s: not in Descript yet - source fetched%s" % (key, " again" if same else "")


def redo_newer(slug, key):
    """Marek's yes to "a newer video is on Drive - redo it?" for a talk from the Manual upload folder or an old
    folder: the next pass takes that upload (the one flagged, by its upload time) and does the talk again. The yes
    is used up by the redo. `python -c "from factory import cloud; print(cloud.redo_newer('chaos2026', 'Name'))"`,
    then commit _db/factory_runs/<event>/state.json."""
    run = pipeline.Run(slug)
    t = run.state["talks"][key]
    newer = t.get("drive_newer") or {}
    if not newer.get("uploaded"):
        return "%s has no newer video on Drive" % key
    t["redo_newer"] = newer["uploaded"]
    run.save()
    return "%s: the upload of %s is taken next pass" % (key, newer["uploaded"][:16])


def legacy_content(run, fid, talk_list, api=None):
    """An old upload folder's decks that name no speaker of the lineup are opened like the Manual upload folder's
    (Marek 2026-12-03): the first slide says whose talk it is, and a video called like that deck goes with it.
    Returns the lines saying so; match() answers with that talk from then on."""
    files = [f for f in pipeline.drive_files(fid, api) if f["title"].lower().endswith(pipeline.VIDEO_EXT + pipeline.SLIDE_EXT)
             and not events.match(f["title"], talk_list)[0]]
    if not files:
        return []

    def base(name):
        return re.sub(r"[^a-z0-9]+", " ", os.path.splitext(name)[0].lower()).strip()
    slug, read, settled, out = run.ev["short_url"], manual_reader(api), {}, []
    pool = [dict(t, _slug=slug) for t in talk_list if t["speakers"] != events.TEST_TALK]
    for f in files:
        if f["title"].lower().endswith(pipeline.VIDEO_EXT):
            continue
        t, why, _ = whose(f, pool, read)
        if t:
            settled[base(f["title"])] = (t, why)
    for f in files:
        hit = settled.get(base(f["title"]))
        if hit:
            events.alias(f["title"], hit[0]["speakers"])
            out.append("- by its content: `%s` is %s: %s" % (f["title"], hit[0]["speakers"], hit[1]))
    return out


def legacy_plan(run, fid, auto, here="the old folder", mine=None, api=None):
    """Dry run of an old folder (or the Manual upload folder: mine(name) = this event's file?): one line per file,
    nothing downloaded."""
    talk_list, fetched, out = events.talks(run.ev), run.state.get("drive_fetched", {}), []
    if not mine:
        out += legacy_content(run, fid, talk_list, api)
    newest = newest_uploads(run, fid, mine, api)
    for f in pipeline.drive_files(fid, api):
        name = f["title"]
        if not name.lower().endswith(pipeline.VIDEO_EXT + pipeline.SLIDE_EXT) or (mine and not mine(name)):
            continue
        try:
            size, up, _ = pipeline.drive_size(f, api)
        except Exception as e:                           # noqa: BLE001
            out.append("- %s: skipped (%s)" % (name, str(e)[:80]))
            continue
        old = fetched.get(f["id"])
        verdict, why = legacy_verdict(run, auto, talk_list, name, size, up, old, here, newest)
        get = verdict is True or (verdict is None and not (old and old.get("size") == size and old.get("uploaded") == up))
        out.append("- %s `%s` (%.0f MB, %s) - %s" % ("**TAKE**" if get else "leave", name, size / 1e6, up[:16], why))
    return out


def legacy_fetch(run, fid, auto, here="the old folder", mine=None, api=None):
    """Bring the new files of the event's old upload folder (or of the Manual upload folder: mine(name) = this
    event's file?) into the factory's input. Returns the lines for the pass summary (files taken, files left alone
    and why)."""
    talk_list, left = events.talks(run.ev), []
    if not mine:                                         # an old folder: decks that name nobody are opened
        try:
            left += legacy_content(run, fid, talk_list, api)
            reads_save()
        except Exception as e:                           # noqa: BLE001 - not read = left alone, as before
            run.note("cloud: old folder decks not opened (%s)" % str(e)[:120])
    try:
        newest = newest_uploads(run, fid, mine, api)
    except Exception:                                    # noqa: BLE001 - not known = every new version counts
        newest = {}

    def want(name, size, up, old):
        if mine and not mine(name):
            return "ignore"                              # another event's file
        verdict, why = legacy_verdict(run, auto, talk_list, name, size, up, old, here, newest)
        if verdict is False or verdict == "ignore":
            left.append("- left: `%s` - %s" % (name, why))
        return verdict
    keep = run.state.get("drive_folder")
    got = run.drive_fetch(fid, want=want, api=api)
    if mine:                                             # the Manual folder is every event's: never "the event's folder"
        run.state["drive_folder"] = keep
        if not keep:
            run.state.pop("drive_folder", None)
        run.state["cloud_manual"] = True                 # more_to_do: its talks restart a timed-out pass too
        run.save()
    run.collect(got)
    for p in got:                                        # collect copied them into in/ + slides/: the runner's disk is small
        if os.path.isfile(p) and os.path.dirname(os.path.abspath(p)) == os.path.abspath(os.path.join(run.dir, "drive")):
            os.remove(p)
    return ["- taken: `%s`" % os.path.basename(p) for p in got] + left


def intake_events(slugs=None):
    """Events that have conf42.com/record uploads (an intake.json), or the ones named."""
    out = []
    if os.path.isdir(intake.REPO_RUNS):
        for slug in sorted(os.listdir(intake.REPO_RUNS)):
            if os.path.exists(os.path.join(intake.REPO_RUNS, slug, "intake.json")) and (not slugs or slug in slugs):
                out.append(slug)
    return sorted(set(out) | set(slugs or []))


def rehydrate(run, drive, log=print):
    """Source videos for talks not yet in Descript, from the intake records. Returns the talks that can run now."""
    st = intake.Intake(drive).load(run.ev["short_url"])
    by_talk = {}
    for fid, rec in st.get("items", {}).items():
        if rec.get("outcome") == "accept" and rec.get("talk") and rec.get("video_id"):
            if rec["talk"] not in by_talk or (rec.get("decided") or "") > (by_talk[rec["talk"]].get("decided") or ""):
                by_talk[rec["talk"]] = rec
    ready = []
    for key, t in run.state["talks"].items():
        if t.get("finished"):
            continue
        src = os.path.join(run.inp, t.get("source") or key + ".mp4")
        uploaded = (t["steps"].get("upload") or {}).get("status") == "done"
        if os.path.exists(src) or uploaded:
            ready.append(key)
            continue
        rec = by_talk.get(key)
        if not rec:
            log("cloud: %s has no source here and no Auto upload record - left for the PC that started it" % key)
            continue
        tmp = tempfile.mkdtemp(prefix="rehydrate-")
        try:
            raw = os.path.join(tmp, "video.mp4")
            meta = drive.get(rec["video_id"])
            drive.download(rec["video_id"], raw, int(meta.get("size") or 0), log)
            if (rec.get("reslide") or {}).get("done") and rec.get("slides_id"):      # the deck was put back at the intake: again
                from . import reslide
                deck = os.path.join(tmp, "deck.pdf")
                drive.download(rec["slides_id"], deck)
                # from the upload's own talk.json on Drive - nothing about it is kept in the repo (see intake.py)
                notes = {}
                for f in drive.children((drive.get(rec["video_id"], "parents").get("parents") or [""])[0]):
                    if f["name"] == "talk.json":
                        notes = json.loads(drive.text(f["id"])).get("meta") or {}
                reslide.by_marks(raw, deck, (rec.get("refiled_from") or run.ev["short_url"]), notes, run.cfg, log)
            intake.prepare_upload(raw, rec, run.ev["short_url"], src, log)   # with the overlay swap of a re-filed talk
            if rec.get("slides_id"):
                pdf = os.path.join(run.slides_dir, key + ".pdf")
                if not os.path.exists(pdf) and not os.path.exists(os.path.join(run.slides_dir, "%s - %s.pdf" % (key, run.ev["title"]))):
                    drive.download(rec["slides_id"], pdf)
            if rec.get("stills_id"):                     # the recorder's stills, for the talk's highlights
                try:
                    from . import highlights
                    z = highlights.stills_zip(run, key)
                    if not os.path.exists(z):
                        os.makedirs(os.path.dirname(z), exist_ok=True)
                        drive.download(rec["stills_id"], z)
                except Exception as e:                   # noqa: BLE001 - highlights fall back to the video
                    log("cloud: %s - its stills were not fetched (%s)" % (key, e))
            t["source"] = os.path.basename(src)
            ready.append(key)
            log("cloud: %s - source fetched again from Drive" % key)
        except Exception as e:                           # noqa: BLE001 - one talk must not stop the event
            log("cloud: %s - could not fetch its source (%s)" % (key, e))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    run.save()
    return ready


def commit_intake(msg):
    git = app._git()
    git("add", "_db/factory_runs")
    if git("diff", "--cached", "--quiet").returncode == 0:
        return "nothing to commit"
    git("commit", "-q", "-m", msg)
    for _ in range(3):
        git("pull", "--rebase", "--autostash", "-q")
        if git("push", "-q").returncode == 0:
            return "pushed"
    return "push failed"


def main(argv):
    dry = "--dry-run" in argv
    use_claude = "--no-claude" not in argv
    youtube_on = "--no-youtube" not in argv
    rest = [a for a in argv if not a.startswith("--")]
    slugs = None if not rest or rest == ["all"] else rest
    cfg = pipeline.settings()
    drive = gdrive.Drive()
    started = datetime.datetime.now().isoformat(timespec="seconds")
    lines = ["## Conf42 cloud factory - %s%s" % (started, " (dry run)" if dry else "")]

    try:
        lineups = active_events(cfg, set(intake_events(slugs)))
    except Exception as e:                               # noqa: BLE001 - without them only the wrong-conference check is off
        print("cloud: lineups not read (%s)" % e)
        lineups = {}
    sorter = intake.Intake(drive, cfg, use_claude=use_claude, dry_run=dry, active=lineups)
    teams = together.Together(drive, sorter, dry_run=dry, check={"claude": cfg.get("crosstalk_model") or "opus"} if use_claude else None)   # 2 to 4 speakers' own parts -> one ordinary upload
    try:
        teams.run(slugs)
    except Exception as e:                               # noqa: BLE001 - everybody else's talks go on
        teams.failed.append("team recordings not read: %s" % e)
    accepted = sorter.run(slugs)
    if sorter.refiled and not dry:                       # uploads moved to the conference they belong to: taken now
        moved = sorted(set(sorter.refiled))
        sorter.refiled = []
        for slug, keys in sorter.run(moved).items():
            accepted[slug] = (accepted.get(slug) or []) + keys
    failed = teams.failed + list(sorter.failed)                         # the pass carries on, and ends red so it is seen
    if failed:
        lines += ["\n### FAILED - tried again next pass"] + ["- **%s**" % f for f in failed]
    for slug in sorted(set(intake_events(slugs)) | set(accepted)):
        st = sorter.states.get(slug) or intake.Intake(drive).load(slug)
        items = sorted(st.get("items", {}).values(), key=lambda r: r.get("decided") or "", reverse=True)
        lines.append("\n### %s - intake" % slug)
        for k, r in sorted((st.get("teams") or {}).items()):
            lines.append("- team %s: **%s** %s%s" % (k, r.get("status"), " & ".join(r.get("names") or []),
                                                    " - waits for " + ", ".join(r["missing"]) if r.get("missing") else " - " + r["reason"] if r.get("reason") else ""))
        for r in items[:40]:
            lines.append("- **%s** %s%s%s" % ((r.get("outcome") or "waiting").upper(), r.get("folder"),
                                              (" - " + r["reason"]) if r.get("reason") else "",
                                              (" - " + "; ".join(r["flags"])) if r.get("flags") else ""))
    if not dry:
        print("intake state:", commit_intake("factory intake: conf42.com/record uploads sorted (cloud)"))
    legacy = legacy_folders(cfg, slugs)
    reads_load()
    manual = {"id": manual_folder(cfg), "claims": {}, "owner": {}}
    unclaimed, report = [], {}                           # Manual upload files nobody takes; {slug: problems}
    if manual["id"]:
        try:
            active = active_events(cfg, set(intake_events(slugs)) | set(legacy))
            if not dry:                                  # titles read off first slides go into the sheet first
                for slug, changes in sorted(sorter.titles.items()):
                    if slug in active:
                        lines += ["- " + l for l in intake.post_titles(active[slug], changes)]
            if not dry:                                  # a talk added to the sheet late (a sponsor, Marek 2026-11-19)
                for slug, ev in sheet_first(active, slugs).items():   # must be in the lineup before files are matched
                    lines += ["- " + l for l in sheetcsv.ship(ev, drive)]
                    ev.update(events.event(slug))
            manual["claims"], manual["owner"], unclaimed = manual_claims(pipeline.drive_files(manual["id"], drive), active, manual_reader(drive))
            if not dry:
                reads_save()
            if slugs:
                manual["claims"] = {s: c for s, c in manual["claims"].items() if s in slugs}
            if not dry and SCANNED:                      # decks opened to see whose they are: their titles too
                todo = {}
                for slug, t, first in SCANNED:
                    new_title = intake.slide_title(first, t, cfg) if use_claude and not t.get("banished") else None
                    if new_title:
                        todo.setdefault(slug, []).append({"key": t["speakers"], "name1": t["name1"], "name2": t.get("name2") or "",
                                                          "was": t.get("title") or "", "title": new_title})
                del SCANNED[:]
                for slug, changes in sorted(todo.items()):
                    wrote = list(intake.post_titles(active[slug], changes))
                    lines += ["- " + l for l in wrote]
                    if any("is now" in l for l in wrote):
                        lines += ["- " + l for l in sheetcsv.ship(active[slug], drive)]
            by_content = [l for l in unclaimed if l.startswith("- by its content:")]
            unclaimed = [l for l in unclaimed if not l.startswith("- by its content:")]
            if by_content:
                lines += ["\n### Manual upload folder - matched by what is in the file"] + by_content
            if unclaimed:
                lines += ["\n### Manual upload folder - not taken"] + unclaimed
        except Exception as e:                           # noqa: BLE001 - Drive trouble must not stop the other sources
            lines.append("\n### Manual upload folder - could not read it: %s" % e)
    if dry:
        for slug in sorted(set(legacy) | set(manual["claims"])):
            try:
                run, owned = pipeline.Run(slug), auto_owned(slug)
                if slug in manual["claims"]:
                    lines.append("\n### %s - Manual upload folder" % slug)
                    lines += legacy_plan(run, manual["id"], owned, "the Manual upload folder",
                                         lambda name, slug=slug: manual["owner"].get(name) == slug, api=drive) or ["- empty"]
                    owned = with_manual(owned, manual["claims"][slug])
                if slug in legacy:
                    lines.append("\n### %s - old upload folder" % slug)
                    lines += legacy_plan(run, legacy[slug], owned, api=drive) or ["- empty"]
            except Exception as e:                       # noqa: BLE001
                lines.append("- could not read it: %s" % e)
        try:
            from . import cleanup
            lines += cleanup.Cleanup(drive, cfg, dry_run=True).run()
        except Exception as e:                           # noqa: BLE001
            lines.append("\n### Upload folders - not looked at (%s)" % e)
        summary_md(lines)
        print("\n".join(lines))
        return 0

    for slug in sorted(set(intake_events(slugs)) | set(legacy) | set(manual["claims"])):
        try:
            run = pipeline.Run(slug)
        except KeyError as e:
            print("cloud: %s skipped (%s)" % (slug, e))
            continue
        try:
            ev_lines = one_event(run, slug, drive, legacy, cfg, youtube_on, manual)
            lines += ev_lines
            report[slug] = event_problems(slug, run, ev_lines)
        except Exception as e:                           # noqa: BLE001 - one event must not stop the others
            report[slug] = event_problems(slug, run, []) + [{"k": "fail", "t": "the pass failed in this event: %s: %s" % (type(e).__name__, str(e)[:200])}]
            failed.append("%s: %s: %s" % (slug, type(e).__name__, str(e)[:300]))
            lines.append("\n### %s - FAILED: **%s: %s**" % (slug, type(e).__name__, str(e)[:300]))
            traceback.print_exc()
            try:
                run.publish(force=True)
            except Exception:                            # noqa: BLE001
                pass
    try:                                                 # the last step: upload folders of events long over are emptied
        from . import cleanup
        tidied = cleanup.Cleanup(drive, cfg).run()
        lines += tidied
        unclaimed += [l for l in tidied if l.startswith("- kept:")]
    except Exception as e:                               # noqa: BLE001 - tidying up never fails a pass
        lines.append("\n### Upload folders - not tidied (%s)" % e)
    try:                                                 # and a few of the older videos get their transcript as captions -
        from . import captions                           # only once the talks' own rollout is confirmed out of the way
        clear, why = rollout_clear(sorted(set(intake_events(slugs)) | set(legacy) | set(manual["claims"])), failed, cfg, slugs)
        if clear:
            lines += captions.backlog(cfg)
        elif int(cfg.get("captions_per_pass", 0) or 0) > 0:
            lines += ["", "### Captions on older videos - not this pass: %s" % why]
    except Exception as e:                               # noqa: BLE001
        lines.append("\n### Captions on older videos - not done (%s)" % e)
    try:                                                 # what needs a look, for the factory's pages
        from . import problems
        extra = [problems.item("look", l.lstrip("- ").replace("`", "")) for l in unclaimed]
        problems.write(report, failed, extra, run_url())
    except Exception as e:                               # noqa: BLE001
        lines.append("\n### The pages' problem list was not written (%s)" % e)
    commit_intake("factory: cloud pass state (intake + youtube)")
    summary_md(lines)
    print("\n".join(lines))
    return 1 if failed else 0


def event_problems(slug, run, ev_lines):
    """The event's list for the factory's pages (problems.py), from what is on disk after its part of the pass."""
    from . import problems, ytupload
    try:
        return problems.items(slug, run.state, intake.Intake(None).load(slug), ytupload.load(slug), ev_lines, getattr(run, "skipped", []))
    except Exception as e:                               # noqa: BLE001 - the list never fails a pass
        return [{"k": "fail", "t": "this event's problems could not be listed (%s)" % str(e)[:160]}]


def with_manual(owned, claims):
    """The talks a source above the old folder owns: conf42.com/record's, then the Manual upload folder's videos."""
    out = dict(owned)
    for key, c in claims.items():
        if c["video"] and key not in out:
            out[key] = {"source": "the Manual upload folder", "deck": c["deck"]}
    return out


YT_LOCK = threading.Lock()                               # one upload at a time, whichever talk finishes


def youtube_now(run, cfg):
    """Upload what is finished and not on YouTube yet, and save that in the repo straight away (a pass that dies
    later must not upload it twice, and the link shows on the status page)."""
    with YT_LOCK:
        try:
            from . import ytupload
            for msg in ytupload.event(run, cfg):
                run.note(msg)
        except ImportError:
            return
        except Exception as e:                           # noqa: BLE001 - YouTube trouble never undoes the factory's work
            run.note("youtube: %s" % e)
        commit_intake("factory: YouTube upload (cloud)")


def one_event(run, slug, drive, legacy, cfg, youtube_on, manual=None):
    """The factory + YouTube part of a pass for one event. Returns its lines for the pass summary."""
    lines = []
    ready = rehydrate(run, drive, run.note)
    owned = auto_owned(slug)                             # conf42.com/record > Manual upload > the old folder
    if manual and manual["claims"].get(slug):
        lines.append("\n### %s - Manual upload folder" % slug)
        try:
            lines += legacy_fetch(run, manual["id"], owned, "the Manual upload folder",
                                  lambda name: manual["owner"].get(name) == slug, api=drive) or ["- nothing new"]
        except Exception as e:                           # noqa: BLE001 - Drive trouble must not stop the other sources
            run.note("cloud: Manual upload folder not read (%s)" % e)
            lines.append("- could not read it: %s" % e)
        owned = with_manual(owned, manual["claims"][slug])
    if slug in legacy:
        lines.append("\n### %s - old upload folder" % slug)
        try:
            lines += legacy_fetch(run, legacy[slug], owned, api=drive) or ["- nothing new"]
        except Exception as e:                       # noqa: BLE001 - Drive trouble must not stop the Auto upload talks
            run.note("cloud: old upload folder not read (%s)" % e)
            lines.append("- could not read it: %s" % e)
    run.match()
    run.slides()
    todo = [k for k in ready if not run.state["talks"][k].get("finished")] + \
           [k for k, t in run.state["talks"].items() if not t.get("finished") and k not in ready
            and os.path.isfile(os.path.join(run.inp, t.get("source") or "-"))]   # a file: a talk with no source is not work
    if youtube_on:
        run.on_finished = lambda key: youtube_now(run, cfg)
    if todo:
        run.note("cloud: %d talk(s) to process: %s" % (len(todo), ", ".join(sorted(todo))))
        try:
            run.run(only=sorted(set(todo)))
        except SystemExit as e:                      # the lock: another machine has this event
            lines.append("\n### %s - not run: %s" % (slug, e))
            return lines
    else:
        run.ship()                                   # nothing to edit - still ship what finished (slides added late)
    if youtube_on:
        youtube_now(run, cfg)                            # the sweep: talks finished by an earlier pass, sheet links
    s = pipeline.summary(run.state)
    lines.append("\n### %s - factory" % slug)
    lines.append("%d talks matched, %d finished" % (s["matched"], sum(1 for t in run.state["talks"].values() if t.get("finished"))))
    for k, t in sorted(run.state["talks"].items()):
        if t.get("error"):
            lines.append("- %s: **%s**" % (k, str(t["error"])[:200]))
    run.publish(force=True)
    return lines


def run_url():
    if os.environ.get("GITHUB_RUN_ID"):
        return "%s/%s/actions/runs/%s" % (os.environ.get("GITHUB_SERVER_URL", "https://github.com"),
                                          os.environ.get("GITHUB_REPOSITORY", "conf42/src"), os.environ["GITHUB_RUN_ID"])
    return "local run"


def rollout_clear(slugs_done, failed, cfg, slugs=None, now=None):
    """(True, "") when adding captions to older videos cannot get in the way of the factory's own videos (Marek
    2026-11-16: "only after confirming that there's no conflict with the regular rollout"), else (False, why).
    YouTube gives one allowance a day for uploads and captions together, so captions only take what is left over:
    - nothing broke in this pass;
    - every finished talk of the pass's events is on YouTube (nothing waits for an upload, no daily limit hit);
    - no accepted talk is still being made (more_to_do);
    - and it is the end of YouTube's day (it starts at midnight Pacific = 08:00 UTC): only in the hours
      captions_utc_hours (default 0-7), when the day's uploads are behind us and tomorrow starts fresh."""
    if failed:
        return False, "something failed in this pass (%s)" % str(failed[0])[:80]
    from . import ytupload
    for slug in slugs_done:
        p = os.path.join(intake.REPO_RUNS, slug, "state.json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            talks = json.load(f).get("talks", {})
        up = ytupload.load(slug)
        waiting = sorted(k for k, t in talks.items() if t.get("finished") and not (up.get(k) or {}).get("id"))
        if waiting:
            return False, "%d finished talk(s) of %s are not on YouTube yet (%s)" % (len(waiting), slug, ", ".join(waiting[:3]))
    if more_to_do(slugs):
        return False, "talks are still being made"
    hours = cfg.get("captions_utc_hours") or [0, 7]
    hour = (now or datetime.datetime.now(datetime.timezone.utc)).hour
    if not int(hours[0]) <= hour <= int(hours[-1]):
        return False, "it is %02d:00 UTC - captions only go up %02d:00-%02d:59 UTC, at the end of YouTube's day, after the day's videos" % (
            hour, int(hours[0]), int(hours[-1]))
    return True, ""


def more_to_do(slugs=None):
    """True when an Auto upload event still has accepted talks that are not finished - or an event with an old upload
    folder any unfinished talk at all (the workflow then starts itself again after a time-out)."""
    legacy = legacy_folders(pipeline.settings(), slugs)
    runs = os.listdir(intake.REPO_RUNS) if os.path.isdir(intake.REPO_RUNS) else []
    for slug in sorted(set(intake_events(slugs)) | set(legacy) | {s for s in runs if not slugs or s in slugs}):
        p = os.path.join(intake.REPO_RUNS, slug, "state.json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            st = json.load(f)
        accepted = auto_talks(slug) | (set(st.get("talks", {})) if slug in legacy or st.get("cloud_manual") else set())
        if any(not t.get("finished") and not t.get("error") and not t.get("needs_new_video")
               for k, t in st.get("talks", {}).items() if k in accepted):
            return True
    return False
