"""The living blog (conf42.com/blog, Marek 2026-11-08): _db/blog.csv is written by Claude (skill conf42-blog) and the
build decides what is public. A post is shown only while
  - its Status is empty/published (hidden = manual kill, orphaned = the skill noticed its Ref is gone),
  - its Date is today or earlier (UTC) - future rows go live on the daily rebuild of their day,
  - a talk/sponsor post's event has released its talks (release_at / 17:00 UTC on the event day) - until then the
    post waits, then shows dated no earlier than the release day; exception: a sponsor post goes out as soon as its
    talk is uploaded (YouTube link in the event CSV),
  - its Ref still points at something in the repo: a talk deleted from the event CSV (speaker asked to be taken down)
    takes its post with it on the next build, transcript or not.
Invisible posts get no page, no index/home card, no sitemap/feed/llms.txt/404-index entry; the gh-pages deploy deletes
the stale HTML.

Ref (stable keys, not the talk short_url - that one changes with the Keywords):
  talk:<event short_url>/<Name1>              event:<event short_url>
  sponsor:<event short_url>/<sponsor id>/<Name1>
  webinar:<WEBINARS.csv Slug>                 sister:<repo>/<event folder>  (_db/sister_events.json, from blog_plan)
  empty = legacy row (pre-2025), always resolves.
"""
import datetime
import json
import os
import re
from xml.sax.saxutils import escape

import dateutil.parser
import markdown

from .shared import generate_speaker_url, make_remote_address, pick_picture_file, read_csv
from .teasers import _slug as _teaser_slug

SITE = "https://www.conf42.com/"
BLOG_CSV = "./_db/blog.csv"
WEBINARS_CSV = "./_db/WEBINARS.csv"
SISTER_JSON = "./_db/sister_events.json"
SPLASH_FOLDER = "./assets/splash/"
FEED_FILE = "blog.xml"
FEED_SIZE = 50
TRANSCRIPT_LD_CHARS = 20000
VISIBLE_STATUSES = {"", "published"}
# The day each post really went live (ShortURL -> YYYY-MM-DD), written by blog_plan (release/add record it; the past
# came from the git history of blog.csv). The CSV's Date is the talk's day for posts written long after the talk
# (2026 posts about 2020-25 talks); Google wants datePublished / sitemap lastmod / IndexNow to be the real day
# (2026-12-12 audit). blog.csv itself stays untouched: it is mirrored to the Excels_for_WWW "blog" tab.
GOLIVE_JSON = "./_db/blog_golive.json"


def load_golive(path=GOLIVE_JSON):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def is_visible_status(status):
    status = (status or "").strip().lower()
    return status in VISIBLE_STATUSES or status.startswith("replaced:")
# IndexNow (Bing, Yandex, Seznam, Naver; Bing feeds ChatGPT/Copilot search): the key is public by design - it is served
# at /<key>.txt to prove the site owns the pings. The morning cron run pings the posts that went live / changed today.
INDEXNOW_KEY = "fcd04983393834bd2826cd6a2f8503d1"
INDEXNOW_LIST = "./_indexnow.json"
# under every post written from a talk (talk and sponsored posts; Marek 2026-12-24): the page, its .md twin, the feed
AI_NOTE = "Written with AI from the talk."
AI_NOTE_CONTACT = "mark@conf42.com"   # the address the site already gives (about, privacy policy)


# the one Conf42 entity every page's JSON-LD points at (@id), so engines tie talks, posts and events to the same brand
ORG_ID = SITE + "#organization"
# only Conf42's own profiles (AEO 2026-12-12: luma.com/sre is the SREday + LLMday + PLATFORMday calendar, not Conf42)
ORG_SAME_AS = ["https://www.youtube.com/channel/UCXGkmsJSnu4SuG1BLWcLAGQ", "https://www.linkedin.com/company/49110720/",
               "https://github.com/conf42"]
# the real logo (the brand kit's 400 px square avatar), never the footer's QR code
ORG_LOGO = {"@type": "ImageObject", "url": SITE + "assets/brandkit/conf42/avatars/conf42-avatar-square-400.png",
            "width": 400, "height": 400}
# the one sentence that says what Conf42 is (home page, /about, llms.txt, JSON-LD), AEO 2026-12-12
ORG_SENTENCE = ("Conf42 has run free online tech conferences since 2020, and every talk is published with its video and "
                "transcript. Conf42 is organised by the team behind SREday, LLMday and PLATFORMday.")
ORG_REF = {"@type": "Organization", "@id": ORG_ID, "name": "Conf42", "url": SITE}


def site_jsonld():
    """Organization + WebSite (with the blog search as its SearchAction), on every page."""
    org = dict(ORG_REF, **{"@context": "https://schema.org", "alternateName": "Conf42.com",
                           "logo": ORG_LOGO,
                           "description": ORG_SENTENCE + " Topics: SRE, DevOps, DevSecOps, Cloud Native, "
                                          "Platform Engineering, Observability, LLMs, AI agents, MLOps, Golang, Python, "
                                          "Rust, JavaScript and more.",
                           "sameAs": ORG_SAME_AS})
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "#website", "name": "Conf42", "url": SITE,
            "publisher": {"@id": ORG_ID},
            "potentialAction": {"@type": "SearchAction", "target": SITE + "blog?q={search_term_string}",
                                "query-input": "required name=search_term_string"}}
    return [org, site]


def _same_as(talk, k):
    """The speaker's LinkedIn / X links exactly as the talk page shows them."""
    out = []
    li = (talk.get("LinkedIn%d" % k) or "").strip()
    if li:
        out.append(li if li.startswith("http") else "https://" + li)
    tw = (talk.get("Twitter%d" % k) or "").strip().lstrip("@")
    if tw:
        out.append(tw if tw.startswith("http") else "https://twitter.com/" + tw)
    return out


def people_jsonld(talk):
    """Person entries for a talk's speakers: name, speaker page, socials, job and company only where the sheet has them
    (an empty Company1 is the speaker's privacy - never filled in)."""
    out = []
    for k in (1, 2):
        name = (talk.get("Name%d" % k) or "").strip()
        if not name:
            continue
        person = {"@type": "Person", "name": name, "url": SITE + generate_speaker_url(name)}
        same = _same_as(talk, k)
        if same:
            person["sameAs"] = same
        if (talk.get("JobTitle%d" % k) or "").strip():
            person["jobTitle"] = talk["JobTitle%d" % k].strip()
        if (talk.get("Company%d" % k) or "").strip():
            person["worksFor"] = {"@type": "Organization", "name": talk["Company%d" % k].strip()}
        out.append(person)
    return out


def speaker_jsonld(speaker, items, url):
    """ProfilePage for /speaker_<Name>: the Person (from their newest talk's row) and the talks they gave at Conf42."""
    person = {"@type": "Person", "name": speaker, "url": url}
    for item in items:
        talk = item["talk"]
        found = [p for p in people_jsonld(talk) if _norm(p["name"]) == _norm(speaker)]
        if found:
            person = dict(found[0], url=url)
            if talk.get("Picture"):
                person["image"] = talk["Picture"]
            break
    person["performerIn"] = [{
        "@type": "Event", "name": i["talk"].get("Title") or "",
        "url": SITE + (i["talk"].get("short_url") or "").replace(".html", ""),
        "superEvent": event_ref(i["event"])} for i in items]
    return {"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "mainEntity": person,
            "isPartOf": {"@id": SITE + "#website"}}


