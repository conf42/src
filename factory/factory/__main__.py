"""Conf42 factory command line.

  python -m factory match  <short_url> [zip/folder ...]   unzip + match videos to speakers, print the table
  python -m factory run    <short_url> [zip/folder ...]   the whole pipeline (resumes where it stopped)
  python -m factory slides <short_url> [zip/folder ...]   decks only: unzip, match, PDF, rename, compress < 5 MB
  python -m factory ship   <short_url>                    finished talks' transcripts + decks to the site now (every
                                                          run does it at the end; settings ship: false turns it off)
  python -m factory proofread <short_url> ["<speaker>"] [--no-push]  proofread the event's transcripts already on the
                                                          site (src/srt): glossary + Claude fix misheard words, then commit
                                                          + push (new talks get it in every run, before ship)
  python -m factory status <short_url>                    progress summary
  python -m factory chapters <short_url>                  YouTube titles + descriptions + chapters -> <event>/YouTube items.txt
  python -m factory retry  <short_url> "<speaker(s)>"     retry one talk from its failed step
  python -m factory drive  <short_url> [Drive folder link]  fetch the event's Drive folder (anyone-with-the-link) straight from
                                                          Drive - new and changed videos and decks only - then match + run.
                                                          The link is remembered: later, just `drive <short_url>`
  python -m factory drive-check <short_url> <listing.json>  flag talks whose video was uploaded to Drive after the last pass
                                                          (listing = the Drive folder's files; then pass the new files to run)
  python -m factory redo   <short_url> "<speaker(s)>"     do one talk again from scratch (its current source video)
  python -m factory unpause <short_url>                   clear "edits paused" after checking the talk in Descript
  python -m factory serve                                 the local app on http://localhost:8042
  python -m factory doctor                                check this machine (tools, GPU, token, git, disk)
  python -m factory setup                                 one-time setup on a new machine (token, launcher, check)

  python -m factory intake [<short_url>|all] [--dry-run] [--no-claude]   tidy conf42.com/record uploads in Drive
                                                          "Auto upload" (needs UPLOAD_FEED): accept / hold / reject /
                                                          superseded, accepted talks go into the event's in/ + slides/
  python -m factory team <short_url> <room/take-n> anyway | keep <m:ss> ...   a talk recorded together: join it although
                                                          they talk over each other a lot, or put cuts back
  python -m factory cloud [<short_url>|all] [--dry-run] [--no-claude] [--no-youtube]   one cloud pass: intake +
                                                          factory + YouTube for the Auto upload events (GitHub Actions)
  python -m factory youtube-login <client_secret.json>   one-time: sign in as the Conf42 channel (settings youtube.channel_id
                                                          only), prints the YOUTUBE_OAUTH_JSON secret for the cloud factory
  python -m factory analytics-login                      one-time: read-only YouTube Analytics sign-in for the Conf42 channel
                                                          (its own token; the upload sign-in is not touched)
  python -m factory analytics-check                      the last 28 days' channel totals, to prove it works
  python -m factory analytics-pull                       everything /hall-of-fame shows -> _db/youtube_analytics.json (daily in CI)
  python -m factory release <short_url> <folder id> accept|reject ["<speaker(s)>"]   Marek's answer for a held upload
  python -m factory release <short_url> <folder id> test     run a held test upload through the whole loop as the hidden
                                                             "Factory Test" talk (Descript + unlisted YouTube, nothing on the site)

  run ... --force   start even if another machine holds the event's lock (only when that machine is off)
"""
import getpass
import json
import os
import socket
import stat
import sys

from . import events, machine, pipeline


def print_doctor(check_descript=True):
    bad = 0
    for c in machine.doctor(pipeline.settings(), events.REPO, check_descript):
        mark = "OK  " if c["ok"] else ("FIX " if c["required"] else "opt ")
        bad += (not c["ok"] and c["required"])
        print("  %s %-38s %s" % (mark, c["name"], c["detail"]))
        if not c["ok"] and c["fix"]:
            print("       -> %s" % c["fix"])
    print("\n\n  ready to run." if not bad else "\n\n  %d thing(s) to fix before running." % bad)
    return bad


def setup():
    """One-time setup on a new machine: machine name, Descript token, Desktop launcher, health check."""
    here = pipeline.HERE
    local = os.path.join(here, "settings.local.yml")
    if not os.path.exists(local):
        try:
            name = input("Name for this machine [%s]: " % socket.gethostname()).strip() if sys.stdin.isatty() else ""
        except EOFError:
            name = ""
        name = name or socket.gethostname()
        with open(local, "w", encoding="utf-8") as f:
            f.write("# this machine only (git-ignored). Anything from settings.yml can be overridden here.\n"
                    "machine_name: %s\n# work_root: D:/video-factory    # where the \"video factory - <event>\" folders go; default: the Desktop\n"
                    "render_parallel: auto\n" % name)
        print("wrote " + local)
    if not machine.read_token() and sys.stdin.isatty():
        print("\nDescript API token (Descript > Settings > API tokens). It is stored on this machine only, never in git.")
        tok = getpass.getpass("token (hidden): ").strip()
        if tok:
            print("stored as " + machine.store_token(tok))
    desk = machine.desktop()
    if os.name == "nt":
        path = os.path.join(desk, "Conf42 factory.cmd")
        with open(path, "w", encoding="utf-8") as f:
            f.write('@start "" "%s"\r\n' % os.path.join(here, "run.cmd"))
    else:
        path = os.path.join(desk, "Conf42 factory.command")
        with open(path, "w", encoding="utf-8") as f:
            f.write('#!/bin/bash\n"%s"\n' % os.path.join(here, "run.sh"))
        os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print("launcher: " + path + "\n\nchecking this machine:")
    return print_doctor()


