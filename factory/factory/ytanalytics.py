"""YouTube Analytics for the Conf42 channel (Marek 2026-12-03: "provide all relevant analytics to our community" on
/hall-of-fame, pulled automatically instead of the hand-uploaded _db/video_stats.csv).

Its own READ-ONLY sign-in, apart from the upload one: the upload token (youtube_oauth.json, YOUTUBE_OAUTH_JSON) is never
touched or widened, so nothing here can break or misuse uploads. Same OAuth client, same Conf42-only Google Cloud
project and channel guards (ytupload).

  python -m factory analytics-login    one-time, in a browser: saves ~/.conf42-factory/youtube_analytics_oauth.json
  python -m factory analytics-check    the last 28 days' channel totals, to prove the sign-in and the API work

The Analytics API has its own allowance (not the 10,000 units a day uploads live on) and costs nothing.
"""
import datetime
import json
import os
import time

import requests

from . import ytupload

SCOPES = "https://www.googleapis.com/auth/yt-analytics.readonly https://www.googleapis.com/auth/youtube.readonly"
REPORTS = "https://youtubeanalytics.googleapis.com/v2/reports"
HOME = os.path.join(os.path.expanduser("~"), ".conf42-factory")
TOKEN_FILE = os.path.join(HOME, "youtube_analytics_oauth.json")   # outside every repo, never printed
ENV = "YOUTUBE_ANALYTICS_OAUTH_JSON"


