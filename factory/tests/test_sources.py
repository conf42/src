"""The same talk in several places (Marek 2026-11-15): conf42.com/record > the Manual upload folder > the old folder.
Offline: no Drive, no Descript, no ffmpeg.   python factory/tests/test_sources.py   (from the src repo root)
"""
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from factory import cloud, events, intake, pipeline  # noqa: E402


def talks(*names):
    return [{"name1": n, "name2": "", "speakers": n, "title": "Talk of " + n} for n in names]


def main():
    tmp = tempfile.mkdtemp(prefix="sources-test-")
    fails = []

    def check(what, ok):
        print("%s  %s" % ("ok  " if ok else "FAIL", what))
        if not ok:
            fails.append(what)

    base = pipeline.settings()
    pipeline.settings = lambda: dict(base, work_root=tmp)
    pipeline.REPO_RUNS = cloud.intake.REPO_RUNS = os.path.join(tmp, "repo_runs")
    lineups = {"mlops2027": talks("Ada Lovelace", "Grace Hopper", "Alan Turing"),
               "chaos2027": talks("Ada Lovelace", "Edsger Dijkstra")}
    active = {"mlops2027": {"short_url": "mlops2027", "name": "MLOps", "title": "Conf42 MLOps 2027", "db_path": ""},
              "chaos2027": {"short_url": "chaos2027", "name": "Chaos Engineering", "title": "Conf42 Chaos Engineering 2027", "db_path": ""}}
    events.event = lambda slug: active[slug]
    events.talks = lambda ev: lineups[ev["short_url"]]

    # the Manual upload folder is one folder for every event
    files = [{"title": t} for t in (
        "Grace Hopper.mp4", "Grace_Hopper_slides.pdf",                 # one lineup has her
        "Ada Lovelace - Conf42 Chaos Engineering 2027.mp4",            # on both lineups, the file names the conference
        "Ada Lovelace.mp4",                                            # on both, no conference named: left
        "Edsger Dijkstra deck.pptx", "holiday.mp4", "notes.txt")]
    claims, owner, left = cloud.manual_claims(files, active)
    check("manual: a speaker of one lineup goes to that event", claims["mlops2027"] == {"Grace Hopper": {"video": True, "deck": True}})
    check("manual: the conference in the file name decides", claims["chaos2027"]["Ada Lovelace"] == {"video": True, "deck": False}
          and owner["Ada Lovelace - Conf42 Chaos Engineering 2027.mp4"] == "chaos2027")
    check("manual: on two lineups with no conference named -> left, not guessed",
          "Ada Lovelace.mp4" not in owner and any("Ada Lovelace.mp4" in x and "no single conference" in x for x in left))
    check("manual: a deck alone is claimed as a deck", claims["chaos2027"]["Edsger Dijkstra"] == {"video": False, "deck": True})
    check("manual: a file naming nobody is listed, other file types are not", any("holiday.mp4" in x for x in left) and not any("notes.txt" in x for x in left))

    # Chaos Engineering 2026: ten files sat in the Manual upload folder - a duo named by first names, a short
    # conference tag, a talk title instead of the conference, a deck called like its talk
    lineups["chaos2027"] += talks("Alan Turing")
    lineups["chaos2027"][-1]["title"] = "Breaking the Enigma Machine on Purpose"
    lineups["mlops2027"][2]["title"] = "Can Machines Think About Gradients"
    duo = dict(talks("Nishant Kumar Thakur")[0], name2="Aishwarya Mathuria", speakers="Nishant Kumar Thakur & Aishwarya Mathuria")
    bro = dict(talks("Bongani Mhlanga")[0], title="Trust me, bro? Is not a security strategy")
    lineups["chaos2027"] += [duo, bro]
    active["chaos2027"]["year"] = "2027"
    more = [{"title": t} for t in ("Nishant_Aishwarya_Chaos2027-Conf42.mp4", "Ada-Lovelace-Conf42-Chaos-2027-slides.pdf",
                                   "Alan Turing - Breaking the Enigma Machine.mp4", "Trust Me Bro?.pdf", "Conf42_December_2027_Slides.pdf")]
    c2, o2, l2 = cloud.manual_claims(more, active)
    check("manual: a duo named by both first names is matched", o2.get("Nishant_Aishwarya_Chaos2027-Conf42.mp4") == "chaos2027"
          and c2["chaos2027"].get(duo["speakers"]) == {"video": True, "deck": False})
    check("manual: the short conference tag (Chaos-2027) decides", o2.get("Ada-Lovelace-Conf42-Chaos-2027-slides.pdf") == "chaos2027")
    check("manual: on two lineups, the talk title in the file name decides", o2.get("Alan Turing - Breaking the Enigma Machine.mp4") == "chaos2027")
    check("manual: a deck named like its talk's title is matched", o2.get("Trust Me Bro?.pdf") == "chaos2027" and "Bongani Mhlanga" in c2["chaos2027"])
    check("manual: a file naming nobody and no talk is still left", any("Conf42_December_2027_Slides.pdf" in x for x in l2))
    for extra in (duo, bro):
        lineups["chaos2027"].remove(extra)
    del lineups["chaos2027"][-1]

    # in doubt, the deck's first slide decides (Marek 2026-12-03) - against titles and abstracts, purged talks too
    purged = dict(talks("Kurt Goedel")[0], title="Incompleteness in Production: What Your Tests Cannot Prove", banished=True,
                  abstract="Every test suite leaves statements it cannot decide. We look at undecidable failures in distributed "
                           "consensus, why formal proofs stop short, and how incompleteness shows up as flaky deployments.")
    lineups["chaos2027"].append(purged)
    lineups["mlops2027"][0]["title"] = "Notes on the Analytical Engine for Feature Stores"
    lineups["chaos2027"][0]["title"] = "Breaking the Difference Engine With Fault Injection"
    slides = {"Conf42_December_2027_Slides.pdf": ("Conf42 Chaos Engineering 2027\nIncompleteness in Production\nWhat your tests cannot prove\nKurt Goedel", ""),
              "final_v3.pdf": ("Breaking the Difference Engine\nwith fault injection\nAda Lovelace", ""),
              "holiday_pics.pdf": ("Summer 2027\nBeach and mountains", "")}
    docs = [{"title": t, "id": t} for t in ("Conf42_December_2027_Slides.pdf", "Conf42_December_2027_Slides.mp4", "final_v3.pdf",
                                            "holiday_pics.pdf", "lonely.mp4")]
    c3, o3, l3 = cloud.manual_claims(docs, active, lambda f: slides.get(f["title"], ("", "")))
    check("content: a deck naming nobody is matched by its first slide - to a purged talk too",
          o3.get("Conf42_December_2027_Slides.pdf") == "chaos2027" and c3["chaos2027"].get("Kurt Goedel", {}).get("deck"))
    check("content: the video called like that deck goes with it", o3.get("Conf42_December_2027_Slides.mp4") == "chaos2027"
          and c3["chaos2027"]["Kurt Goedel"]["video"] and events.match("Conf42_December_2027_Slides.mp4", lineups["chaos2027"])[0] is purged)
    check("content: a speaker on two lineups - the title on the slide picks the conference", o3.get("final_v3.pdf") == "chaos2027")
    check("content: a deck of another planet and a lone video stay left", "holiday_pics.pdf" not in o3 and "lonely.mp4" not in o3
          and sum(1 for x in l3 if x.startswith("- left:")) == 2)
    check("content: what was matched by content is said", sum(1 for x in l3 if x.startswith("- by its content:")) == 3)
    events.ALIASES.clear()
    del cloud.SCANNED[:]

    # a deck is opened once: the next pass remembers what it said (same file, same lineups)
    cloud.READS.clear()
    opened = []

    def counting(f):
        opened.append(f["title"])
        return slides.get(f["title"], ("", ""))
    cloud.manual_claims(docs, active, counting)
    first_pass = len(opened)
    events.ALIASES.clear()                               # the next pass is a new runner: nothing in memory
    del cloud.SCANNED[:]
    c4, o4, l4 = cloud.manual_claims(docs, active, counting)
    check("content: decks read on one pass are not opened again on the next - same answer",
          first_pass == 3 and len(opened) == 3 and o4 == o3 and sum(1 for x in l4 if x.startswith("- by its content:")) == 3)
    check("content: a remembered deck is not sent for a title check again", not cloud.SCANNED)
    lineups["chaos2027"][0]["title"] += " Again"
    events.ALIASES.clear()
    cloud.manual_claims(docs, active, counting)
    check("content: a changed lineup has the decks read afresh", len(opened) == 6)
    lineups["chaos2027"][0]["title"] = "Breaking the Difference Engine With Fault Injection"
    check("content: nothing of the file is kept, only a hash and the speaker",
          all(set(v) <= {"lineup", "talk", "slug", "why", "seen"} for v in cloud.READS.values()))
    cloud.READS.clear()
    events.ALIASES.clear()

    # an old upload folder: a deck naming nobody is opened too, and the video called like it goes with it
    class OldRun:
        ev = active["chaos2027"]
    keep_files, keep_reader = pipeline.drive_files, cloud.manual_reader
    pipeline.drive_files = lambda fid, api=None: docs + [{"title": "Edsger Dijkstra.mp4", "id": "named"}]
    cloud.manual_reader = lambda api=None: counting
    said = cloud.legacy_content(OldRun, "folder", lineups["chaos2027"])
    check("old folder: a deck naming nobody is matched by its first slide, its video with it",
          events.match("Conf42_December_2027_Slides.pdf", lineups["chaos2027"])[0] is purged
          and events.match("Conf42_December_2027_Slides.mp4", lineups["chaos2027"])[0] is purged and len(said) == 3)
    check("old folder: a deck of another planet stays unmatched", not events.match("holiday_pics.pdf", lineups["chaos2027"])[0])
    pipeline.drive_files, cloud.manual_reader = keep_files, keep_reader
    cloud.READS.clear()
    events.ALIASES.clear()
    del cloud.SCANNED[:]

    # a slip of the mouse in the recorder: the deck says whose talk it is
    tl = lineups["chaos2027"]
    ada = next(t for t in tl if t["speakers"] == "Ada Lovelace")
    t, note = intake.really({"speakers": "Ada Lovelace"}, slides["Conf42_December_2027_Slides.pdf"][0], "", tl)
    check("misclick: a deck that is clearly another speaker's talk moves the upload", t is purged)
    t, note = intake.really({"speakers": "Ada Lovelace"}, "Breaking Engines: Notes From a Year of Fault Injection\nAda Lovelace", "", tl)
    check("misclick: a drifted title is normal", t is None and note == "")
    t, note = intake.really({"speakers": "Ada Lovelace"}, slides["holiday_pics.pdf"][0], "", tl)
    check("misclick: another planet with no other talk in sight is flagged, not moved", t is None and "does not look like" in note)
    t, note = intake.really({"speakers": "Ada Lovelace"}, "", "", tl)
    check("misclick: a first slide without text says nothing", t is None and note == "")

    # the title on the first slide replaces the lineup's - guarded
    first = "Conf42 Chaos Engineering 2027\nBreaking Engines\nNotes From a Year of Fault Injection\nAda Lovelace\nCountess"
    check("title: a newer wording from the slide is taken", intake.checked_title("Breaking Engines: Notes From a Year of Fault Injection", first, ada)
          == "Breaking Engines: Notes From a Year of Fault Injection")
    check("title: the same title in other typography changes nothing", intake.checked_title("BREAKING THE DIFFERENCE ENGINE - WITH FAULT INJECTION", first, ada) is None)
    check("title: a word that is not on the slide is refused", intake.checked_title("Breaking Engines: Notes From a Decade of Fault Injection", first, ada) is None)
    check("title: the speaker's name is not a title", intake.checked_title("Ada Lovelace Countess", first + " Countess", ada) is None)
    check("title: a title from another planet is refused", intake.checked_title("Summer Beach and Mountains", "Summer Beach and Mountains 2027", ada) is None)
    posted = []
    out = list(intake.post_titles({"db_path": "x/CHAOS_2027.csv"}, [{"key": "Ada Lovelace", "name1": "Ada Lovelace", "name2": "", "was": "a", "title": "b"}],
                                  post=lambda b: posted.append(b) or {"ok": True, "results": {"Ada Lovelace": "written"}}))
    check("title: the new title goes to the event's tab", posted and posted[0]["tab"] == "CHAOS_2027" and posted[0]["action"] == "titles" and "is now" in out[0])
    out = list(intake.post_titles({"db_path": "x/CHAOS_2027.csv"}, [{"key": "Ada Lovelace", "name1": "Ada Lovelace", "name2": "", "was": "a", "title": "b"}],
                                  post=lambda b: {"ok": False, "error": "bad action"}))
    check("title: an old upload script is said, the pass goes on", "needs v11" in out[0])
    lineups["chaos2027"].remove(purged)

    # a yes to "newer video on Drive - redo it?" takes exactly that upload
    r2 = pipeline.Run("mlops2027")
    r2.state["talks"]["Grace Hopper"] = {"steps": {"upload": {"status": "done"}}, "finished": "2026-11-01T00:00:00", "sizes_seen": [5],
                                         "source": "Grace Hopper.mp4"}
    v, why = cloud.legacy_verdict(r2, {}, lineups["mlops2027"], "Grace Hopper.mp4", 1000, "2026-11-02T10:00:00Z", None)
    check("reupload: a different file of a finished talk is made again", v is True and "NEW VERSION" in why)
    v, why = cloud.legacy_verdict(r2, {}, lineups["mlops2027"], "Grace Hopper.mp4", 5, "2026-11-02T10:00:00Z", None)
    check("reupload: the exact same file changes nothing", v is None and "already in Descript" in why)
    newest = {"Grace Hopper": "2026-11-03T10:00:00Z"}
    v, why = cloud.legacy_verdict(r2, {}, lineups["mlops2027"], "Grace Hopper.mp4", 900, "2026-11-02T09:00:00Z", None, newest=newest)
    v2, _ = cloud.legacy_verdict(r2, {}, lineups["mlops2027"], "Grace Hopper.mp4", 1000, "2026-11-03T10:00:00Z", None, newest=newest)
    check("reupload: of several new files only the newest is taken", v == "ignore" and "is ignored" in why and v2 is True)

    # who owns a talk
    owned = {"Alan Turing": {"source": "conf42.com/record", "deck": False}}
    owned = cloud.with_manual(owned, {"Grace Hopper": {"video": True, "deck": True}, "Alan Turing": {"video": True, "deck": True},
                                      "Ada Lovelace": {"video": False, "deck": True}})
    check("order: conf42.com/record keeps its talk when the Manual folder has it too", owned["Alan Turing"]["source"] == "conf42.com/record")
    check("order: the Manual folder owns a talk it has a video of", owned["Grace Hopper"]["source"] == "the Manual upload folder")
    check("order: a deck alone in the Manual folder owns nothing", "Ada Lovelace" not in owned)

    run = pipeline.Run("mlops2027")
    tl = lineups["mlops2027"]

    def verdict(name, auto=owned, here="the old folder"):
        return cloud.legacy_verdict(run, auto, tl, name, 1000, "2026-11-01T10:00:00Z", None, here)
    v, why = verdict("Grace Hopper.mp4")
    check("old folder: a video of a Manual-folder talk is ignored", v == "ignore" and "came through the Manual upload folder" in why)
    v, why = verdict("Alan Turing.mp4", here="the Manual upload folder")
    check("manual: a video of a conf42.com/record talk is ignored", v == "ignore" and "came through conf42.com/record - the Manual upload folder is ignored" in why)
    check("a deck is taken from a lower source when the owner brought none", verdict("Alan Turing slides.pdf")[0] is True)
    check("a deck is ignored when the owner brought one", verdict("Grace Hopper slides.pdf")[0] == "ignore")
    check("a talk nobody above has is taken as before", verdict("Ada Lovelace.mp4")[0] is None)
    check("a set of talks still works (conf42.com/record, with deck)", verdict("Alan Turing slides.pdf", {"Alan Turing"})[0] == "ignore")

    # conf42.com/record owns accepted AND held talks, not rejected ones
    os.makedirs(os.path.join(cloud.intake.REPO_RUNS, "mlops2027"))
    cloud.intake.Intake(None).save("mlops2027", {"event": "mlops2027", "items": {
        "a": {"outcome": "accept", "talk": "Ada Lovelace", "slides_id": "x"},
        "b": {"outcome": "hold", "talk": "Grace Hopper", "slides_id": None},
        "c": {"outcome": "reject", "talk": "Alan Turing"}, "d": {"outcome": "hold", "reason": "unmatched"}}})
    o = cloud.auto_owned("mlops2027")
    check("record: accepted and held talks are owned, rejected ones fall to the next source",
          o == {"Ada Lovelace": {"source": "conf42.com/record", "deck": True}, "Grace Hopper": {"source": "conf42.com/record", "deck": False}})
    check("record: only accepted talks count as 'came through' for the restart", cloud.auto_talks("mlops2027") == {"Ada Lovelace"})

    # ---- the wrong conference picked in the recorder (Marek 2026-11-15: "whatever he says, goes") ----
    it = cloud.intake
    two = {"chaos2027": ("Chaos Engineering", "Chaos Engineering for AI Agents: Breaking Permissions, Tools, and Context on Purpose"),
           "mlops2027": ("MLOps", "Testing Agents for Permission Leaks: Authorization Evals in the Delivery Pipeline")}
    deck = "Conf42 MLOps 2026 Testing Agents for Permission Leaks Authorization evals in the delivery pipeline Ada Lovelace"
    name = "Testing Agents for Permission Leaks Authorization Evals in the Delivery Pipeline.pdf"
    hello = "Hi everyone and welcome to Conforded to MLOPS. I am Ada, a senior engineer"
    signs = it.conference_signs(deck, name, hello, two)
    check("wrong conference: deck, file name and greeting all point at the other event",
          len(signs["mlops2027"]) == 3 and not signs["chaos2027"])
    check("wrong conference: three signs, none for the filed event -> re-filed", it.wrong_conference("chaos2027", signs)[:2] == ("refile", "mlops2027"))
    check("right conference: the same signs for the filed event -> nothing", it.wrong_conference("mlops2027", signs)[0] is None)
    one = it.conference_signs("", "slides final.pdf", "Hello and welcome to Conf42 ML Ops, I am Ada", two)
    check("wrong conference: the greeting alone -> hold, not moved", it.wrong_conference("chaos2027", one)[:2] == ("hold", "mlops2027"))
    none = it.conference_signs("My talk about agents", "deck.pdf", "Hi, I am Ada and today we talk about agents", two)
    check("no signs -> stays where it was filed", it.wrong_conference("chaos2027", none) == (None, None, ""))
    both = it.conference_signs("Conf42 Chaos Engineering 2027", "x.pdf", "welcome to Conf42 MLOps", two)
    check("signs for both -> stays (one each)", it.wrong_conference("chaos2027", both)[0] is None)
    late = it.conference_signs("", "", " ".join(["word"] * 60) + " mlops", two)
    check("the conference named after the greeting is no sign", not late["mlops2027"])
    nested = it.conference_signs("Conf42 Platform Engineering 2027", "", "welcome to platform engineering",
                                 {"a": ("Engineering", "T one"), "b": ("Platform Engineering", "T two")})
    check("a name inside another event's name is never a sign", not nested["a"] and len(nested["b"]) == 2)

    class FakeDrive:
        root, moved, text = "ROOT", [], {}

        def folder(self, parent, name):
            return "%s/%s" % (parent, name)

        def move(self, fid, parent):
            self.moved.append((fid, parent))

        def put_text(self, fid, text, mime="application/json"):
            self.text[fid] = text
    lineups["chaos2027"] = [dict(t, banished=False) for t in lineups["chaos2027"]]
    cloud.intake.youtube.talk_rows = lambda ev: [{"speakers": t["speakers"], "title": t["title"]} for t in lineups[ev["short_url"]]]
    cloud.intake.youtube.talk_page = lambda ev, r: "%s_%s" % (ev["short_url"], r["speakers"].replace(" ", "_"))
    fd = FakeDrive()
    sorter = cloud.intake.Intake(fd, active=active)
    rec, info = {}, {"event": {"slug": "mlops2027"}, "talk": {"k": "mlops2027_Ada_Lovelace", "names": ["Ada Lovelace"], "title": "old"}, "typed": "Ada Lovelace"}
    sorter.refile("mlops2027", {"items": {}}, {"id": "UP", "name": "Ada (x)"}, {"talk.json": {"id": "TJ"}}, info, rec, "chaos2027", "the deck says so")
    import json as _json
    new = _json.loads(fd.text.get("TJ") or "{}")
    check("re-file: the folder moves to the other event", fd.moved == [("UP", "ROOT/chaos2027")] and sorter.refiled == ["chaos2027"])
    check("re-file: talk.json names the other event and talk, the original is kept",
          new.get("event", {}).get("slug") == "chaos2027" and new["talk"]["k"] == "chaos2027_Ada_Lovelace"
          and new["refiled"]["from"] == "mlops2027" and new["refiled"]["talk"]["k"] == "mlops2027_Ada_Lovelace")
    check("re-file: this event forgets the upload", rec["outcome"] == "refiled" and rec["done"] and rec["talk"] is None and rec["refiled_to"] == "chaos2027")
    fd2 = FakeDrive()
    fd2.moved, fd2.text = [], {}
    dry = cloud.intake.Intake(fd2, active=active, dry_run=True)
    dry.refile("mlops2027", {"items": {}}, {"id": "UP", "name": "Ada (x)"}, {"talk.json": {"id": "TJ"}}, info, {}, "chaos2027", "why")
    check("re-file: a dry run moves nothing", not fd2.moved and not fd2.text)

    # ---- captions on older videos never get in the way of the talks' own rollout (Marek 2026-11-16) ----
    import datetime as _dt
    night, noon = _dt.datetime(2027, 1, 5, 5, 30, tzinfo=_dt.timezone.utc), _dt.datetime(2027, 1, 5, 12, 30, tzinfo=_dt.timezone.utc)
    runs = cloud.intake.REPO_RUNS
    cloud.ytupload = __import__("factory.ytupload", fromlist=["x"])
    cloud.ytupload.REPO_RUNS = runs

    def event_state(slug, talks, tube):
        os.makedirs(os.path.join(runs, slug), exist_ok=True)
        with open(os.path.join(runs, slug, "state.json"), "w", encoding="utf-8") as f:
            _json.dump({"talks": talks}, f)
        with open(os.path.join(runs, slug, "youtube.json"), "w", encoding="utf-8") as f:
            _json.dump({k: {"id": "yt"} for k in tube}, f)
    event_state("mlops2027", {"Ada Lovelace": {"finished": "x"}}, ["Ada Lovelace"])
    check("captions: everything on YouTube, nothing in the making, end of YouTube's day -> clear",
          cloud.rollout_clear(["mlops2027"], [], {}, None, night) == (True, ""))
    ok, why = cloud.rollout_clear(["mlops2027"], [], {}, None, noon)
    check("captions: not in the middle of YouTube's day", not ok and "12:00 UTC" in why)
    ok, why = cloud.rollout_clear(["mlops2027"], ["chaos2027: KeyError"], {}, None, night)
    check("captions: not when something failed in the pass", not ok and "failed" in why)
    event_state("mlops2027", {"Ada Lovelace": {"finished": "x"}, "Grace Hopper": {"finished": "x"}}, ["Ada Lovelace"])
    ok, why = cloud.rollout_clear(["mlops2027"], [], {}, None, night)
    check("captions: not while a finished talk waits for its upload", not ok and "Grace Hopper" in why)
    event_state("mlops2027", {"Ada Lovelace": {}}, [])
    ok, why = cloud.rollout_clear(["mlops2027"], [], {}, None, night)
    check("captions: not while an accepted talk is still being made", not ok and "still being made" in why)
    event_state("mlops2027", {"Ada Lovelace": {"finished": "x"}}, ["Ada Lovelace"])
    check("captions: the hours are a setting", cloud.rollout_clear(["mlops2027"], [], {"captions_utc_hours": [10, 14]}, None, noon)[0])

    # ---- what needs a look, for the factory's pages (Marek 2026-11-16) ----
    from factory import problems
    state = {"talks": {"Ada Lovelace": {"finished": "x", "steps": {"qa": {"status": "done", "flags": ["picture changes at 0:00.2 - check the start"]}}},
                       "Grace Hopper": {"error": "Descript said no", "steps": {"edit": {"status": "failed"}}},
                       "Alan Turing": {"finished": "x", "steps": {}}, "Edsger Dijkstra": {"needs_new_video": "no sound"},
                       "Factory Test": {"error": "ignored"}},
             "unmatched": [{"file": "my talk final.mp4", "why": "no speaker in the CSV matches"}]}
    inbox = {"items": {"a": {"folder": "Nobody (x)", "outcome": "hold", "reason": "unmatched"},
                       "b": {"folder": "Junk (x)", "outcome": "reject", "reason": "too-short", "decided": problems.now()},
                       "c": {"folder": "Old junk (x)", "outcome": "reject", "reason": "too-short", "decided": "2020-01-01T00:00:00+00:00"},
                       "d": {"folder": "Broken (x)", "error": "RuntimeError: boom"},
                       "e": {"folder": "Ada (x)", "outcome": "accept", "talk": "Ada Lovelace", "decided": problems.now(),
                             "flags": ["distorted sound", "recorded under chaos2027 - re-filed here, the overlay is swapped"]}}}
    tube = {"Ada Lovelace": {"id": "yt1", "captions": False, "captions_note": "refused"}}
    got = problems.items("mlops2027", state, inbox, tube,
                         ["- left: `deck.pdf` - no speaker of the lineup in the file name - not taken",
                          "- left: `Ada Lovelace.mp4` - Ada Lovelace came through conf42.com/record - the old folder is ignored", "- taken: `x.mp4`"],
                         ["Blocked.mp4 (needs a Google sign-in)"])
    text = " || ".join("%s:%s" % (i["k"], i["t"]) for i in got)
    check("problems: a talk that stopped, with the step", "fail:Grace Hopper: stopped at edit - Descript said no" in text)
    check("problems: a finished talk that is not on YouTube", "fail:Alan Turing is edited but not on YouTube yet" in text)
    check("problems: a talk that needs a new video", "fail:Edsger Dijkstra needs a new video from the speaker - no sound" in text)
    check("problems: held, recently rejected and unsortable uploads", "look:upload Nobody (x) is held: unmatched" in text
          and "look:upload Junk (x) was rejected (too-short)" in text and "fail:upload Broken (x) could not be sorted" in text and "Old junk" not in text)
    check("problems: QA and intake flags, captions that did not go up", "look:Ada Lovelace: picture changes at 0:00.2" in text
          and "look:Ada Lovelace: distorted sound" in text and "the captions did not go up (refused)" in text)
    check("problems: a file nobody is named in, a file Drive would not hand out, a video matching nobody",
          "not taken: deck.pdf" in text and "Drive would not hand out Blocked.mp4" in text and "my talk final.mp4" in text)
    check("problems: a duplicate in a lower folder and a re-filed talk are normal, the test talk is not listed",
          "is ignored" not in text and "re-filed" not in text and "Factory Test" not in text)
    pp = os.path.join(tmp, "problems.json")
    d = problems.write({"mlops2027": got, "chaos2027": []}, [], [problems.item("look", "kept: x.mp4")], "https://github.com/conf42/src/actions/runs/1", pp)
    check("problems: the pass's report (events with nothing are left out)", d["ok"] and list(d["events"]) == ["mlops2027"] and d["all"][0]["t"] == "kept: x.mp4")
    d = problems.write({"chaos2027": [problems.item("fail", "x")]}, ["chaos2027: KeyError"], [], None, pp)
    check("problems: an event the pass did not touch keeps its list; a failure makes the pass not ok",
          not d["ok"] and sorted(d["events"]) == ["chaos2027", "mlops2027"] and d["failed"] == ["chaos2027: KeyError"])
    check("problems: a pass that reported itself is not overwritten by the workflow's last step", not problems.mark("failure", "2000-01-01T00:00:00+00:00", None, pp))
    check("problems: a green pass marks nothing", not problems.mark("success", "2999-01-01T00:00:00+00:00", None, pp))
    check("problems: a pass that died before its report says so", problems.mark("cancelled", "2999-01-01T00:00:00+00:00", "https://github.com/x", pp)
          and "ran out of time" in problems.load(pp)["failed"][0] and problems.load(pp)["ok"] is False and "mlops2027" in problems.load(pp)["events"])

    # ---- Talk Highlights (Marek 2026-11-16): the rules, without video or Claude ----
    from factory import highlights
    ev27 = {"short_url": "mlops2027", "title": "Conf42 MLOps 2027", "date": "2027-01-10"}
    check("highlights: from the set date on, never before it, off when switched off",
          highlights.since({"highlights_from": "2026-11-19"}, ev27) and not highlights.since({"highlights_from": "2027-02-01"}, ev27)
          and not highlights.since({}, ev27) and not highlights.since({"highlights_from": "2026-11-19", "highlights": False}, ev27))
    check("highlights: the PDF's name sits next to the deck's", highlights.name_for("Ada Lovelace", ev27) == "Ada Lovelace - Conf42 MLOps 2027 - Talk Highlights.pdf")
    picks = highlights.clean([{"n": 5, "caption": "  The   retry loop  "}, {"n": 2, "caption": "Config", "crop": [0, 0, 1, .9]},
                              {"n": 2, "caption": "twice"}, {"n": 99, "caption": "no such tile"}, {"n": 3, "caption": ""},
                              {"n": 4, "caption": "cut to nothing", "crop": [0, 0, .3, 1]}, {"n": 6, "caption": "whole", "crop": [0, 0, 1, 1]},
                              {"n": "7", "caption": "not a number"}], 10)
    check("highlights: Claude's picks are checked - known tiles, once, in talk order, tidy captions",
          [p["n"] for p in picks] == [2, 5, 6] and picks[1]["caption"] == "The retry loop")
    check("highlights: a crop is kept when most of the picture stays, a tile whose crop leaves too little goes",
          picks[0]["crop"] == [0.0, 0.0, 1.0, 0.9] and picks[2]["crop"] is None and 4 not in [p["n"] for p in picks])
    check("highlights: never more than the cap", len(highlights.clean([{"n": i, "caption": "x"} for i in range(1, 30)], 40)) == highlights.MAX_GOOD)

    # slides shared as a screen: every distinct slide, captions not needed, a higher cap
    deck = highlights.clean([{"n": 3, "caption": ""}, {"n": 1, "caption": ""}, {"n": 1, "caption": ""}, {"n": 2}], 5, slides=True)
    check("highlights: a deck rebuilt from the screen keeps every slide once, in order, without captions", [p["n"] for p in deck] == [1, 2, 3])
    check("highlights: a rebuilt deck may be long, highlights may not",
          len(highlights.clean([{"n": i, "caption": ""} for i in range(1, 61)], 60, slides=True)) == 60)
    check("highlights: the rebuilt deck carries the deck's own name", highlights.deck_name("Ada Lovelace", ev27) == "Ada Lovelace - Conf42 MLOps 2027.pdf")
    # the recorder's stills: a stored zip of PNGs named by order and second
    import zipfile
    from PIL import Image
    zp, pics = os.path.join(tmp, "stills.zip"), os.path.join(tmp, "pics")
    os.makedirs(pics)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
        for i, sec in enumerate((3.6, 61.0, 125.4)):
            Image.new("RGB", (64, 36), (10 * i, 20, 30)).save(os.path.join(pics, "p.png"))
            z.write(os.path.join(pics, "p.png"), "%03d_t%.1f.png" % (i + 1, sec))
        z.writestr("004_t200.0.png", b"not a picture")
        z.writestr("notes.txt", "not a still")
        z.writestr("../evil.png", b"x")
    got_stills = highlights.stills(zp, pics)
    check("highlights: the recorder's stills are read in order with their second; anything else in the zip is left out",
          [(c["n"], c["t"]) for c in got_stills] == [(1, 3.6), (2, 61.0), (3, 125.4)] and all(c["still"] for c in got_stills))
    check("highlights: a zip that is not one gives no stills", highlights.stills(os.path.join(pics, "p.png"), pics) == [])
    pages = [Image.new("RGB", (1920, 1080), (200, 30 * i, 40)) for i in range(4)]
    out_pdf = highlights.deck(pages, {"title": "T"}, os.path.join(tmp, "deck", "d.pdf"))
    from pypdf import PdfReader
    check("highlights: the rebuilt deck is a PDF with one slide a page", len(PdfReader(out_pdf).pages) == 4)
    out_pdf = highlights.pdf([(p, "A caption that says what is on the screen", 65) for p in pages[:3]], {"title": "T", "speakers": "Ada", "event": "E"}, os.path.join(tmp, "deck", "h.pdf"))
    check("highlights: the highlights PDF has one highlight a page and stays under the deck limit",
          len(PdfReader(out_pdf).pages) == 3 and os.path.getsize(out_pdf) <= highlights.MAX_MB * 1e6)

    # ---- slides put back into a talk whose screen never moved (reslide.py, Marek 2026-11-16) ----
    from factory import reslide
    ok_starts, why = reslide.check([{"slide": 2, "at": 40}, {"slide": 1, "at": 5}, {"slide": 3, "at": 95.5}, {"slide": 3, "at": 99}, {"slide": 9, "at": 120}], 4, 600)
    check("reslide: Claude's times are checked - deck order, slide 1 at the start, unknown and repeated slides out",
          ok_starts == [(0, 0.0), (1, 40.0), (2, 95.5)] and why == "")
    check("reslide: times that do not rise are refused", reslide.check([{"slide": 1, "at": 0}, {"slide": 2, "at": 50}, {"slide": 3, "at": 51}], 3, 600)[0] is None)
    check("reslide: too few slides placed is refused", reslide.check([{"slide": 1, "at": 0}, {"slide": 2, "at": 50}, {"slide": 3, "at": 90}], 12, 600)[0] is None)
    check("reslide: a slide after the end is refused", reslide.check([{"slide": 1, "at": 0}, {"slide": 2, "at": 50}, {"slide": 3, "at": 599}], 3, 600)[0] is None)
    check("reslide: 'way less than the deck' is a quarter of its pages (never or once always counts)",
          (reslide.few(18), reslide.few(4), reslide.few(40)) == (4, 1, 10))
    check("reslide: deck marks that did not show become the slides' times",
          reslide.marks({"deck_marks_x": "12.5+ 80.1+ 95.0+ 140+ 200.4+", "deck_marks": ""}, 8) == [(0, 0.0), (1, 12.5), (2, 80.1), (3, 95.0), (4, 140.0), (5, 200.4)])
    check("reslide: back and forward marks are followed, turns that showed count too",
          reslide.marks({"deck_marks_x": "50+ 60- 70+ 90+", "deck_marks": "0:1 20:2"}, 5) == [(0, 0.0), (1, 20.0), (2, 50.0), (1, 60.0), (2, 70.0), (3, 90.0)])
    check("reslide: when every turn showed there is nothing to put back", reslide.marks({"deck_marks_x": "", "deck_marks": "0:1 30:2 60:3"}, 6) is None)
    check("reslide: marks that reach too little of the deck are no use", reslide.marks({"deck_marks_x": "10+ 20+"}, 20) is None)
    srt_p = os.path.join(tmp, "t.srt")
    with open(srt_p, "w", encoding="utf-8") as f:
        for i in range(30):
            f.write("%d\n00:%02d:%02d,000 --> 00:%02d:%02d,900\nwords %d here\n\n" % (i + 1, i * 5 // 60, i * 5 % 60, i * 5 // 60, i * 5 % 60 + 4, i))
    passages = reslide.cues(srt_p)
    check("reslide: the transcript is read as passages of about 12 seconds with their start", passages[0][0] == 0.0 and passages[1][0] == 20.0 and "words 0 here" in passages[0][1] and len(passages) >= 7)
    check("reslide: switched off, or a talk without a deck, changes nothing",
          reslide.make("x.mp4", None, None, "mlops2027", {}, {"reslide": False}).get("none") == "switched off"
          and reslide.make("x.mp4", os.path.join(tmp, "nope.pdf"), None, "mlops2027", {}, {}).get("none") == "the talk has no deck")

    class FakeRun:
        ev, cfg, dir = dict(ev27, db_path=""), {"highlights_from": "2026-11-19"}, os.path.join(tmp, "hl")
        slides_dir, inp = os.path.join(tmp, "hl", "slides"), os.path.join(tmp, "hl", "in")

        def talk(self, key):
            return {"source": "nothing.mp4"}
    os.makedirs(FakeRun.slides_dir)
    os.makedirs(FakeRun.inp)
    check("highlights: no original video on the machine -> none, with the reason", "not on this machine" in highlights.make(FakeRun(), "Ada Lovelace").get("none", ""))
    open(os.path.join(FakeRun.slides_dir, "Ada_Lovelace_slides.pdf"), "wb").close()
    check("highlights: slides in, then no highlights (a deck under the speaker's own file name counts)",
          highlights.make(FakeRun(), "Ada Lovelace") == {"none": "the talk has slides"})
    check("highlights: the test talk gets none", highlights.make(FakeRun(), events.TEST_TALK) == {"none": "the test talk"})
    FakeRun.cfg = {"highlights_from": "2028-01-01"}
    check("highlights: an event before the start date gets none", highlights.make(FakeRun(), "Grace Hopper") == {"none": "before highlights_from"})

    # two videos for one talk are not always two versions (2026-11-29: a silent demo clip replaced the talk)
    from factory import media, problems
    lineups["extras2027"] = talks("Ada Lovelace", "Grace Hopper", "Alan Turing")
    active["extras2027"] = {"short_url": "extras2027", "name": "Extras", "title": "Conf42 Extras 2027", "db_path": ""}
    facts = {}                                           # file size -> (has sound, seconds): no ffmpeg in this test

    def put(run, name, size, sound, seconds):
        with open(os.path.join(run.inp, name), "wb") as f:
            f.write(b"x" * size)
        facts[size] = (sound, seconds)
    media.has_sound = lambda p: facts[os.path.getsize(p)][0]
    media.probe = lambda p: {"width": 1920, "height": 1080, "duration": facts[os.path.getsize(p)][1]}
    ex = pipeline.Run("extras2027")
    put(ex, "Ada Lovelace - Conf42 Extras 2027.mp4", 1000, True, 800)
    put(ex, "Ada Lovelace demo.mp4", 300, False, 300)
    put(ex, "Alan Turing demo.mp4", 310, False, 200)      # the clip sorts first here, the talk comes second
    put(ex, "Alan Turing talk.mp4", 1100, True, 900)
    put(ex, "Grace Hopper.mp4", 1200, True, 1000)
    ex.match()
    ada, alan = ex.state["talks"]["Ada Lovelace"], ex.state["talks"]["Alan Turing"]
    check("extras: a clip with no sound does not replace the talk", os.path.getsize(os.path.join(ex.inp, ada["source"])) == 1000
          and not ada.get("redone") and [x["file"] for x in ada.get("extras", [])] == ["Ada Lovelace demo.mp4"])
    check("extras: the clip first, the talk second -> the talk wins and the clip is noted",
          os.path.getsize(os.path.join(ex.inp, alan["source"])) == 1100 and [x["size"] for x in alan.get("extras", [])] == [310])
    put(ex, "Grace Hopper rehearsal.mp4", 500, True, 400)
    put(ex, "Grace Hopper v2.mp4", 1250, True, 950)
    ex.match()
    grace = ex.state["talks"]["Grace Hopper"]
    check("extras: a much shorter video is set aside, a real new version still replaces",
          os.path.getsize(os.path.join(ex.inp, grace["source"])) == 1250 and [x["size"] for x in grace.get("extras", [])] == [500]
          and len(grace.get("redone") or []) == 1)
    check("extras: the cloud does not fetch a set-aside clip again",
          cloud.legacy_verdict(ex, {}, lineups["extras2027"], "Ada Lovelace demo.mp4", 300, "2027-01-01", None)[0] == "ignore")
    for f in os.listdir(ex.inp):                         # a fresh cloud runner: nothing here, every version comes again
        os.remove(os.path.join(ex.inp, f))
    put(ex, "Grace Hopper.mp4", 1200, True, 1000)
    put(ex, "Grace Hopper v2.mp4", 1250, True, 950)
    put(ex, "Grace Hopper rehearsal.mp4", 500, True, 400)
    ex.match()
    check("extras: on a fresh runner the talk is made from its newest version, not from whichever file sorts last",
          os.listdir(ex.inp) == [grace["source"]] and os.path.getsize(os.path.join(ex.inp, grace["source"])) == 1250)
    said = [x["t"] for x in problems.items("extras2027", ex.state, {}, {})]
    check("extras: the set-aside clip is said on the factory page", any("Ada Lovelace also sent" in t for t in said))

    # a clip put into a finished talk: the transcript and the chapters after it move on (insert.py)
    from factory import insert
    srt = os.path.join(tmp, "t.srt")
    with open(srt, "w", encoding="utf-8") as f:
        f.write("1\n00:05:50,000 --> 00:05:58,500\nbefore\n\n2\n00:05:59,000 --> 00:06:02,000\nafter\n")
    insert.shift_srt(srt, 357.0, 300.0)
    got = open(srt, encoding="utf-8").read()
    check("insert: a cue across the point ends at it, cues after it move on",
          "00:05:50,000 --> 00:05:57,000" in got and "00:10:59,000 --> 00:11:02,000" in got)
    ch = insert.shift_chapters([{"at": "0:00", "title": "Intro"}, {"at": "5:29", "title": "Setup"}, {"at": "5:57", "title": "Results"},
                                {"at": "7:37", "title": "Lessons"}], 357.0, 300.0, "Demo", pipeline._secs, pipeline._stamp)
    check("insert: the clip is its own chapter and later chapters move on",
          [(c["at"], c["title"]) for c in ch] == [("0:00", "Intro"), ("5:29", "Setup"), ("5:57", "Demo"), ("10:57", "Results"), ("12:37", "Lessons")])

    shutil.rmtree(tmp, ignore_errors=True)
    print("\n%s" % ("ALL PASSED" if not fails else "%d FAILED: %s" % (len(fails), "; ".join(fails))))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
