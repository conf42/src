"""Webinars: free one-hour live sessions on Luma, one row each in _db/WEBINARS.csv (Marek 2026-10-12).

The home page shows the next three upcoming ones; with none upcoming it keeps the latest past one up so the
band never disappears. Times are stored once (Date + Time in Timezone) and shown in the viewer's own timezone
by a small script in _webinars_section.html. Until the webinar pages ship, a card links to its Luma event.
"""
import datetime
import os
from zoneinfo import ZoneInfo

from .shared import make_remote_address, pick_picture_file, read_talk_csv

WEBINARS_CSV = "./_db/WEBINARS.csv"
SPLASH_FOLDER = "./assets/splash/"


def load_webinars(base_folder, path=WEBINARS_CSV):
    if not os.path.isfile(path):
        return {"webinars": [], "webinars_past": False}
    now = datetime.datetime.now(datetime.timezone.utc)
    webinars = []
    for w in read_talk_csv(path):
        if not w.get("Title") or not w.get("Date"):
            continue
        tz = ZoneInfo(w.get("Timezone") or "UTC")
        start = datetime.datetime.fromisoformat("%sT%s" % (w["Date"], w.get("Time") or "00:00")).replace(tzinfo=tz)
        end = start + datetime.timedelta(minutes=int(w.get("Duration") or 60))
        w["start"], w["end"] = start, end
        w["start_iso"] = start.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        w["thumbnail_path"] = pick_picture_file(base_folder + "/", SPLASH_FOLDER + w["Splash"]) if w.get("Splash") else ""
        # optional silent loop next to the splash: <splash name>_loop.mp4 (Marek 2026-12-11); the splash stays as its poster
        loop = SPLASH_FOLDER + os.path.splitext(w["Splash"])[0] + "_loop.mp4" if w.get("Splash") else ""
        w["loop_path"] = loop if loop and os.path.isfile(base_folder + "/" + loop) else ""
        # optional music next to it: <splash name>_sound.mp3 (Marek 2026-12-20); off until the visitor clicks the horn in the corner
        sound = SPLASH_FOLDER + os.path.splitext(w["Splash"])[0] + "_sound.mp3" if w.get("Splash") else ""
        w["sound_path"] = sound if sound and os.path.isfile(base_folder + "/" + sound) else ""
        w["picture"] = make_remote_address("headshots", w["Picture1"]) if w.get("Picture1") else ""
        # the presenters (a second one optional since 2026-10-13): name, job title, company, LinkedIn, headshot (static/headshots)
        w["hosts"] = [dict(name=w["Name%d" % k].strip(), title=(w.get("JobTitle%d" % k) or "").strip(),
                           company=(w.get("Company%d" % k) or "").strip(), linkedin=(w.get("LinkedIn%d" % k) or "").strip(),
                           picture=make_remote_address("headshots", w["Picture%d" % k]) if (w.get("Picture%d" % k) or "").strip() else "")
                      for k in (1, 2) if (w.get("Name%d" % k) or "").strip()]
        w["is_past"] = end <= now
        if w["is_past"] and w.get("YouTube"):
            w["url"] = w["YouTube"]
        else:
            w["url"] = w.get("LumaURL") or "https://lu.ma/event/%s" % w.get("LumaEvt", "")
        webinars.append(w)
    upcoming = sorted((w for w in webinars if not w["is_past"]), key=lambda w: w["start"])
    past = sorted((w for w in webinars if w["is_past"]), key=lambda w: w["start"], reverse=True)
    print("Webinars: %d upcoming, %d past" % (len(upcoming), len(past)))
    for w in upcoming:
        if not w["sound_path"]:
            print("  no sound yet for %s: add <splash name>_sound.mp3 next to its splash" % w["Title"])
    # "Previously" (Marek 2026-11-24): up to three past ones as small tiles under the main cards, never one shown above
    previous = past[:3] if upcoming else past[1:4]
    return {"webinars": upcoming[:3] or past[:1], "webinars_past": not upcoming, "webinars_previous": previous}