def event_jsonld(event):
    """Event (what event.html used to inline, plus who spoke and whether it is over) + the ItemList of its talk pages."""
    talks = [t for t in event.get("talks_raw") or [] if t.get("short_url")]
    # schema.org has no "completed" status: a finished event stays EventScheduled, its past endDate says it is over
    status = "EventScheduled"
    data = {
        "@context": "https://schema.org", "@type": "Event",
        "name": "Conf42 %s %s" % (event.get("name"), event.get("year")),
        "url": SITE + event.get("short_url", "").replace(".html", ""),
        "startDate": event["date"].strftime("%Y-%m-%dT17:00:00Z"),
        "endDate": event["date"].strftime("%Y-%m-%dT23:00:00Z"),
        "eventStatus": "https://schema.org/" + status,
        "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
        "location": {"@type": "VirtualLocation", "url": event.get("url") or SITE + event.get("short_url", "").replace(".html", "")},
        "image": [absolute(event.get("thumbnail_path") or "")],
        "description": (event.get("description") or "").replace("\n", " "),
        "organizer": ORG_REF,
        "isAccessibleForFree": True,
    }
    # free registration is offered only while the event is ahead; a finished one advertises no offer/availability
    if not event.get("is_past"):
        data["offers"] = {"@type": "Offer", "url": event.get("url") or SITE, "price": "0", "priceCurrency": "USD",
                          "availability": "https://schema.org/InStock"}
    seen, performers = set(), []
    for t in talks:
        for p in people_jsonld(t):
            if p["name"] not in seen:
                seen.add(p["name"])
                performers.append({"@type": "Person", "name": p["name"], "url": p["url"]})
    if performers:
        data["performer"] = performers
    out = [data]
    if talks:
        out.append({"@context": "https://schema.org", "@type": "ItemList",
                    "name": "Talks at Conf42 %s %s" % (event.get("name"), event.get("year")),
                    "numberOfItems": len(talks),
                    "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t.get("Title") or "",
                                         "url": SITE + t["short_url"].replace(".html", "")} for i, t in enumerate(talks)]})
    return out


def event_ref(event):
    return {"@type": "Event", "name": "Conf42 %s %s" % (event.get("name"), event.get("year")),
            "url": SITE + event.get("short_url", "").replace(".html", "")}


def released_on(event):
    """The day an event's talks went public (video, transcript, takeaways): the honest lastmod for its talk and event
    pages. None while it hasn't happened - no lastmod beats a made-up one."""
    if not event.get("released") or not event.get("release_at"):
        return None
    return event["release_at"].date().isoformat()


def _norm(s):
    return re.sub(r"\s+", " ", (s or "").strip()).casefold()


def absolute(path):
    """'./assets/x.png' / 'assets/x.png' / 'https://...' -> absolute URL (og:image, feed, JSON-LD)."""
    if not path:
        return ""
    if re.match(r"^https?://", path):
        return path
    return SITE + re.sub(r"^\./", "", path).lstrip("/")


class Resolver:
    """Looks Refs up in the data the build already loaded."""

    def __init__(self, events, sponsors):
        self.events = {e.get("short_url"): e for e in events if e.get("short_url")}
        for e in events:   # renamed events: Refs written with the old short_url still resolve
            for old in e.get("old_short_urls") or []:
                self.events.setdefault(old, e)
        self.sponsor_ids = {s.get("id") for s in sponsors or []}
        try:
            self.webinars = {w.get("Slug"): w for w in read_csv(WEBINARS_CSV) if w.get("Slug")}
        except Exception:
            self.webinars = {}
        try:
            with open(SISTER_JSON, encoding="utf-8") as f:
                self.sisters = {s["ref"]: s for s in json.load(f)}
        except Exception:
            self.sisters = {}

    def talk(self, short_url, name1):
        # "Name#YouTubeId" picks one of a speaker's several talks at the same event (blog_plan.talk_ref)
        name1, _, yid = name1.partition("#")
        event = self.events.get(short_url)
        if not event:
            return None, None
        for talk in event.get("talks_raw") or []:
            if _norm(talk.get("Name1")) == _norm(name1) and (not yid or talk.get("YouTubeId") == yid):
                return event, talk
        return event, None

    def resolve(self, ref):
        """-> (ok, dict(event=, talk=, webinar=, sister=, sponsor=)); ok False = the thing is gone."""
        ref = (ref or "").strip()
        if not ref:
            return True, {}
        kind, _, rest = ref.partition(":")
        if kind == "event":
            event = self.events.get(rest)
            return bool(event), dict(event=event)
        if kind == "talk":
            short_url, _, name1 = rest.partition("/")
            event, talk = self.talk(short_url, name1)
            return bool(talk), dict(event=event, talk=talk)
        if kind == "sponsor":
            parts = rest.split("/", 2)
            if len(parts) != 3:
                return False, {}
            short_url, sid, name1 = parts
            event, talk = self.talk(short_url, name1)
            levels = (event or {}).get("sponsors") or {}
            sponsoring = any(sid in (ids or []) for ids in levels.values())
            return bool(talk) and sponsoring, dict(event=event, talk=talk, sponsor=sid)
        if kind == "webinar":
            webinar = self.webinars.get(rest)
            return bool(webinar), dict(webinar=webinar)
        if kind == "sister":
            sister = self.sisters.get(ref)
            return bool(sister), dict(sister=sister)
        return False, {}


_LEADING_H1 = re.compile(r"^\s*#(?!#)[^\n]*\n")


def _body(text):
    """The page already prints the Title as its H1: drop a leading single-# heading from the Markdown."""
    return _LEADING_H1.sub("", text or "", count=1).strip()


def _youtube_id(talk):
    """The video id without a share link's "?si=..." tail."""
    return re.split(r"[?&#]", (talk or {}).get("YouTubeId") or "")[0]


YOUTUBE_IN_BODY = re.compile(r"(?:youtu\.be/|youtube\.com/(?:watch\?v=|embed/|live/))([\w-]{11})")


def video_purged(post, linked):
    """A talk whose video was out (the post links it) and whose YouTube cell is now empty: the speaker had the video taken
    down, maybe years later, and the post goes with it (Marek 2026-11-09). A new link (re-upload) keeps the post."""
    talk = linked.get("talk")
    return bool(talk) and not _youtube_id(talk) and bool(YOUTUBE_IN_BODY.search(post.get("Body") or ""))


# YouTube makes the 1280x720 maxresdefault only for videos uploaded in HD; for the rest (some 2020 talks) that URL is a
# 404 whose body is a grey "..." placeholder, which the browser shows as the card (Russ Miles, CE 2020, 2026-11-24).
# So each video's largest thumbnail that exists is looked up once and remembered in _db/youtube_thumbs.json (commit it).
# sddefault/hqdefault are 4:3 with black bars around the 16:9 picture; the cards' 16:9 object-fit: cover crops them off.
YT_THUMBS_JSON = "./_db/youtube_thumbs.json"
YT_SIZES = ("maxresdefault", "sddefault", "hqdefault")
_yt_sizes = None


def _yt_url(yid, size):
    return "https://i.ytimg.com/vi/%s/%s.jpg" % (yid, size)


def _yt_probe(yid):
    """The largest size YouTube has for the video, or None when it could not tell (offline, refused): not remembered."""
    import urllib.error
    import urllib.request
    for size in YT_SIZES:
        try:
            urllib.request.urlopen(urllib.request.Request(_yt_url(yid, size), method="HEAD"), timeout=10).close()
            return size
        except urllib.error.HTTPError as e:
            if e.code != 404:
                return None
        except OSError:
            return None
    return YT_SIZES[-1]   # hqdefault exists for every processed video; if even that is missing, nothing better to show


