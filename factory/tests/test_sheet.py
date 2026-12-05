"""YouTube links into Excels_for_WWW (ytupload.sheet_links) against a fake "Conf42 upload" script. Offline.
    python factory/tests/test_sheet.py   (from the src repo root)"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from factory import events, ytupload  # noqa: E402


def main():
    fails = []

    def check(what, ok):
        print("%s  %s" % ("ok  " if ok else "FAIL", what))
        if not ok:
            fails.append(what)

    ytupload.REPO_RUNS = tempfile.mkdtemp(prefix="sheet-test-")
    ev = {"short_url": "test2027", "db_path": os.path.join("x", "_db", "TEST_2027.csv")}
    raw = {k: {"name1": k, "name2": "", "title": "Talk of " + k} for k in ("Ada Lovelace", "Grace Hopper", "Alan Turing", "Factory Test")}
    done = {"Ada Lovelace": {"id": "aaaaaaaaaaa"}, "Grace Hopper": {"id": "bbbbbbbbbbb"}, "Alan Turing": {},
            "Factory Test": {"id": "ttttttttttt", "test": True}, "Gone Speaker": {"id": "ggggggggggg"}}
    asked = []

    def post(body):
        asked.append(body)
        return {"ok": True, "results": {"Ada Lovelace": "written", "Grace Hopper": "kept: https://youtu.be/typedbyhand"}}
    log = list(ytupload.sheet_links(ev, done, raw, post))
    check("tab named like the event's CSV", asked[0]["tab"] == "TEST_2027")
    check("only uploaded lineup talks are sent, never the test talk", [r["key"] for r in asked[0]["rows"]] == ["Ada Lovelace", "Grace Hopper"])
    check("the link is the short form", asked[0]["rows"][0]["url"] == "https://youtu.be/aaaaaaaaaaa")
    check("written link remembered", done["Ada Lovelace"].get("sheet") == "https://youtu.be/aaaaaaaaaaa")
    check("a typed link is kept and noted", "sheet" not in done["Grace Hopper"] and done["Grace Hopper"]["sheet_note"].startswith("kept"))
    check("log says both", any("YouTube link in TEST_2027 for Ada Lovelace" in l for l in log) and any("Grace Hopper - link not written" in l for l in log))
    check("state saved", "aaaaaaaaaaa" in open(os.path.join(ytupload.REPO_RUNS, "test2027", "youtube.json"), encoding="utf-8").read())

    asked.clear()
    list(ytupload.sheet_links(ev, done, raw, post))
    check("next pass asks only for the one still missing", [r["key"] for r in asked[0]["rows"]] == ["Grace Hopper"])

    old = list(ytupload.sheet_links(ev, done, raw, lambda b: {"ok": False, "error": "bad action"}))
    check("an old script is reported, nothing breaks", len(old) == 1 and "needs v7" in old[0])

    def boom(body):
        raise RuntimeError("network down")
    check("a failed call never fails the pass", "not written (network down)" in list(ytupload.sheet_links(ev, done, raw, boom))[0])

    done["Ada Lovelace"]["id"] = "ccccccccccc"            # the talk was redone and uploaded again
    asked.clear()
    list(ytupload.sheet_links(ev, done, raw, lambda b: asked.append(b) or {"ok": True, "results": {"Ada Lovelace": "written"}}))
    ada = next(r for r in asked[0]["rows"] if r["key"] == "Ada Lovelace")
    redone(check)
    restored(check)
    check("a new video replaces the factory's own earlier link", ada["was"] == "https://youtu.be/aaaaaaaaaaa"
          and done["Ada Lovelace"]["sheet"] == "https://youtu.be/ccccccccccc")
    print("\n%s" % ("ALL PASSED" if not fails else "%d FAILED: %s" % (len(fails), "; ".join(fails))))
    return len(fails)


def restored(check):
    """A speaker cut from the lineup whose video came late gets the row back (Marek 2026-12-04)."""
    T = lambda n, track, kw, **k: dict({"name1": n, "name2": "", "speakers": n, "title": "Talk", "keywords": kw, "track": track}, **k)
    raw = {t["speakers"]: t for t in [T("A", "security", "agents,secrets"), T("B", "data", "kafka"), T("Late", "security", "kafka", banished=True),
                                      T("Moved", "culture", "kafka", banished=True), T("Cut", "data", "x", banished=True),
                                      T("Old", "data", "x", banished=True), T("Factory Test", "", "", banished=True, test=True)]}
    up = lambda i, **k: dict({"id": i * 11, "uploaded_at": "2026-12-05T10:00:00Z"}, **k)
    done = {"A": up("a"), "Late": up("l"), "Moved": up("m"), "Cut": up("c", sheet="https://youtu.be/" + "c" * 11),
            "Old": up("o", uploaded_at="2026-10-01T10:00:00Z"), "Factory Test": up("t")}
    ev, asked, keep = {"short_url": "test2027", "db_path": os.path.join("x", "_db", "TEST_2027.csv")}, [], events.old_row
    events.old_row = lambda ev, k: {"Name1": k}
    try:
        log = list(ytupload.restore_rows(ev, done, raw, lambda b: asked.append(b) or {"ok": True, "results": {
            "Late": "restored, track security now has 4", "Moved": "every track is full (6 talks)"}}))
    finally:
        events.old_row = keep
    rows = {r["key"]: r for r in asked[0]["rows"]}
    check("only late uploads of cut speakers come back", sorted(rows) == ["Late", "Moved"])
    check("the old track first, else the closest", rows["Late"]["tracks"][0] == "security" and rows["Moved"]["tracks"][0] == "data")
    check("restored = link in the sheet; full = said", done["Late"].get("sheet") and done["Moved"].get("lineup_note") and len(log) == 2)


def redone(check):
    r = ytupload.redone_since
    check("redone after the upload = uploaded again", r({"redone": [{"at": "2026-11-20T10:00:00"}]}, {"id": "x", "uploaded_at": "2026-11-14T06:00:00Z"})
          and r({"redone": [{}, {}]}, {"id": "x", "redone": 1}))
    check("not redone since = left alone", not r({"redone": [{"at": "2026-11-10T10:00:00"}]}, {"id": "x", "uploaded_at": "2026-11-14T06:00:00Z"})
          and not r({"redone": [{}]}, {"id": "x", "redone": 1}) and not r({}, {"id": "x"}))


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
