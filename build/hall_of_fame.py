"""Hall of fame (/hall-of-fame, Marek 2026-12-03): the Conf42 YouTube channel's analytics for the community.

_db/youtube_analytics.json is pulled daily by the factory (factory/factory/ytanalytics.py, read-only sign-in, public
videos only). Here every video is matched to its talk page by YouTube id and the page's data is put together: headline
numbers, the monthly series, the leaderboard's videos, speakers and event tracks by watch time, and where the audience
is. The page draws it in the browser from one JSON blob.

Watch time, not views, is the default ranking: a few videos carry thousands of views a few seconds long (ads, embeds),
and hours watched is what a talk actually earned.
"""
import json
import os
import re
from collections import defaultdict

PATH = "./_db/youtube_analytics.json"
BOARD = 600          # videos kept per ranking for the page (by hours, views, likes, last 28 days)
SOURCES = {"EXT_URL": "Other websites", "YT_SEARCH": "YouTube search", "NO_LINK_OTHER": "Direct or unknown", "ADVERTISING": "Advertising",
           "SUBSCRIBER": "Subscribers' feeds", "PLAYLIST": "Playlists", "RELATED_VIDEO": "Suggested videos", "YT_CHANNEL": "Channel page",
           "YT_OTHER_PAGE": "Other YouTube pages", "NOTIFICATION": "Notifications", "END_SCREEN": "End screens", "SHORTS": "Shorts feed",
           "NO_LINK_EMBEDDED": "Embedded players", "HASHTAGS": "Hashtags", "CAMPAIGN_CARD": "Campaign cards", "ANNOTATION": "Cards",
           "LIVE_REDIRECT": "Live redirects", "PRODUCT_PAGE": "Product pages", "SOUND_PAGE": "Sound pages", "VIDEO_REMIXES": "Remixes"}
DEVICES = {"MOBILE": "Phone", "DESKTOP": "Computer", "TABLET": "Tablet", "TV": "TV", "GAME_CONSOLE": "Game console", "UNKNOWN_PLATFORM": "Other"}


def _minutes(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$", iso or "")
    return (int(m.group(1) or 0) * 60 + int(m.group(2) or 0) + int(m.group(3) or 0) / 60) if m else 0


def _track(event):
    return (event.get("name") or "").replace(" (SRE)", "")


def build(context, speakers, people=None, path=PATH):
    """-> the page's data, or None when the analytics file is not there (the page then says so)."""
    if not os.path.exists(path):
        print("Hall of fame: no", path)
        return None
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    talk_of = {}
    for event in context.get("events") or []:
        if "external_url" in event:
            continue
        for talk in event.get("talks_raw") or []:
            vid = (talk.get("YouTubeId") or "").strip()
            if vid and talk.get("short_url") and event.get("released", True):
                talk_of.setdefault(vid, (talk, event))
    rows, by_speaker, by_track = [], defaultdict(lambda: [0, 0, 0]), defaultdict(lambda: [0, 0, 0, ""])
    for v in d.get("videos") or []:
        hours = (v.get("estimatedMinutesWatched") or 0) / 60
        row = {"id": v["video"], "t": v.get("title") or "", "v": v.get("views") or 0, "h": round(hours, 1), "l": v.get("likes") or 0,
               "p": round(v.get("averageViewPercentage") or 0, 1), "r": v.get("views28") or 0, "d": v.get("published") or "",
               "m": round(_minutes(v.get("duration")))}
        hit = talk_of.get(v["video"])
        if hit:
            talk, event = hit
            names = [n for n in ((talk.get("Name1") or "").strip(), (talk.get("Name2") or "").strip()) if n]
            row.update(t=talk.get("Title") or row["t"], u=(talk.get("short_url") or "").replace(".html", ""), s=" & ".join(names),
                       e="%s %s" % (event.get("name"), event.get("year")), c=event.get("color") or "", k=_track(event))
            for n in names:
                if n in speakers:
                    a = by_speaker[n]
                    a[0] += hours; a[1] += row["v"]; a[2] += 1
            a = by_track[_track(event)]
            a[0] += hours; a[1] += row["v"]; a[2] += 1; a[3] = a[3] or event.get("color") or ""
        rows.append(row)
    keep = set()
    for key in ("h", "v", "l", "r"):
        keep.update(r["id"] for r in sorted(rows, key=lambda r: -r[key])[:BOARD])
    board = [r for r in rows if r["id"] in keep]
    people = people or {}
    top_speakers = [{"name": n, "h": round(a[0]), "v": a[1], "n": a[2], "picture": (people.get(n) or {}).get("picture") or "",
                     "company": (people.get(n) or {}).get("company") or ""}
                    for n, a in sorted(by_speaker.items(), key=lambda kv: -kv[1][0])[:12]]
    tracks = [{"name": n, "h": round(a[0]), "v": a[1], "n": a[2], "c": a[3]} for n, a in sorted(by_track.items(), key=lambda kv: -kv[1][0])[:12]]
    totals = d.get("totals") or {}
    ch = d.get("channel") or {}
    out = {
        "updated": d.get("updated"),
        "kpi": {"views": totals.get("views") or 0, "hours": round((totals.get("estimatedMinutesWatched") or 0) / 60),
                "subs": ch.get("subscribers") or (totals.get("subscribersGained") or 0) - (totals.get("subscribersLost") or 0),
                "likes": totals.get("likes") or 0, "videos": len(rows), "countries": len(d.get("countries") or []),
                "shares": totals.get("shares") or 0},
        "last28": d.get("last28") or {},
        "months": [[m["month"], m.get("views") or 0, round((m.get("estimatedMinutesWatched") or 0) / 60),
                    (m.get("subscribersGained") or 0) - (m.get("subscribersLost") or 0)]
                   for m in d.get("months") or [] if m["month"] >= "2020-02"],
        "videos": board,
        "speakers": top_speakers,
        "tracks": tracks,
        "countries": [[c["country"], c.get("views") or 0, round((c.get("estimatedMinutesWatched") or 0) / 60)] for c in (d.get("countries") or [])],
        "devices": [[DEVICES.get(x["deviceType"], x["deviceType"].replace("_", " ").title()), round((x.get("estimatedMinutesWatched") or 0) / 60)]
                    for x in d.get("devices") or []],
        "sources": [[SOURCES.get(x["insightTrafficSourceType"], x["insightTrafficSourceType"].replace("_", " ").capitalize()),
                     round((x.get("estimatedMinutesWatched") or 0) / 60)] for x in d.get("sources") or []],
    }
    out["months"] = out["months"][next((i for i, m in enumerate(out["months"]) if m[1]), 0):]     # from the first month with views
    print("Hall of fame: %d videos on the board (%d matched to talks), %d months" % (len(board), sum(1 for r in board if r.get("u")), len(out["months"])))
    return out