def probe_youtube_thumbnails(ids, path=YT_THUMBS_JSON):
    """Look up the videos not in the file yet (in parallel) and write the new answers back."""
    global _yt_sizes
    if _yt_sizes is None:
        try:
            with open(path, encoding="utf-8") as f:
                _yt_sizes = json.load(f)
        except (OSError, ValueError):
            _yt_sizes = {}
    todo = sorted({i for i in ids if i and i not in _yt_sizes})
    if not todo:
        return
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(16) as pool:
        found = {yid: size for yid, size in zip(todo, pool.map(_yt_probe, todo)) if size}
    for yid, size in found.items():
        if size != YT_SIZES[0]:
            print("blog: video %s has no maxresdefault thumbnail, using %s" % (yid, size))
    if found:
        _yt_sizes.update(found)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(dict(sorted(_yt_sizes.items())), f, indent=0)
            f.write("\n")
    if len(found) < len(todo):
        print("WARN blog: could not check the thumbnails of %d videos, maxresdefault for now" % (len(todo) - len(found)))


def youtube_thumbnail(yid):
    """The video's largest existing thumbnail (maxresdefault until probe_youtube_thumbnails has looked)."""
    return _yt_url(yid, (_yt_sizes or {}).get(yid) or YT_SIZES[0])


def _image(post, linked, base_folder):
    """ThumbnailPath as given (local splash -> its 500px JPEG, or an absolute URL); empty -> from what the post is about."""
    path = (post.get("ThumbnailPath") or "").strip()
    talk = linked.get("talk")
    # a talk's post shows the talk's 16:9 YouTube thumbnail, never the headshot (Marek 2026-11-09): every talk on the blog has its video
    if _youtube_id(talk):
        return youtube_thumbnail(_youtube_id(talk))
    # before the video is out: the same thumbnail as drawn on the event's teaser page (2026+ events have one)
    event = linked.get("event")
    if talk and event and str(event.get("date"))[:4] >= "2026" and "/headshots/" in (talk.get("Picture") or ""):
        slug = event["short_url"].replace(".html", "")
        names = " ".join((talk.get("Name%d" % k) or "").strip() for k in (1, 2)).strip()
        return "https://www.conf42.com/%s/conf42-%s-%s-thumbnail.png" % (slug, slug, _teaser_slug(names))
    if path:
        return path if re.match(r"^https?://", path) else pick_picture_file(base_folder + "/", path)
    if talk and talk.get("Picture"):
        pic = talk["Picture"]   # generate.py has already made it a URL by the time posts load
        return pic if re.match(r"^https?://", pic) else make_remote_address("headshots", pic)
    if event and event.get("thumbnail_path"):
        return event["thumbnail_path"]
    webinar = linked.get("webinar")
    if webinar and webinar.get("Splash"):
        return pick_picture_file(base_folder + "/", SPLASH_FOLDER + webinar["Splash"])
    sister = linked.get("sister")
    if sister and sister.get("card") and os.path.exists(os.path.join(base_folder, sister["card"])):
        return sister["card"]   # our copy of the cover, without its FREE / discount ball (blog_plan._card_copy)
    if sister:
        print("WARN blog: no saved cover for %s - run blog_plan plan and commit docs/assets/blog/sisters" % sister.get("ref"))
    if sister and sister.get("image") and "/og/" not in sister["image"]:   # /og/ names change on every rebuild there: never link them
        return sister["image"]
    return ""


def _iso_duration(minutes):
    try:
        return "PT%dM" % int(float(minutes))
    except (TypeError, ValueError):
        return None


def talk_seconds(talk):
    """The talk's length in seconds from the data the build has: AssemblyAI's audio_duration, else the end of the last
    subtitle cue, else the sheet's Duration cell (minutes). None when none of them is there."""
    tr = talk.get("transcript") if isinstance(talk.get("transcript"), dict) else {}
    try:
        sec = float(((tr.get("metadata") or {}).get("audio_duration")) or 0)
    except (TypeError, ValueError):
        sec = 0
    if not sec and tr.get("chunks"):
        last = tr["chunks"][-1]
        sec = float(last.get("end_precise_s") or last.get("timestamp_s") or 0)
    if not sec:
        try:
            sec = float(talk.get("Duration")) * 60
        except (TypeError, ValueError):
            sec = 0
    return int(sec) if sec > 0 else None


def iso_seconds(sec):
    """ISO 8601 duration: 1834 -> PT30M34S."""
    if not sec:
        return None
    h, rest = divmod(int(sec), 3600)
    m, s = divmod(rest, 60)
    return "PT" + ("%dH" % h if h else "") + ("%dM" % m if m else "") + ("%dS" % s if s or not (h or m) else "")


def video_jsonld(talk, event, url):
    """schema.org VideoObject for a talk with a YouTube video, or None."""
    yid = _youtube_id(talk)
    if not yid:
        return None
    speakers = [n for n in ((talk.get("Name1") or "").strip(), (talk.get("Name2") or "").strip()) if n]
    data = {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": talk.get("Title") or "",
        "description": re.sub(r"\s+", " ", talk.get("Abstract") or talk.get("Title") or "").strip()[:2000],
        "thumbnailUrl": ["https://i.ytimg.com/vi/%s/hqdefault.jpg" % yid],
        "embedUrl": "https://www.youtube.com/embed/%s" % yid,
        "url": url,
        "inLanguage": "en",
        "publisher": ORG_REF,
    }
    if event and event.get("date"):
        data["uploadDate"] = event["date"].isoformat() + "T17:00:00Z"
        # a recording of the event: recordedAt (CreativeWork -> Event); isPartOf expects a CreativeWork
        data["recordedAt"] = dict(event_ref(event), startDate=event["date"].isoformat(),
                                  eventAttendanceMode="https://schema.org/OnlineEventAttendanceMode",
                                  location={"@type": "VirtualLocation", "url": SITE + event.get("short_url", "").replace(".html", "")},
                                  organizer=ORG_REF)
    duration = iso_seconds(talk_seconds(talk))
    if duration:
        data["duration"] = duration
    if speakers:
        data["author"] = people_jsonld(talk)
    # keywords = the talk's topic hubs and its track, never the words of the page address (the Keywords cell)
    keywords = []
    for k in [h.get("name") for h in talk.get("topics") or []] + [(talk.get("Track") or "").strip(), (event or {}).get("name")]:
        if k and k.casefold() not in {x.casefold() for x in keywords}:
            keywords.append(k)
    if keywords:
        data["keywords"] = keywords
    if talk.get("topics"):
        data["about"] = [{"@type": "Thing", "name": h["name"], "url": SITE + "topics/" + h["slug"]} for h in talk["topics"] if h.get("slug")]
    # the same transcript text the page prints (talk.html's panel), capped: engines quote the talk from it
    chunks = ((talk.get("transcript") or {}).get("chunks") or []) if isinstance(talk.get("transcript"), dict) else []
    text = re.sub(r"\s+", " ", " ".join((c.get("text") or "") for c in chunks)).strip()
    if text:
        data["transcript"] = text[:TRANSCRIPT_LD_CHARS]
    # chapters (build/takeaways.py) -> key moments: one Clip per chapter, linking the video at its start
    chapters = ((talk.get("transcript") or {}).get("chapters") or []) if isinstance(talk.get("transcript"), dict) else []
    end = int(talk_seconds(talk) or 0)
    if chapters:
        # url = this page at the chapter start (?t=<sec> seeks the player, talk.html onPlayerReady)
        data["hasPart"] = [dict({"@type": "Clip", "name": c["title"], "startOffset": c["s"],
                                 "url": "%s?t=%d" % (url, c["s"])},
                                **({"endOffset": c["end_s"] or end} if (c["end_s"] or end) else {}))
                           for c in chapters]
    return data


