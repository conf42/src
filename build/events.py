import yaml
import datetime
import os
import re
from english_dictionary.scripts.read_pickle import get_dict
from datetime import timedelta

from .shared import (
    read_talk_csv,
    generate_short_url,
    pick_picture_file,
    start_time,
)
from .assemblyai import (
    read_transcript,
)
from .srt import (
    read_srt_transcript,
)
from .takeaways import (
    apply_takeaways,
)
from .about import (
    load_about_config,
    build_about,
)
english_dict = get_dict()

_CFP_NINJA_CACHE = {}


def cfp_ninja_is_open(url):
    """Build-time look at cfp.ninja: False when the CFP is closed / reviewing / complete or cfp_close_at has passed.
    Anything uncertain (other host, network error, unknown slug, SKIP_CFP_CHECK=1) keeps the CFP button."""
    import os
    m = re.match(r"^https?://(www[.])?cfp[.]ninja/e/([^/?#]+)", str(url or "").strip())
    if not m or os.environ.get("SKIP_CFP_CHECK"):
        return True
    slug = m.group(2)
    if slug in _CFP_NINJA_CACHE:
        return _CFP_NINJA_CACHE[slug]
    is_open, line = _CFP_NINJA_PREFETCHED.pop(slug, None) or _cfp_ninja_fetch(slug)
    print(line)
    _CFP_NINJA_CACHE[slug] = is_open
    return is_open


_CFP_NINJA_PREFETCHED = {}


def cfp_ninja_prefetch(urls):
    """Ask cfp.ninja about every slug at once (one by one took ~15 s of the deploy). cfp_ninja_is_open then answers
    from these results and prints its line when it is called, so the log reads as before."""
    import os
    from concurrent.futures import ThreadPoolExecutor
    if os.environ.get("SKIP_CFP_CHECK"):
        return
    slugs = set()
    for url in urls:
        m = re.match(r"^https?://(www[.])?cfp[.]ninja/e/([^/?#]+)", str(url or "").strip())
        if m and m.group(2) not in _CFP_NINJA_CACHE:
            slugs.add(m.group(2))
    slugs = sorted(slugs)
    if slugs:
        with ThreadPoolExecutor(max_workers=min(16, len(slugs))) as pool:
            _CFP_NINJA_PREFETCHED.update(zip(slugs, pool.map(_cfp_ninja_fetch, slugs)))


def _cfp_ninja_fetch(slug):
    """(is_open, log line) for one cfp.ninja slug; True on any doubt"""
    import json, urllib.request
    is_open = True
    try:
        req = urllib.request.Request("https://cfp.ninja/api/v0/e/%s" % slug, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=5).read().decode("utf-8", "ignore"))
        ev = data.get("data", data) if isinstance(data, dict) else {}
        ev = ev if isinstance(ev, dict) else {}
        status = str(ev.get("cfp_status") or "").lower()
        close_at = str(ev.get("cfp_close_at") or "")
        is_open = status not in ("closed", "reviewing", "complete")
        if is_open and close_at:
            try:
                close_dt = datetime.datetime.fromisoformat(close_at.replace("Z", "+00:00"))
                if close_dt.tzinfo is None:
                    close_dt = close_dt.replace(tzinfo=datetime.timezone.utc)
                is_open = datetime.datetime.now(datetime.timezone.utc) < close_dt
            except ValueError:
                pass
        line = "  CFP %s: %s (status=%s, closes %s)" % (slug, "open" if is_open else "closed", status or "?", close_at or "?")
    except Exception as e:
        line = "  WARN: could not check cfp.ninja for %s (%s); keeping the CFP button" % (slug, e)
    return is_open, line



def get_metadata():
    context = dict()
    with open('metadata.yml') as f:
        context = yaml.load(f, Loader=yaml.FullLoader)
    return context

LINEUP_MIN_TALKS = 8   # fewer talks than this are early fast-track ones, not the published line-up

EVENT_LOOPS = False   # the animals stay still (Marek 2026-12-27: the loops "look quite uncanny currently"); True brings them back