def client():
    """The OAuth client the upload sign-in already uses: client_secret.json, or the saved upload credentials."""
    p = os.path.join(HOME, "client_secret.json")
    if os.path.exists(p):
        return p
    with open(os.path.join(HOME, "youtube_oauth.json"), encoding="utf-8") as f:
        c = json.load(f)
    tmp = os.path.join(HOME, "client_for_analytics.json")
    with open(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as f:
        json.dump({"installed": {"client_id": c["client_id"], "client_secret": c["client_secret"]}}, f)
    return tmp


def login(want=None):
    old = ytupload.SCOPES
    ytupload.SCOPES = SCOPES                     # the same browser flow, read-only scopes
    try:
        creds = ytupload.authorize(client(), want)
    finally:
        ytupload.SCOPES = old
    with open(os.open(TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as f:
        json.dump(creds, f)
    print("\nSigned in for analytics (read-only), channel %s. Saved to %s" % (creds["channel_id"], TOKEN_FILE))


def session():
    raw = os.environ.get(ENV)
    if not raw:
        with open(TOKEN_FILE, encoding="utf-8") as f:
            raw = f.read()
    return ytupload.YouTube(raw)


def report(yt, **params):
    """One Analytics report for the channel -> list of dict rows."""
    params.setdefault("ids", "channel==MINE")
    for attempt in range(5):                     # a dropped connection or a 5xx is tried again, a refusal is not
        try:
            r = requests.get(REPORTS, params=params, headers={"Authorization": "Bearer " + yt.auth()}, timeout=60)
            if r.status_code < 500 or attempt == 4:
                break
        except requests.exceptions.ConnectionError:
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    if r.status_code != 200:
        raise RuntimeError("YouTube Analytics said %s: %s" % (r.status_code, r.text[:400]))
    d = r.json()
    cols = [h["name"] for h in d.get("columnHeaders") or []]
    return [dict(zip(cols, row)) for row in d.get("rows") or []]


def check():
    end = datetime.date.today()
    rows = report(session(), startDate=str(end - datetime.timedelta(days=28)), endDate=str(end),
                  metrics="views,estimatedMinutesWatched,subscribersGained,averageViewDuration")
    print("last 28 days:", rows[0] if rows else "no rows")


# ---- the pull: everything /hall-of-fame shows, into _db/youtube_analytics.json (python -m factory analytics-pull) ----
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "_db", "youtube_analytics.json")
SINCE = "2020-01-01"                    # before the channel's first video
VIDEO_METRICS = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained"
DATA_API = "https://www.googleapis.com/youtube/v3"


def per_video(yt, start, end, ids, metrics=VIDEO_METRICS):
    """The numbers of the given videos for the period. A plain "top videos" report stops at 200 and cannot page, so
    the videos are asked for by id, 200 at a time."""
    rows = []
    for i in range(0, len(ids), 200):
        rows += report(yt, startDate=start, endDate=end, dimensions="video", metrics=metrics, sort="-views", maxResults=200,
                       filters="video==" + ",".join(ids[i:i + 200]))
    rows.sort(key=lambda r: -r.get("views", 0))
    return rows


def video_details(yt, ids):
    """Title, publish date and length per video id (YouTube Data API, 1 unit per 50 videos)."""
    out = {}
    for i in range(0, len(ids), 50):
        r = requests.get(DATA_API + "/videos", params={"part": "snippet,contentDetails,status", "id": ",".join(ids[i:i + 50]), "maxResults": 50},
                         headers={"Authorization": "Bearer " + yt.auth()}, timeout=60)
        if r.status_code != 200:
            raise RuntimeError("YouTube said %s: %s" % (r.status_code, r.text[:300]))
        for it in r.json().get("items") or []:
            out[it["id"]] = {"title": it["snippet"]["title"], "published": it["snippet"]["publishedAt"][:10],
                             "duration": it["contentDetails"].get("duration") or "",
                             "public": (it.get("status") or {}).get("privacyStatus") == "public"}
    return out


def pull(out=OUT):
    yt = session()
    today = datetime.date.today()
    end = str(today)
    # the month dimension wants both dates on the 1st: the 1st of the last whole month covers that month
    month_end = str((today.replace(day=1) - datetime.timedelta(days=1)).replace(day=1))
    data = {"updated": end, "since": SINCE}
    data["totals"] = (report(yt, startDate=SINCE, endDate=end,
                             metrics="views,estimatedMinutesWatched,averageViewDuration,likes,comments,shares,subscribersGained,subscribersLost") or [{}])[0]
    data["last28"] = (report(yt, startDate=str(today - datetime.timedelta(days=28)), endDate=end,
                             metrics="views,estimatedMinutesWatched,subscribersGained,likes") or [{}])[0]
    r = requests.get(DATA_API + "/channels", params={"part": "statistics", "mine": "true"}, headers={"Authorization": "Bearer " + yt.auth()}, timeout=60)
    st = ((r.json().get("items") or [{}])[0].get("statistics") or {}) if r.status_code == 200 else {}
    data["channel"] = {"subscribers": int(st.get("subscriberCount") or 0), "videos": int(st.get("videoCount") or 0)}
    data["months"] = report(yt, startDate=SINCE, endDate=month_end, dimensions="month",
                            metrics="views,estimatedMinutesWatched,subscribersGained,subscribersLost", sort="month")
    data["countries"] = report(yt, startDate=SINCE, endDate=end, dimensions="country", metrics="views,estimatedMinutesWatched",
                               sort="-views", maxResults=250)
    data["devices"] = report(yt, startDate=SINCE, endDate=end, dimensions="deviceType", metrics="views,estimatedMinutesWatched", sort="-views")
    data["sources"] = report(yt, startDate=SINCE, endDate=end, dimensions="insightTrafficSourceType", metrics="views,estimatedMinutesWatched", sort="-views")
    # public videos only: unlisted, private and scheduled uploads (talks not released yet) never reach the file
    details = video_details(yt, [vid for _, vid, _ in yt.playlist_items(yt.uploads_id())])
    ids = [vid for vid, d in details.items() if d.pop("public")]
    videos = per_video(yt, SINCE, end, ids)
    recent = {r["video"]: r for r in per_video(yt, str(today - datetime.timedelta(days=28)), end, ids, metrics="views,estimatedMinutesWatched")}
    seen = {v["video"] for v in videos}
    videos += [{"video": vid, "views": 0} for vid in ids if vid not in seen]      # public, no views yet
    for v in videos:
        v.update(details.get(v["video"]) or {})
        v["views28"] = (recent.get(v["video"]) or {}).get("views", 0)
    data["videos"] = videos
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    print("YouTube analytics: %d videos, %d months, %d countries -> %s" % (len(videos), len(data["months"]), len(data["countries"]), out))