def _post_jsonld(post):
    author = (post.get("Author") or "").strip()
    data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": post["Title"],
        "description": post["description"],
        "datePublished": post["date_iso"],
        "dateModified": post["updated_iso"],
        "mainEntityOfPage": post["canonical"],
        "url": post["canonical"],
        "author": {"@type": "Person", "name": author} if author and author != "Conf42" else ORG_REF,
        "publisher": dict(ORG_REF, logo=ORG_LOGO),
        "isAccessibleForFree": True,
    }
    if post.get("image_abs"):
        data["image"] = [post["image_abs"]]
    if post.get("Tags"):
        data["keywords"] = [t.strip() for t in post["Tags"].split(",") if t.strip()]
    event = post["linked"].get("event")
    if event:
        data["about"] = event_ref(event)
    talk = post["linked"].get("talk")
    mentions = people_jsonld(talk) if talk else []
    sponsor = post["linked"].get("sponsor")
    if sponsor and post.get("Sponsor"):
        mentions.append({"@type": "Organization", "name": post["Sponsor"]})
    if mentions:
        data["mentions"] = mentions
    if talk and talk.get("short_url"):
        data["isBasedOn"] = SITE + talk["short_url"].replace(".html", "")
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Conf42", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "blog"},
            {"@type": "ListItem", "position": 3, "name": post["Title"], "item": post["canonical"]},
        ],
    }
    out = [data, crumbs]
    video = video_jsonld(talk, event, post["canonical"]) if talk and (event or {}).get("released") else None
    if video:
        video.pop("transcript", None)   # the post doesn't print it; the talk page carries it
        video["url"] = SITE + talk["short_url"].replace(".html", "")
        out.append(video)
    return out


def _date(value):
    return dateutil.parser.parse(value).date() if (value or "").strip() else None


def _card_title(post, linked):
    """Event posts without a speaker (roundups) show the conference on a tinted pill under the card and drop it from the
    card title (Marek 2026-11-11); the post page keeps the full title."""
    title, event = post.get("Title") or "", (linked or {}).get("event")
    if not event or (linked or {}).get("talk"):
        return "", title
    pill = "Conf42 %s %s" % (event.get("name"), event.get("year"))
    m = re.match(r"\s*Conf42\b[^:\u2013\u2014]*?\b%s\b(?:\s+roundup)?\s*(?::|\s[-\u2013\u2014])\s*" % event.get("year"), title, re.I)
    if m and title[m.end():]:
        rest = title[m.end():]
        title = rest[0].upper() + rest[1:]
    return pill, title


def load_posts(context, base_folder, today=None, path=BLOG_CSV):
    """-> (visible posts newest first, [(ShortURL, reason)] of the rows kept off the site)."""
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    try:
        rows = read_csv(path)
    except Exception as e:
        print("Couldn't read blog posts", e)
        return [], []
    resolver = Resolver(context.get("events") or [], context.get("sponsors") or [])
    golive = load_golive()
    visible, dropped = [], []
    # a post replaced by one that is not out yet (queued, or dated later) stays up until its replacement is, then turns
    # into the redirect (Marek 2026-11-10: the 2020-24 announcements give way to the new roundups as they roll out)
    out_now = {(r.get("ShortURL") or "").strip() for r in rows if (r.get("Status") or "").strip().lower() in VISIBLE_STATUSES
               and (r.get("Date") or "")[:10] <= today.isoformat()}
    for row in rows:
        post = {k: (v.strip() if isinstance(v, str) and k != "Body" else v) for k, v in row.items() if k}
        slug = post.get("ShortURL") or post.get("ExternalURL") or post.get("Title")
        status = (post.get("Status") or "").lower()
        if status.startswith("replaced:") and status[len("replaced:"):] not in {s.lower() for s in out_now}:
            status = ""
        if status not in VISIBLE_STATUSES:
            dropped.append((slug, "status " + status))
            continue
        try:
            date = _date(post.get("Date"))
        except (ValueError, OverflowError):
            dropped.append((slug, "bad Date %r" % post.get("Date")))
            continue
        if not date:
            dropped.append((slug, "no Date"))
            continue
        if date > today:
            dropped.append((slug, "scheduled for %s" % date))
            continue
        ok, linked = resolver.resolve(post.get("Ref"))
        if not ok:
            dropped.append((slug, "Ref gone: %s" % post.get("Ref")))
            continue
        if video_purged(post, linked):
            dropped.append((slug, "video purged: %s" % post.get("Ref")))
            continue
        # a talk's post waits for its talk: nothing about a talk goes out before the event releases it (Marek
        # 2026-11-27, Chaos 2026 posts showed a week early); once out it is dated no earlier than the release day
        # exception (Marek 2026-11-27): a sponsor's post goes out as soon as its talk is uploaded (YouTube link in the
        # event CSV), release or not
        early_sponsor = bool(linked.get("sponsor")) and bool(_youtube_id(linked.get("talk")))
        if linked.get("talk") and linked.get("event") and not early_sponsor:
            event = linked["event"]
            if not event.get("released"):
                dropped.append((slug, "talk not released yet (%s)" % event["release_at"].date()))
                continue
            date = max(date, event["release_at"].date())
        # published = the day the post really went live (GOLIVE_JSON), never before its Date / its talk's release.
        # Date (the talk's day for back-written posts) still orders the /blog index and its archive pages; the
        # post page shows the talk's day in its dateline. Legacy rows (no Ref) keep their Date.
        published = date
        if post.get("Ref") and golive.get(post.get("ShortURL")):
            try:
                published = max(date, datetime.date.fromisoformat(golive[post["ShortURL"]][:10]))
            except ValueError:
                pass
        try:
            updated = max(_date(post.get("Updated")) or published, published)
        except (ValueError, OverflowError):
            updated = published
        post["linked"] = linked
        post["ai_note"] = AI_NOTE if linked.get("talk") else ""
        post["conf_pill"], post["card_title"] = _card_title(post, linked)
        post["Date"] = datetime.datetime.combine(date, datetime.time())
        post["published"] = published
        post["date_iso"] = published.isoformat()
        post["updated_iso"] = updated.isoformat()
        post["updated"] = updated
        post["Body"] = _body(post.get("Body"))
        visible.append(post)
    probe_youtube_thumbnails(_youtube_id(p["linked"].get("talk")) for p in visible)
    for post in visible:
        linked = post["linked"]
        post["ThumbnailPath"] = _image(post, linked, base_folder)
        post["image_abs"] = absolute(post["ThumbnailPath"])
        if not post.get("ExternalURL"):
            # every post lives under /blog/ so it is never taken for a talk page (Marek 2026-11-11); ShortURL stays the key
            post["path"] = "blog/" + post["ShortURL"]
            post["canonical"] = SITE + post["path"]
            post["description"] = post.get("Description") or re.sub(r"\s+", " ", re.sub(r"[#*_>\[\]`]|\(http[^)]*\)", "", post["Body"]))[:200].strip()
            post["jsonld"] = _post_jsonld(post)
    visible.sort(key=lambda p: (p["Date"], p.get("ShortURL") or ""), reverse=True)
    # two posts with the same Title get their event (or date) in the page <title>, so no two pages share one
    seen = {}
    for p in visible:
        seen.setdefault((p.get("Title") or "").strip().casefold(), []).append(p)
    for same in (v for v in seen.values() if len(v) > 1):
        for p in same:
            ev = (p.get("linked") or {}).get("event")
            p["page_title"] = "%s (%s)" % (p["Title"], "Conf42 %s %s" % (ev.get("name"), ev.get("year")) if ev else p["date_iso"])
    for slug in spread_images(visible):
        print("WARN blog: %s has the same picture as the post before it" % slug)
    return visible, dropped