def get_enriched_metadata(base_folder):
    context = get_metadata()

    # sort the events
    events = context.get("events")
    events.sort(key=lambda e: e.get("date"))

    # extract a bunch of things for easier templating out later
    future_events = []
    past_events = []
    years = dict()
    featured_sponsors = set()
    for event in events:
        # sort sponsors
        for sponsor_type in event.get("sponsors", {}).keys():
            # open-source partners keep metadata.yml order: CFP Ninja + Certified FYI last (Marek 2026-12-11)
            if sponsor_type != "opensource":
                event["sponsors"][sponsor_type].sort()
            if sponsor_type in ["platinum", "diamond"]:
                for sponsor in event["sponsors"][sponsor_type]:
                    featured_sponsors.add(sponsor)
        # divide into past and future events
        if datetime.date.today() + datetime.timedelta(days=2) >= event.get("date"):
            event["cfp_closed"] = True
            past_events.append(event)
        else:
            future_events.append(event)
        # bucket by year
        year = str(event.get("date").year)
        event["year"] = year
        if year not in years:
            years[year] = []
        years[year].append(event)
        # Timed release: the talks' videos, transcripts and slides go out at the kick-off
        # (17:00 UTC on the event date, as the event page says), or at `release_at` from
        # metadata.yml. Pages built before then carry the content behind a wall that the
        # visitor's browser lifts at that moment (base.html), so no rebuild is needed.
        event["release_at"] = release_time(event)
        event["release_iso"] = event["release_at"].isoformat().replace("+00:00", "Z")
        event["released"] = datetime.datetime.now(datetime.timezone.utc) >= event["release_at"]
        event["reveal_videos"] = event["released"]
        # the event day itself is over (videos may be revealed earlier than that, so this is
        # deliberately separate from reveal_videos)
        event["is_past"] = event.get("date") is not None and event.get("date") < datetime.date.today()
    context["years"] = years
    context["years_sorted"] = sorted(years.keys(), reverse=True)
    # nav "Events" dropdown lists ONE year: the year of the next event still to come (Marek 2026-12-13: "in events show
    # only 2027" once 2026's last event was over). No year switch; with nothing left to come, the newest year.
    today = datetime.date.today()
    upcoming = sorted(e["date"] for e in events if e.get("date") and e["date"] >= today)
    nav_year = str(upcoming[0].year) if upcoming else context["years_sorted"][0]
    if nav_year not in years:
        nav_year = context["years_sorted"][0]
    context["nav_years"] = [nav_year]
    context["nav_year"] = nav_year
    # The current event is the last one that started. Once the year ends, the new year's first event (January's) takes
    # over at once, and the old year's last one moves to "Past events" (Marek 2026-12-26). It is still to come, so it
    # stays in future_events (sponsorship line-up, 404 index); horizon_events is the home page's list without it
    horizon_events = list(future_events)
    if past_events and future_events and past_events[-1]["date"].year < today.year == future_events[0]["date"].year:
        past_events.append(horizon_events.pop(0))
    context["horizon_events"] = horizon_events
    context["future_events"] = future_events
    context["current_event"] = past_events[-1]
    context["past_events"] = past_events[:-1]
    context["past_events"].sort(key=lambda e: e.get("date"), reverse=True)
    context["featured_sponsors"] = sorted(list(featured_sponsors))

    # match up with prior years
    for event in events:
        url = event.get("short_url")
        others = []
        event["other_editions"] = others
        if not url:
            continue
        for year in context.get("years").keys():
            if event.get("year") == year:
                continue
            for candidate in context.get("years").get(year):
                # discard the last 4 chars - the year
                url_candidate = candidate.get("short_url")
                if not url_candidate:
                    continue
                if url_candidate[:-4] == url[:-4]:
                    others.append({
                        "year": year,
                        "short_url": url_candidate,
                    })
        others.sort(key=lambda x: x.get("year"))

    # read in the talks database
    about_config = load_about_config()
    cfp_ninja_prefetch(e.get("cfp_url") for e in events if "external_url" not in e and e.get("cfp_url") and not e.get("cfp_closed"))
    for event in events:
        # for external URLs, just use that as url
        if "external_url" in event:
            event["url"] = event["external_url"]
            continue
        else:
            event["url"] = context.get("base_path") + event["short_url"]

        # attempt to read the talks CSV
        try:
            talks = read_talk_csv(event.get("db_path"))
        except:
            talks = []
        event["talks_raw"] = talks

        # check and pick the picture
        event["thumbnail_path"] = pick_picture_file(base_folder + "/", event["thumbnail_path"])
        # optional silent loop next to the splash: <splash name>_loop.mp4 (Marek 2026-12-26: the 2027 space animals); it plays
        # on the home page cards over the splash, which stays as the still and the link preview
        loop = os.path.splitext(event["thumbnail_path"])[0] + "_loop.mp4"
        event["loop_path"] = loop if EVENT_LOOPS and os.path.isfile(base_folder + "/" + loop) else ""

        # split into featured and not
        event["talks_featured"] = [talk for talk in talks if talk.get("Featured","").lower() == "yes"]
        event["talks_panel"] = [talk for talk in talks if talk.get("Panel","").lower() == "yes"]
        # panels feed the home page ("Latest panels", newest two) and /panels (all of them); each one remembers
        # its event for the label on /panels. Events are walked oldest first, so newer panels go in front.
        for talk in event["talks_panel"]:
            talk["panel_event"] = {"name": event.get("name"), "year": event.get("year"), "date": event.get("date"), "short_url": event.get("short_url")}
        context["panels"] = event["talks_panel"] + context.get("panels", [])
        event["talks"] = [
            talk for talk in talks
            if talk.get("Featured","").lower() != "yes" and talk.get("Panel","").lower() != "yes"
        ]

        # CFP buttons (home card badge + "CFP is open!" in the event hero) - ONE rule for both, Marek 2026-09-20:
        # shown only while the CFP is really open. Hidden when the event has no cfp_url, is (nearly) over, when
        # cfp.ninja says the CFP is closed / its close date has passed, AND as soon as the line-up is published,
        # i.e. the event's CSV (db_path) has been uploaded and holds talks. Fast-track talks go out before the line-up does
        # (Snort, 2026-12-26), one by one: a handful of talks is not the line-up yet, and the CFP stays open.
        event["lineup_published"] = len(talks) >= LINEUP_MIN_TALKS
        event["cfp_open"] = bool(event.get("cfp_url")) and not event.get("cfp_closed") and not event["lineup_published"]             and cfp_ninja_is_open(event.get("cfp_url"))

        #counts
        print("%s %s /%s (%d talks, %d keynotes, %d panels)" % (event.get("date"), event.get("name"), event.get("short_url"), len(event["talks"]), len(event["talks_featured"]), len(event["talks_panel"])))

        # extract and store the tracks
        tracks_ordered = []
        tracks = dict()
        for talk in event["talks"]:
            track = talk.get("Track", "other")
            if track not in tracks:
                tracks[track] = []
            tracks[track].append(talk)
            tracks_ordered.append(track)
        event["tracks"] = tracks
        event["tracks_ordered"] = tracks_ordered

        # offset other tracks with that duration
        DEFAULT_DURATION = 30
        start = start_time(event.get("date"))
        end = start_time(event.get("date"))
        for i, track in enumerate(tracks_ordered):
            current_time = start_time(event.get("date"))
            current_time += timedelta(minutes=event.get("premiere_duration", 0))
            for talk in event["talks_featured"] + event["talks_panel"]:
                talk["start_time"] = current_time
                talk["duration"] = int(talk.get("duration") or DEFAULT_DURATION)
                talk["offset"] = (current_time - start).total_seconds()/60
                current_time += timedelta(minutes=talk["duration"])
            for talk in tracks[track]:
                talk["start_time"] = current_time
                talk["duration"] = int(talk.get("duration") or DEFAULT_DURATION)
                talk["offset"] = (current_time - start).total_seconds()/60
                current_time += timedelta(minutes=talk["duration"])
            if current_time > end:
                end = current_time

        context["talks_by_tracks"] = tracks
        event["talks_start"] = start
        event["talks_end"] = end
        event["talks_end_offset"] = (end - start).total_seconds()/60
        event["hallway_start"] = start - timedelta(hours=1)
        event["hallway_end"] = start
        #print("Loaded %d confirmed talks in %d tracks: %s" % (len(event["talks"]), len(tracks), tracks.keys()))

        # enrich the talks
        for talk in talks:
            talk["short_url"] = generate_short_url(event, talk)
            talk["YouTubeId"] = talk.get("YouTube", "").split("/")[-1]

            # check if transcript exists
            transcript = read_transcript(talk["YouTubeId"])
            if not transcript:
                transcript = read_srt_transcript(talk["Name1"], event["short_url"])
            if transcript:
                talk["transcript"] = transcript
                # written key takeaways + chapters (build/takeaways.py, _db/takeaways/) replace the machine bullets
                apply_takeaways(event, talk)

        # "About the conference" panel (companies + topics), needs talk["short_url"] from the loop above
        build_about(event, about_config)

    return context