def table(run):
    s = pipeline.summary(run.state)
    print("%s: %d videos matched, %d talks in the CSV" % (run.ev["title"], s["matched"], s["in_csv"]))
    for k, t in sorted(run.state["talks"].items()):
        print("  %-40s %s" % (k, t["matched"]))
    for u in s["unmatched"]:
        print("  NOT MATCHED  %-28s %s" % (u["file"], u["why"]))
    if s["missing_videos"]:
        print("  no video yet (normal for a remote conference, flagged for a follow-up): " + ", ".join(s["missing_videos"]))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd = argv[0]
    force = "--force" in argv
    argv = [a for a in argv if a != "--force"]
    if cmd == "doctor":
        sys.exit(1 if print_doctor() else 0)
    if cmd == "setup":
        sys.exit(1 if setup() else 0)
    if cmd == "serve":
        from . import app
        app.serve()
        return
    if cmd == "proofread":                               # transcripts already on the site (Marek 2026-10-29)
        push = "--no-push" not in argv
        argv = [a for a in argv if a != "--no-push"]
        reps = pipeline.proofread_site(argv[1], argv[2] if len(argv) > 2 else None, push=push)
        print("%d fixes in %d of %d transcripts, %d partial" % (sum(len(r["fixes"]) for r in reps),
              sum(1 for r in reps if r["fixes"]), len(reps), sum(1 for r in reps if r["partial"])))
        return
    if cmd == "together":                                # a talk recorded together, joined by hand from local parts
        from . import together
        sys.exit(together.main(argv[1:]))
    if cmd == "intake":                                  # the cloud factory's first step (Marek 2026-11-13)
        from . import gdrive, intake
        dry, claude = "--dry-run" in argv, "--no-claude" not in argv
        rest = [a for a in argv[1:] if not a.startswith("--")]
        slugs = None if not rest or rest[0] == "all" else rest
        got = intake.Intake(gdrive.Drive(), pipeline.settings(), use_claude=claude, dry_run=dry).run(slugs)
        print(json.dumps(got, indent=1, ensure_ascii=False))
        return
    if cmd == "fasttrack-in":                            # factory fast track: files from a draft release -> Manual upload
        from . import gdrive                             # folder, so this pass takes them (Marek 2026-11-19)
        from .drive import folder_id
        folder = folder_id(str(pipeline.settings().get("cloud_manual_folder") or "").strip())
        d, names = gdrive.Drive(), {}
        if os.path.exists(os.path.join(argv[1], "names.json")):       # assets are f00.mp4 ...: their real names
            names = json.load(open(os.path.join(argv[1], "names.json"), encoding="utf-8"))
        there = {(f["name"], int(f.get("size") or 0)) for f in d.children(folder)}
        for f in sorted(os.listdir(argv[1])):
            if f == "names.json":
                continue
            p, real = os.path.join(argv[1], f), names.get(f, f)
            if (real, os.path.getsize(p)) in there:
                print("drive: %s already in the Manual upload folder" % real)
                continue
            d.upload(p, folder, real)
        return
    if cmd == "playlist-fix":                            # an event's playlist in the website's order (cloud: YOUTUBE_OAUTH_JSON)
        from . import ytupload
        cfg = pipeline.settings()
        return max([ytupload.fix_playlist(s.strip(), cfg) for s in " ".join(argv[1:]).replace(",", " ").split()] or [0])
    if cmd == "cloud":                                   # one pass of the cloud factory (GitHub Actions)
        from . import cloud
        sys.exit(cloud.main(argv[1:]))
    if cmd == "overlay":                                 # swap a recording's overlay for another conference's
        from . import overlay
        return overlay.main(argv[1:])
    if cmd == "problems-mark":                           # the workflow's last step: a pass that died says so on the pages
        from . import cloud, problems
        if problems.mark(argv[1] if len(argv) > 1 else "failure", os.environ.get("PASS_STARTED"), cloud.run_url()):
            print("factory pages:", cloud.commit_intake("factory: the pass did not finish (cloud)"))
        return
    if cmd == "insert-refs":                             # the two reference pictures for a clip that goes inside a talk
        from . import insert
        print("\n".join(insert.refs(argv[1], float(argv[2]), argv[3])))
        return 0
    if cmd == "zoom":                                    # a deck rebuilt from a shared window, cut to the slides
        from . import zoom
        return zoom.main(argv[1:])
    if cmd == "framing":                                 # one video: zoom in to the slide / the overlay added, to look at it
        from . import framing
        return framing.main(argv[1:])
    if cmd == "reslide":                               # put a deck back into one video, to look at it
        from . import reslide
        return reslide.main(argv[1:])
    if cmd == "captions":                                # the site's transcripts as captions on older YouTube videos
        from . import captions
        return captions.main(argv[1:])
    if cmd == "cleanup":                                 # upload folders of events 120 days past their kick-off
        from . import cleanup
        return cleanup.main(argv[1:])
    if cmd == "cloud-more":                              # the workflow asks: start again after a time-out?
        from . import cloud
        print("yes" if cloud.more_to_do([a for a in argv[1:] if a != "all"] or None) else "no")
        return
    if cmd == "youtube-login":                           # one-time: the YOUTUBE_OAUTH_JSON secret, for the Conf42 channel only
        from . import ytupload
        ytupload.login(argv[1], (pipeline.settings().get("youtube") or {}).get("channel_id"))
        return
    if cmd in ("analytics-login", "analytics-check", "analytics-pull"):    # read-only YouTube Analytics, its own sign-in (ytanalytics.py)
        from . import ytanalytics
        if cmd == "analytics-login":
            ytanalytics.login((pipeline.settings().get("youtube") or {}).get("channel_id"))
        elif cmd == "analytics-pull":
            ytanalytics.pull()
        else:
            ytanalytics.check()
        return
    if cmd == "team":                                    # a word on a talk recorded together (crosstalk.py's cuts)
        from . import together
        together.answer(argv[1], argv[2], argv[3], [int(m) * 60 + int(s) for m, s in (t.split(":") for t in argv[4:])])
        print("noted - the next pass joins it again")
        return
    if cmd == "release":
        from . import intake
        intake.release(argv[1], argv[2], argv[3], argv[4] if len(argv) > 4 else None)
        print("noted - the next intake pass takes it")
        return
    run = pipeline.Run(argv[1])
    if cmd == "slides":
        run.collect(argv[2:])
        print(json.dumps(run.slides(), indent=1, ensure_ascii=False))
        return
    if cmd == "ship":                                    # finished talks' transcripts + decks to the site, now
        print(json.dumps(run.ship(), indent=1, ensure_ascii=False))
        return
    run.launch = {"cmd": " ".join(a for a in [cmd] + argv[1:2] if a)}
    if cmd == "drive":                                   # the Drive folder in place of a zip, then the whole run
        argv = [argv[0], argv[1]] + run.drive_fetch(argv[2] if len(argv) > 2 else None)
        cmd = "run"
    if cmd in ("match", "run"):
        if cmd == "run" and run.launch["cmd"].startswith("run") and argv[2:]:
            run.launch["sources"] = argv[2:]
        run.collect(argv[2:])
        run.match()
        table(run)
        rep = run.slides()
        print("slides: %d decks ready, %d converted, %d compressed, %d not matched, missing: %s" % (
            len(rep["decks"]), len(rep["converted"]), len(rep["compressed"]), len(rep["unmatched"]), ", ".join(rep["missing"]) or "none"))
        if cmd == "run":
            run.run(force=force)
            print(json.dumps(pipeline.summary(run.state), indent=1))
    elif cmd == "chapters":
        from . import app
        if app.runners(argv[1]):
            print("a run is going on this event - its chapters are made at the end of the run")
            return
        run.chapters_pass()
        print(open(os.path.join(run.dir, "YouTube items.txt"), encoding="utf-8").read())
    elif cmd == "drive-check":
        with open(argv[2], encoding="utf-8") as f:
            listing = json.load(f)
        rep = run.drive_check(listing.get("files", listing) if isinstance(listing, dict) else listing)
        for x in rep["newer"]:
            print("NEWER  %-28s %s uploaded %s, last pass %s" % (x["speakers"], x["file"], x["uploaded"][:16], x["last_pass"]))
        for x in rep["new"]:
            print("NEW    %-28s %s uploaded %s (never processed)" % (x["speakers"], x["file"], x["uploaded"][:16]))
        print("%d up to date, %d newer on Drive, %d not processed yet" % (rep["same"], len(rep["newer"]), len(rep["new"])))
    elif cmd == "redo":
        run.redo(argv[2], "redo asked for")
        run.run(only=[argv[2]], force=force)
    elif cmd == "unpause":
        why = run.state.pop("edits_paused", None)
        run.save()
        print(("edits resumed (was: %s) - start the run again" % why) if why else "edits were not paused")
    elif cmd == "status":
        print(json.dumps(pipeline.summary(run.state), indent=1))
    elif cmd == "retry":
        t = run.talk(argv[2])
        for step, v in list(t["steps"].items()):
            if v.get("status") in ("failed", "running"):
                del t["steps"][step]
        t["error"] = None
        run.save()
        run.run(only=[argv[2]], force=force)
    else:
        print(__doc__)


main(sys.argv[1:])