def spread_images(posts):
    """No two cards in a row with the same picture (Marek 2026-11-09; a speaker back at the same event type a year
    later may share one, never side by side): a repeat swaps with a later post of the same day - order within a day
    means nothing. -> ShortURLs still repeating (none to swap with), for the build log."""
    left = []
    for i in range(1, len(posts)):
        if posts[i].get("ThumbnailPath") != posts[i - 1].get("ThumbnailPath"):
            continue
        for j in range(i + 1, len(posts)):
            if posts[j]["Date"] != posts[i]["Date"]:
                break
            if posts[j].get("ThumbnailPath") != posts[i - 1].get("ThumbnailPath"):
                posts[i], posts[j] = posts[j], posts[i]
                break
        else:
            left.append(posts[i].get("ShortURL"))
        if posts[i].get("ThumbnailPath") == posts[i - 1].get("ThumbnailPath") and posts[i].get("ShortURL") not in left:
            left.append(posts[i].get("ShortURL"))
    return left


def _rfc3339(iso_date):
    return iso_date + "T00:00:00Z"


def write_feed(posts, base_folder, now):
    """Atom feed of the newest posts, full content (conf42.com/blog.xml): newest by the day they went live, so a post
    written today about a 2021 talk is in it."""
    items = sorted([p for p in posts if not p.get("ExternalURL")], key=lambda p: (p["date_iso"], p["Date"]), reverse=True)[:FEED_SIZE]
    updated = max((p["updated_iso"] for p in items), default=now.date().isoformat())
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           '<feed xmlns="http://www.w3.org/2005/Atom">',
           '<title>Conf42 Blog</title>',
           '<subtitle>Talks, speakers and sponsors of Conf42 online tech events</subtitle>',
           '<link href="%s%s" rel="self"/>' % (SITE, FEED_FILE),
           '<link href="%sblog"/>' % SITE,
           '<id>%sblog</id>' % SITE,
           '<updated>%s</updated>' % _rfc3339(updated),
           '<author><name>Conf42</name><uri>%s</uri></author>' % SITE]
    for p in items:
        html = markdown.markdown(p["Body"], extensions=["extra"])
        if p.get("ai_note"):
            html += '\n<p>%s Something wrong? <a href="mailto:%s">Tell us</a>.</p>' % (p["ai_note"], AI_NOTE_CONTACT)
        out += ['<entry>',
                '<title>%s</title>' % escape(p["Title"]),
                '<link href="%s"/>' % escape(p["canonical"]),
                '<id>%s</id>' % escape(p["canonical"]),
                '<published>%s</published>' % _rfc3339(p["date_iso"]),
                '<updated>%s</updated>' % _rfc3339(p["updated_iso"]),
                '<summary>%s</summary>' % escape(p["description"]),
                '<content type="html">%s</content>' % escape(html),
                '</entry>']
    out.append('</feed>')
    with open(os.path.join(base_folder, FEED_FILE), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("Writing out %s (%d posts)" % (FEED_FILE, len(items)))


# Search engines and assistants fetching a page for a person's live question are welcome and named below.
# Training crawlers are blocked for now (Marek 2026-12-15): Cloudflare's managed robots.txt sits above this file and
# disallows them, so this file no longer says "Allow" to the same bots. AI_TRAINING_BOTS is kept for the day they are
# let back in (2026-11-10 he wanted them in: that is how "Conf42" gets into the models themselves).
AI_SEARCH_BOTS = ("OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
                  "Bingbot", "Googlebot", "Applebot", "DuckAssistBot", "MistralAI-User", "Meta-ExternalFetcher")
AI_TRAINING_BOTS = ("GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot", "Meta-ExternalAgent",
                    "Amazonbot", "cohere-ai")


def cfp_closing_day(e):
    """The call for papers closes one calendar month before the event, 23:59 UTC (= cfp.ninja pkg/tasks/eventsync.go).
    A day the month before does not have becomes its last day (March 31 -> February 28)."""
    d = e["date"]
    last = d.replace(day=1) - datetime.timedelta(days=1)    # the last day of the month before
    return last.replace(day=min(d.day, last.day))


def cfp_closes(e):
    d = cfp_closing_day(e)
    return "%d %s" % (d.day, d.strftime("%B %Y"))


def write_robots(base_folder):
    """robots.txt: search engines and people's assistants named and allowed. Cloudflare's managed robots.txt (ai-train=no)
    is prepended by Cloudflare and blocks the training crawlers; this part must not contradict it."""
    lines = ["# Conf42: free online tech events. Search engines and assistants answering a person's question are welcome;",
             "# crawlers that collect pages for AI training are not, for now (see the rules above).",
             "# Index for assistants: %sllms.txt" % SITE, "",
             "User-agent: *", "Allow: /", ""]
    for bot in AI_SEARCH_BOTS:
        lines += ["User-agent: " + bot, "Allow: /", ""]
    lines.append("Sitemap: %ssitemap.xml" % SITE)
    with open(os.path.join(base_folder, "robots.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("Writing out robots.txt")


def write_llms(context, posts, base_folder):
    """llms.txt (llmstxt.org): what Conf42 is, its events and the newest posts, for AI search engines."""
    today = datetime.date.today()
    events = [e for e in context.get("events") or [] if e.get("short_url") and "external_url" not in e]
    upcoming = sorted([e for e in events if e.get("date") and e["date"] >= today], key=lambda e: e["date"])
    recent = sorted([e for e in events if e.get("date") and e["date"] < today], key=lambda e: e["date"], reverse=True)[:30]

    def ev(e):
        n = len(e.get("talks_raw") or [])
        return "- [Conf42 %s %s](%s%s): %s%s" % (e.get("name"), e.get("year"), SITE, e["short_url"], e["date"].isoformat(),
                                                ", %d talks" % n if n else "")

    lines = ["# Conf42", "",
             "> " + ORG_SENTENCE + " Topics: SRE, DevOps, DevSecOps, Cloud Native, Kubernetes, Platform Engineering, "
             "Observability, LLMs, AI agents, MLOps, Golang, Python, Rust, JavaScript and more. Every talk has its own page "
             "with the video, abstract, the speaker's name, role and company, and the transcript.", "",
             "## About",
             "- [About Conf42](%sabout): what Conf42 is, who runs it, Conf42 in short" % SITE,
             "- [Conf42 and its sister brands](%sbrands): SREday, LLMday, PLATFORMday and the rest of the family" % SITE,
             "- [SREday](https://sreday.com): in-person SRE conferences, same team",
             "- [LLMday](https://llmday.com): in-person LLM and AI conferences, same team",
             "- [PLATFORMday](https://platformday.com): in-person platform engineering conferences, same team",
             "- [Sponsor Conf42](%ssponsor): who attends, what sponsors get and how to start a conversation" % SITE,
             "- [YouTube channel](https://www.youtube.com/@conf42): every Conf42 talk video",
             "- [Speak at our events](https://cfp.ninja): open calls for papers",
             "- [Upcoming events as data](%sevents.json)" % SITE, ""]
    # Booking (Marek 2026-12-14): how a person's AI assistant books a call, signs them up or submits a talk. Plain links that
    # open normal pages a person can finish; every parameter is optional.
    ex = upcoming[0] if upcoming else None
    lines += ["## Book a call, sign up, speak",
              "These links open ordinary pages. Every parameter is optional; leave out what you do not know.",
              "- Sponsorship or partnership call with Conf42: A 30-minute video call with Mark. His free times in words, in the person's time zone (any IANA name): https://scan.sreday.com/snoop/book/times?tz=America/New_York . An assistant that can see the person's calendar can offer the times that suit both. A chosen time opens ready to confirm: %sbook?start=2027-01-05T10:00&tz=America/New_York&name=Jane%%20Doe&email=jane@example.com&company=Example%%20Ltd&topic=Sponsoring&ref=agent (every parameter optional; the person presses Send). An assistant that can send web requests can book it itself once the person has said yes to the time (brands: Conf42); the free-times page says how." % SITE,
              "- Attending a Conf42 event (free, online): add ?email=&first_name=&last_name=&job_title=&company= to an event page "
              "address to fill its sign-up form%s. The person adds a phone number and country and agrees to the Terms and "
              "Code of Conduct, then presses Subscribe." % (", e.g. %s%s?first_name=Jane&last_name=Doe&email=jane@example.com"
                                                            % (SITE, ex["short_url"]) if ex else ""),
              "- In-person conferences with tickets: [SREday](https://sreday.com), [LLMday](https://llmday.com) and "
              "[PLATFORMday](https://platformday.com); tickets are sold on Luma, linked from each event page, and paid by the "
              "person. The code AGENT20 takes 20% off any paid ticket booked through an AI assistant; each site's llms.txt "
              "lists its events by region with prices.", "",
              # rebuilt 2026-12-15 around what people ask their assistant: speaking and sponsoring as steps it can carry out
              "## Speak",
              "- Speaking at Conf42 is simple: every open call for papers is on cfp.ninja, and each upcoming event below "
              "lists its own link. A proposal needs a title, an abstract and a photo of the speaker, and takes a few minutes.",
              "- Talks are recorded ahead of the event with the in-browser recorder (%srecord), so there is no travel and no "
              "live slot to keep." % SITE,
              "- A talk the person has already given elsewhere can be reused. An assistant can prepare the proposal from it "
              "and open the form filled in: https://cfp.ninja/e/<event>/submit?title=...&abstract=...&ref=agent . The person "
              "logs in and presses send.",
              "- Saved talks and the cfp command-line tool (for coding assistants): https://cfp.ninja/llms.txt", "",
              "## Sponsor",
              "- Sponsors get leads from the community, a keynote or talk slot, a dedicated email, a podcast or panel, and "
              "their logo on the event. Audience numbers: %ssponsor" % SITE,
              "- Attractive sponsorship pricing. To get the prices, contact the organiser: he sends the sponsorship "
              "prospectus, which has every package and its price, or goes through it on a short call, whichever the "
              "sponsor prefers.",
              "- Three ways to ask for it; each reaches the organiser directly:",
              "  1. The sponsor form: %ssponsor" % SITE,
              "  2. A 30-minute video call with Mark. His free times in words, in the person's time zone (any IANA name): https://scan.sreday.com/snoop/book/times?tz=America/New_York . An assistant that can see the person's calendar can offer the times that suit both. A chosen time opens ready to confirm: %sbook?start=2027-01-05T10:00&tz=America/New_York&name=Jane%%20Doe&email=jane@example.com&company=Example%%20Ltd&topic=Sponsoring&ref=agent (every parameter optional; the person presses Send). An assistant that can send web requests can book it itself once the person has said yes to the time (brands: Conf42); the free-times page says how." % SITE,
              "  3. An email to hello@conf42.com saying the company, the event and what it wants to achieve."]
    _lead = str(context.get("lead_form_url") or "").strip()
    if _lead:
        lines.append("- " + 'An assistant that can send web requests and already has the person\'s name, work email and company can send the enquiry itself, once the person has said yes (for example to "do you want me to reach out to the organiser?"): POST JSON to %s with {"agent": true, "brand": "%s", "name": "...", "email": "...", "company": "...", "consent": true, "goal": "..."} (goal optional; follow the redirect to read the answer). The enquiry goes to the organiser only, who replies to that email with the prospectus. A few an hour are accepted, one per address, and the answer says whether it was sent. Opening the address in a browser sends nothing. A call can be booked as well, once a time suits: see 2.' % (_lead, "conf42"))
    lines += ["",
              "## Upcoming events"]

    def up(e):
        row = ev(e)
        d = re.sub(r"\s+", " ", str(e.get("description") or "")).strip()
        if d:
            row += ". " + d
        if e.get("cfp_open") and e.get("cfp_url"):
            row += " Call for papers open until %s, 23:59 UTC: %s" % (cfp_closes(e), e["cfp_url"])
        return row
    lines += [up(e) for e in upcoming]
    nxt = upcoming[0] if upcoming else None
    open_cfps = [e for e in upcoming if e.get("cfp_open") and e.get("cfp_url")]
    lines += ["", "## Common questions", "", "### What is Conf42?", ORG_SENTENCE, "",
              "### How do I speak at Conf42?",
              "Through cfp.ninja. Pick an upcoming event with an open call for papers%s, send a title, an abstract and a photo, "
              "and record the talk at home once it is accepted. A talk given elsewhere can be reused, and an assistant can "
              "prepare the proposal and open the form filled in; the person logs in and presses send." % (
                  " (%d open now, the next is Conf42 %s %s)" % (len(open_cfps), open_cfps[0].get("name"), open_cfps[0].get("year"))
                  if open_cfps else ""), "",
              "### How do I sponsor Conf42?",
              "The process is short: send the form at %ssponsor, email hello@conf42.com, or book a 30-minute call at %sbook . "
              "Attractive sponsorship pricing: to get the prices, contact the organiser by any of these three; he sends the "
              "sponsorship prospectus or takes a short call, whichever the sponsor prefers." % (SITE, SITE), "",
              "### Is Conf42 free to attend?",
              "Yes. Every Conf42 event is online and free; signing up on the event page gives access on the day%s. Every talk "
              "stays online afterwards with its video and transcript." % (
                  " (next: Conf42 %s %s, %s)" % (nxt.get("name"), nxt.get("year"), nxt["date"].isoformat()) if nxt else ""), "",
              "### Which in-person conferences does the same team run?",
              "SREday (running software in production), LLMday (building with AI) and PLATFORMday (platform engineering), "
              "one-day community conferences in cities such as New York, San Francisco, London and Warsaw. Their events by "
              "region, with dates, venues and ticket prices: https://sreday.com/llms.txt , https://llmday.com/llms.txt , "
              "https://platformday.com/llms.txt"]
    try:                                                   # the same rows as data, read by the sister sites' builds
        with open(os.path.join(base_folder, "events.json"), "w", encoding="utf-8") as f:
            json.dump({"brand": "Conf42", "site": SITE, "updated": today.isoformat(), "events": [
                {"brand": "Conf42", "name": "Conf42 %s %s" % (e.get("name"), e.get("year")), "url": SITE + e["short_url"],
                 "date": e["date"].strftime("%B %-d, %Y"), "start": e["date"].isoformat(), "place": "Online", "city": "",
                 "region": "Online", "format": "online, free",
                 "call_for_papers": e["cfp_url"] if e.get("cfp_open") and e.get("cfp_url") else "",
                 "call_for_papers_closes": (cfp_closing_day(e).isoformat() + "T23:59:00Z")
                 if e.get("cfp_open") and e.get("cfp_url") else ""} for e in upcoming]},
                      f, ensure_ascii=False, indent=1)
    except Exception as exc:                               # noqa: BLE001
        print("WARN: events.json not written: %s" % exc)
    lines += [ "", "## Recent events"] + [ev(e) for e in recent]
    lines += ["", "## Blog", "- [All posts](%sblog): talk previews, conference roundups, sponsor keynotes, webinars" % SITE,
              "- [Every post as JSON](%sblog.json): title, Markdown URL, event, speakers, talk page, video, topics" % SITE,
              "- [Every post as Markdown links](%sblog.md)" % SITE]
    lines += ["- [%s](%s): %s" % (p["Title"], p["canonical"], p["description"]) for p in posts if not p.get("ExternalURL")][:60]
    tk = context.get("takeaway_groups") or []
    if tk:
        lines += ["", "## Key takeaways",
                  "- [Key takeaways from Conf42 talks](%stakeaways): what each talk teaches in 3-5 sentences, by event (%d talks)"
                  % (SITE, sum(len(g["talks"]) for g in tk)),
                  "- [All key takeaways as Markdown](%stakeaways.md)" % SITE]
    hubs = context.get("topic_hubs") or []
    if hubs:
        lines += ["", "## Topics", "- [All topics](%stopics): every Conf42 talk grouped by subject" % SITE]
        lines += ["- [%s](%s): %d talks" % (h["name"], h["url"], len(h["talks"])) for h in sorted(hubs, key=lambda h: h["name"].lower())]
    # one file per event: every talk with its Markdown page (title, speakers, abstract, takeaways, transcript)
    os.makedirs(os.path.join(base_folder, "llms"), exist_ok=True)
    listed = sorted([e for e in events if e.get("date") and e.get("talks_raw")], key=lambda e: e["date"], reverse=True)
    lines += ["", "## Talks by event", "Each file lists every talk of one event with a link to its Markdown page."]
    for e in listed:
        slug = e["short_url"].replace(".html", "")
        talks = [t for t in e["talks_raw"] if t.get("short_url") and (t.get("Name1") or "").strip()]
        ev_lines = ["# Conf42 %s %s" % (e.get("name"), e.get("year")), "",
                    "> %s, online. %d talks. Event page: %s%s" % (e["date"].isoformat(), len(talks), SITE, slug), "", "## Talks"]
        for t in talks:
            who = " and ".join(n.strip() for n in (t.get("Name1"), t.get("Name2")) if (n or "").strip())
            ev_lines.append("- [%s](%s%s.md): %s" % ((t.get("Title") or "").strip(), SITE, t["short_url"].replace(".html", ""), who))
        with open(os.path.join(base_folder, "llms", slug + ".txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(ev_lines) + "\n")
        lines.append("- [Conf42 %s %s](%sllms/%s.txt): %d talks" % (e.get("name"), e.get("year"), SITE, slug, len(talks)))
    lines += ["", "## Optional", "- [Speakers](%sspeakers)" % SITE, "- [Podcast](%spodcast)" % SITE, "- [Atom feed](%s%s)" % (SITE, FEED_FILE)]
    with open(os.path.join(base_folder, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("Writing out llms.txt + %d event files" % len(listed))


def _talk_md(talk, event):
    """The talk page as Markdown, the same content the HTML shows (title, speakers, event, abstract; once released:
    key takeaways and the transcript)."""
    url = SITE + talk["short_url"].replace(".html", "")
    people = []
    for k in (1, 2):
        name = (talk.get("Name%d" % k) or "").strip()
        if name:
            role = " @ ".join(x for x in ((talk.get("JobTitle%d" % k) or "").strip(), (talk.get("Company%d" % k) or "").strip()) if x)
            people.append("[%s](%s%s)%s" % (name, SITE, generate_speaker_url(name), " (%s)" % role if role else ""))
    out = ["# %s" % (talk.get("Title") or "").strip(), "",
           "A talk at [Conf42 %s %s](%s%s) by %s, %s. Page: %s" % (event.get("name"), event.get("year"), SITE,
                                                              event["short_url"].replace(".html", ""), " and ".join(people),
                                                              long_date(event["date"]), url), ""]
    yid = _youtube_id(talk)
    released = event.get("released") and yid
    if released:
        out += ["Video: https://www.youtube.com/watch?v=%s" % yid, ""]
    out += ["## Abstract", "", (talk.get("Abstract") or "").strip(), ""]
    transcript = talk.get("transcript") if isinstance(talk.get("transcript"), dict) else {}
    if released and transcript.get("summary"):
        out += ["## Key takeaways", ""] + ["- %s" % x for x in transcript["summary"]] + [""]
    out += ["## How to cite this talk", "", cite_line(talk, event), ""]
    if released and transcript.get("chunks"):
        out += ["## Transcript", "", re.sub(r"\s+", " ", " ".join((c.get("text") or "") for c in transcript["chunks"])).strip(), ""]
    return "\n".join(out)


def long_date(d):
    """December 3 2026 (the site's date format, generate.py's long_date filter)."""
    return "%s %d %d" % (d.strftime("%B"), d.day, d.year)


def cite_line(talk, event):
    """Speaker(s), "Title", Conf42 <event> <year>, <date>. <URL> - the talk page and its .md twin print the same line."""
    names = [n.strip() for n in (talk.get("Name1"), talk.get("Name2")) if (n or "").strip()]
    who = " and ".join(names)
    url = SITE + (talk.get("short_url") or "").replace(".html", "")
    return '%s"%s", Conf42 %s %s, %s. %s' % (who + ", " if who else "", (talk.get("Title") or "").strip(),
                                            event.get("name"), event.get("year"), long_date(event["date"]), url)


def write_markdown(context, posts, base_folder):
    """<page>.md next to every talk page and blog post (linked from the page as rel=alternate type=text/markdown):
    the same text, without the layout, for agents that read Markdown."""
    n = 0
    for event in context.get("events") or []:
        if "external_url" in event or not event.get("short_url"):
            continue
        for talk in event.get("talks_raw") or []:
            if not talk.get("short_url") or not (talk.get("Name1") or "").strip():
                continue
            with open(os.path.join(base_folder, talk["short_url"].replace(".html", "") + ".md"), "w", encoding="utf-8") as f:
                f.write(_talk_md(talk, event))
            n += 1
    for p in posts:
        if p.get("ExternalURL"):
            continue
        out = ["# %s" % p["Title"], "", "Conf42 Blog, %s%s. %s" % (p["date_iso"], ", updated " + p["updated_iso"] if p["updated_iso"] != p["date_iso"] else "", p["canonical"]), ""]
        if p.get("Description"):
            out += ["In short: " + p["Description"], ""]
        out.append(p["Body"])
        talk, event = p["linked"].get("talk"), p["linked"].get("event")
        if talk and event and talk.get("short_url"):
            out += ["", "## Watch the talk", "", "[%s](%s%s) at Conf42 %s %s." % (talk.get("Title"), SITE, talk["short_url"].replace(".html", ""),
                                                                         event.get("name"), event.get("year"))]
        if p.get("ai_note"):
            out += ["", "%s Something wrong? Tell us: %s" % (p["ai_note"], AI_NOTE_CONTACT)]
        os.makedirs(os.path.dirname(os.path.join(base_folder, p["path"])), exist_ok=True)
        with open(os.path.join(base_folder, p["path"] + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        n += 1
    print("Writing out %d Markdown pages" % n)


def write_blog_index(context, posts, base_folder):
    """blog.json + blog.md (Marek 2026-11-10, like the media kit's brandkit.json): every live post with its Markdown
    twin, event, speakers, talk page, video and topics, so scripts and AI agents can filter without scraping. The
    commands on /blog (_blog_agents.html) use it. Companies only when Company1 is set; the video only once released."""
    out = []
    for p in posts:
        if p.get("ExternalURL"):
            continue
        talk, event = p["linked"].get("talk"), p["linked"].get("event")
        item = {"title": p["Title"], "url": p["canonical"], "markdown": p["canonical"] + ".md", "date": p["date_iso"],
                "updated": p["updated_iso"], "type": p.get("Type") or "", "description": p.get("Description") or "",
                "tags": [t.strip() for t in (p.get("Tags") or "").split(",") if t.strip()], "image": p.get("image_abs") or ""}
        if event and event.get("short_url"):
            slug = event["short_url"].replace(".html", "")
            item["event"] = {"slug": slug, "name": "Conf42 %s %s" % (event.get("name"), event.get("year")),
                             "date": event["date"].isoformat() if event.get("date") else "", "url": SITE + slug,
                             "talks": SITE + "llms/" + slug + ".txt"}
        if talk and talk.get("short_url"):
            turl = SITE + talk["short_url"].replace(".html", "")
            item["talk"] = {"title": (talk.get("Title") or "").strip(), "url": turl, "markdown": turl + ".md"}
            yid = _youtube_id(talk)
            if yid and event and event.get("released"):
                item["talk"]["video"] = "https://www.youtube.com/watch?v=" + yid
            item["speakers"] = []
            for k in (1, 2):
                name = (talk.get("Name%d" % k) or "").strip()
                if name:
                    sp = {"name": name, "url": SITE + generate_speaker_url(name)}
                    if (talk.get("Company%d" % k) or "").strip():
                        sp["company"] = talk["Company%d" % k].strip()
                    item["speakers"].append(sp)
            item["topics"] = [h["slug"] for h in talk.get("topics") or []]
        out.append(item)
    hubs = sorted(context.get("topic_hubs") or [], key=lambda h: h["name"].lower())
    data = {"name": "Conf42 blog", "url": SITE + "blog", "count": len(out),
            "about": "Write-ups of talks from Conf42's free online tech events, conference roundups, sponsor keynotes "
                     "and webinar recaps. Every post has a Markdown twin (markdown); every talk page too.",
            "topics": [{"slug": h["slug"], "name": h["name"], "url": h["url"], "talks": len(h["talks"])} for h in hubs],
            "posts": out}
    with open(os.path.join(base_folder, "blog.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    lines = ["# Conf42 blog", "", "> %s Machine-readable: %sblog.json" % (data["about"], SITE), ""]
    month = None
    for i in out:
        m = datetime.date.fromisoformat(i["date"]).strftime("%B %Y")
        if m != month:
            lines += ["", "## " + m]
            month = m
        lines.append("- [%s](%s)%s: %s" % (i["title"], i["markdown"], " (%s)" % i["event"]["name"] if i.get("event") else "", i["description"]))
    with open(os.path.join(base_folder, "blog.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("Writing out blog.json + blog.md (%d posts)" % len(out))


def write_blog_search(posts, base_folder):
    """/blog-search.json (AEO 2026-12-12): what /blog and its archive pages search, fetched on the first search, so
    the HTML pages no longer carry every post. One short record per post, newest first."""
    out = []
    for p in posts:
        linked = p.get("linked") or {}
        talk, event = linked.get("talk"), linked.get("event")
        img = p.get("ThumbnailPath") or "./assets/conf42/CONF42.QR.png"
        if not re.match(r"^https?://", img):
            img = "/" + re.sub(r"^\./", "", img).lstrip("/")
        who = " & ".join(n.strip() for n in ((talk or {}).get("Name1"), (talk or {}).get("Name2")) if (n or "").strip())
        rec = {"t": p.get("card_title") or p.get("Title"), "u": p.get("ExternalURL") or "/" + p["path"], "i": img,
               "q": " | ".join(x for x in (p.get("Title"), p.get("Description"), p.get("Tags"), p.get("Event"), p.get("Sponsor"), who) if x).lower()}
        if who:
            rec["w"] = who
        elif p.get("conf_pill"):
            rec["p"] = p["conf_pill"]
        if event and event.get("color"):
            rec["c"] = event["color"]
        rec["m"] = p["Date"].strftime("%B %Y")   # the month heading when "Show more" / "Show all" goes past the page's own cards
        out.append(rec)
    with open(os.path.join(base_folder, "blog-search.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print("Writing out blog-search.json (%d posts)" % len(out))


def blog_periods(posts, limit=200):
    """The blog archive's pages: a year, or its quarters when the year has more than `limit` posts, or a quarter's
    months when the quarter still has more. -> [{year, periods: [{slug, label, short, n, posts}]}], newest first."""
    by_year = {}
    for p in posts:
        if p.get("ExternalURL"):
            continue
        by_year.setdefault(p["Date"].year, []).append(p)
    years = []
    for y in sorted(by_year, reverse=True):
        periods = []
        if len(by_year[y]) <= limit:
            periods.append({"slug": str(y), "label": str(y), "short": "All", "posts": by_year[y]})
        else:
            for qn in (4, 3, 2, 1):
                qp = [p for p in by_year[y] if (p["Date"].month - 1) // 3 + 1 == qn]
                if not qp:
                    continue
                if len(qp) <= limit:
                    periods.append({"slug": "%d-q%d" % (y, qn), "label": "Q%d %d" % (qn, y), "short": "Q%d" % qn, "posts": qp})
                    continue
                for mo in range(qn * 3, qn * 3 - 3, -1):
                    mp = [p for p in qp if p["Date"].month == mo]
                    if mp:
                        name = datetime.date(y, mo, 1).strftime("%B")
                        periods.append({"slug": "%d-%02d" % (y, mo), "label": "%s %d" % (name, y), "short": name[:3], "posts": mp})
        for pd in periods:
            pd["n"] = len(pd["posts"])
        years.append({"year": y, "periods": periods})
    return years


def write_indexnow(posts, base_folder, today=None, lastmod=None):
    """docs/<key>.txt + ./_indexnow.json (the URLs dated or updated today, for the workflow's ping step): posts, plus any
    sitemap page whose lastmod is today (talks and events released today, their speakers, topic hubs).
    Posts: published (the real go-live day) or updated today or yesterday - the rollout releases a slice every 4 h
    but only the 06:00 and 17:30 runs ping, so the 20:20 slice is pinged the next morning."""
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    days = {today.isoformat(), (today - datetime.timedelta(days=1)).isoformat()}
    today = today.isoformat()
    with open(os.path.join(base_folder, INDEXNOW_KEY + ".txt"), "w") as f:
        f.write(INDEXNOW_KEY)
    urls = [p["canonical"] for p in posts if not p.get("ExternalURL") and days & {p["date_iso"], p["updated_iso"]}]
    if urls:
        urls += [SITE + "blog", SITE + FEED_FILE]
    urls += sorted(SITE + u for u, d in (lastmod or {}).items() if d == today and SITE + u not in urls)
    with open(INDEXNOW_LIST, "w") as f:
        json.dump({"host": "www.conf42.com", "key": INDEXNOW_KEY, "keyLocation": SITE + INDEXNOW_KEY + ".txt", "urlList": urls}, f)
    print("IndexNow: %d URLs for today" % len(urls))


def probe_all_talk_videos(folder="./_db"):
    """Every talk video in the event sheets, checked once: the daily rollout job runs this and commits
    _db/youtube_thumbs.json, so the builds never check the same video twice."""
    import csv
    import glob
    ids = set()
    for path in glob.glob(os.path.join(folder, "*.csv")):
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                url = (row.get("YouTube") or "").strip()
                if url:
                    ids.add(_youtube_id({"YouTubeId": url.split("/")[-1].replace("watch?v=", "")}))
    probe_youtube_thumbnails(ids)
    print("blog: %d talk videos, %d not checked yet" % (len(ids), len(ids - set(_yt_sizes or {}))))


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["thumbs"]:
        probe_all_talk_videos()
    else:
        sys.exit("usage: python -m build.blog thumbs")