def release_time(event):
    """ When an event's talks are released, as an aware UTC datetime: `release_at` from
    metadata.yml (a timestamp with an offset; YAML may hand it over parsed), else 17:00 UTC
    on the event date, the kick-off. """
    value = event.get("release_at")
    if isinstance(value, str):
        value = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if isinstance(value, datetime.datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=datetime.timezone.utc)
        return value.astimezone(datetime.timezone.utc)
    return datetime.datetime.combine(event.get("date"), datetime.time(17, 0), tzinfo=datetime.timezone.utc)

def extract_keywords(talk):
    keywords = ["Conf fourty two"]
    # append some fields as they are - e.g. Amazon Web Services, or Site Reliability Engineer
    for field in ["JobTitle1", "JobTitle2", "Name1", "Name2", "Company1", "Company2"]:
        content = talk.get(field)
        keywords.append(content)
    # append all words from the list
    for field in ["Title", "Abstract"]:
        content = talk.get(field)
        # replace whitespace with _
        content = re.sub('[\s]+', '_', content)
        # remove all non-word characters
        content = re.sub('[\W]+', '', content)
        # add back the keywords separated by _
        keywords.extend(content.split("_"))
    # append comma-separated keywords
    for field in ["Keywords"]:
        content = talk.get(field)
        keywords.extend(content.split(","))
    # lowercase
    keywords = [word.lower() for word in keywords]
    # remove common words and non-letters
    keywords = [
        re.sub('[^a-z ]', '', word)
        for word in keywords
        if word not in english_dict
    ]
    # remove empties
    keywords = [word for word in keywords if word]
    # cut out the words if any longer than 6
    keywords = [
        " ".join(word.split(" ")[:6])
        for word in keywords
    ]
    # deduplicate and only first 1000
    return sorted(list(set(keywords))[:1000])
