#!/usr/bin/env python3

import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.parse
import markdown

from collections import defaultdict
from jinja2 import Environment, FileSystemLoader
from .slim import SlimTemplate, redirect_page
from jinja_markdown import MarkdownExtension
import dateutil.parser
from ics import Calendar, Event


from .webinars import load_webinars
from .shared import (
    BASE_STATIC_URL,
    pick_picture_file,
    read_csv,
    generate_speaker_url,
    make_remote_address,
    warn_on_missing_file,
    generate_short_url,
    get_canonical_url,
    get_warnings,
    list_static_slides,
    conventional_slides_name,
)
from .events import get_enriched_metadata
from .blog import video_jsonld, released_on, site_jsonld, speaker_jsonld, event_jsonld, cite_line, talk_seconds
from .meta import site_facts, talk_meta, event_meta, speaker_meta, podcast_meta, static_meta

DIVIDER = "#"*80
BASE_FOLDER = "./docs"

def get_asset_version():
    """
        Short token appended to local CSS/JS URLs (?v=...) so that every deploy
        busts the CDN/browser cache. GitHub Actions exposes the commit sha;
        locally fall back to git, then to the current time.
    """
    sha = os.environ.get("GITHUB_SHA", "")
    if sha:
        return sha[:10]
    try:
        return subprocess.check_output(["git", "rev-parse", "--short=10", "HEAD"], stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return str(int(time.time()))
SITEMAP_URLS = []
SITEMAP_LASTMOD = {}

# store urls for the sitemap.xml (lastmod only where the date is real - blog posts; never "now" on every rebuild)
def register_url(url, lastmod=None):
    SITEMAP_URLS.append(url)
    if lastmod:
        SITEMAP_LASTMOD[url] = lastmod

print(DIVIDER)
print("Loading the context")
context = get_enriched_metadata(BASE_FOLDER)
context["asset_version"] = get_asset_version()
context["site_jsonld"] = site_jsonld()
context.update(load_webinars(BASE_FOLDER))
print("Asset version:", context["asset_version"])

# init the jinja stuff
file_loader = FileSystemLoader("_templates")
env = Environment(loader=file_loader)
# Every rendered .html page goes out without its indentation and blank lines (build/slim.py): about a third of
# each page was whitespace, and the published site has to stay well under GitHub Pages' 1 GB.
env.template_class = SlimTemplate
env.add_extension(MarkdownExtension)
def format_sponsors(value, items):
    if items is not None and len(items) == 1:
        # print("format_sponsors", value, items, "SINGLES")
        return value.replace("sponsors", "sponsor").replace("partners", "partner")
    return value
env.filters["format_sponsors"] = format_sponsors
env.filters["speaker_url"] = generate_speaker_url

# "./assets/css/x.css" -> "./assets/css/x.css?v=<content hash>": a file gets a new URL only when its
# bytes change, so browsers keep CSS/JS/fonts across daily deploys (the git sha changed every push)
_asset_hashes = {}
ASSET_SALT = b"2026-12-13"
def asset_url(path):
    if path not in _asset_hashes:
        try:
            with open(os.path.join(BASE_FOLDER, path.lstrip("./")), "rb") as f:
                # ASSET_SALT: change it to give every CSS/JS file a new address (2026-12-13: the CDN held empty copies)
                _asset_hashes[path] = hashlib.sha1(ASSET_SALT + f.read()).hexdigest()[:10]
        except OSError:
            _asset_hashes[path] = context["asset_version"]
    return f"{path}?v={_asset_hashes[path]}"
env.filters["asset"] = asset_url

# Headshots and podcast covers on conf42.github.io/static have .webp versions in a webp/ subfolder
# (~70-97% smaller): headshots/x.png -> headshots/webp/x.webp. Templates pair this with
# onerror="...src=<png>" so a fresh upload without its .webp still shows
def webp_url(url, sub="webp"):
    if url and url.startswith(BASE_STATIC_URL) and url.lower().endswith(".png"):
        folder, name = url.rsplit("/", 1)
        return f"{folder}/{sub}/{name[:-4]}.webp"
    return url
env.filters["webp"] = webp_url
# 160 px version for avatars (shown at 44-60 px): ~5 KB instead of a 500x400 PNG of up to 250 KB
def webp_small_url(url):
    return webp_url(url, "webp/sm")
env.filters["webp_sm"] = webp_small_url
env.filters["markdown"] = lambda x: markdown.markdown(x)
# the talk's Conf42 thumbnail (teasers.py names it: conf42-<event>-<speakers>-thumbnail.png next to the teasers page).
# The locked talk page shows it behind the countdown: a scheduled (private) video has only a grey frame on YouTube
# (Marek 2026-11-19)
def talk_thumbnail(talk, event):
    from .teasers import _slug
    names = " ".join(n for n in ((talk.get("Name1") or "").strip(), (talk.get("Name2") or "").strip()) if n)
    slug = event["short_url"].replace(".html", "")
    return "/%s/conf42-%s-%s-thumbnail.png" % (slug, slug, _slug(names) or "talk")
env.filters["talk_thumbnail"] = talk_thumbnail
# "December 3 2026", not "December 03 2026" (Marek 2026-10-12)
env.filters["long_date"] = lambda d: "%s %d %d" % (d.strftime("%B"), d.day, d.year)
# "How to cite this talk" (AEO 2026-12-12): the talk page prints the same line as its .md twin
env.filters["cite_line"] = cite_line
env.filters["talk_seconds"] = talk_seconds
# a speaker's own "# Heading" in an abstract would be a second h1 on the talk page: abstract headings start at h4
import re as _re
env.filters["demote_md"] = lambda text: _re.sub(r"(?m)^\s{0,3}(#{1,3})(?!#)", "####", text or "")


# SPONSORSHIPS
print(DIVIDER)
print("Validating sponsorship levels")
sponsorship_levels = [
    v.get("id") for v in context.get("sponsorships")
]
context["sponsorship_levels"] = sponsorship_levels
print(DIVIDER)
print("Sponsorship levels:", sponsorship_levels)
for event in context.get("events"):
    for level in event.get("sponsors", dict()).keys():
        if level not in sponsorship_levels:
            print("Event %s has invalid sponsorship level: %s" % (event.get("name"), level))
            sys.exit(1)


# TESTIMONIALS
print(DIVIDER)
print("Reading testimonials metadata")
testimonials = read_csv("./_db/testimonials.csv")
for testimonial in testimonials:
    testimonial["Picture"] = make_remote_address("headshots", testimonial["Headshot"])
context["testimonials"] = testimonials
print("Loaded %d testimonials metadata" % len(context["testimonials"]))


# SPONSORS
print(DIVIDER)
print("Generating sponsor subpages")
try:
    sponsors_list = sorted(read_csv("./_db/sponsors.csv"), key=lambda x: x.get("id"))
    context["sponsors"] = sponsors_list
    context["sponsors_by_id"] = {
        item.get("id"): item for item in sponsors_list
    }
    print("Loaded %d sponsors metadata" % len(context["sponsors"]))
except Exception as e:
    print("Couldn't read sponsors", e)

# Retired sponsors (Marek 2026-12-13): a "status" of "retired" in the sheet's sponsors tab (closed, rebranded or no
# longer relevant) keeps the company off the home page, /sponsor and /sponsorship; past event pages keep its logo and
# link (sponsors_by_id stays complete). A company that is really gone gets its row deleted instead, see below.
RETIRED_SPONSORS = {s.get("id") for s in context.get("sponsors") or [] if (s.get("status") or "").strip().lower() == "retired"}
context["sponsors_active"] = [s for s in context.get("sponsors") or [] if s.get("id") not in RETIRED_SPONSORS]
context["featured_sponsors"] = [sid for sid in context.get("featured_sponsors") or [] if sid not in RETIRED_SPONSORS]
print("Retired sponsors (hidden on home, /sponsor, /sponsorship): %d" % len(RETIRED_SPONSORS))

# Deleted sponsors (Marek 2026-12-24: "we don't want to be the graveyard of logos"): a row deleted from the sheet's
# sponsors tab (site gone, sold, renamed into another company) takes the logo off the past event pages too, so one
# deleted row clears the whole site. metadata.yml keeps who sponsored what, and event["sponsors"] stays whole: blog posts
# about a sponsor's talk are tied to it (Resolver in build/blog.py). The event page reads event["sponsors_shown"].
_known = set(context.get("sponsors_by_id") or {})
_left_off = {}
for event in context.get("events"):
    shown = {}
    for level, ids in (event.get("sponsors") or {}).items():
        kept = [sid for sid in ids or [] if sid in _known or not _known]  # sheet not read: show everything
        if kept:
            shown[level] = kept
        for sid in set(ids or []) - set(kept):
            _left_off.setdefault(sid, []).append(event)
    event["sponsors_shown"] = shown
print("Sponsors with no row in the sheet, left off the event pages: %d %s" % (len(_left_off), sorted(_left_off)))
for sid, evs in sorted(_left_off.items()):
    for event in evs:
        if not event.get("cfp_closed"):  # an upcoming event: a typo, or a row deleted by mistake
            print("CHECK: upcoming event %s names the sponsor '%s', which has no row in the sponsors tab" % (event.get("name"), sid))

try:
    sponsor_subpages = sorted(read_csv("./_db/subpages.csv"), key=lambda x: x.get("Sponsor"))
    for subpage in sponsor_subpages:
        subpage["YouTubeId"] = subpage.get("YouTube").split("/")[-1]
    context["sponsor_subpages"] = sponsor_subpages
    context["sponsor_subpages_by_id"] = {
        item.get("Sponsor"): item for item in sponsor_subpages
    }
    print("Loaded %d sponsor subpages" % len(context["sponsor_subpages"]))
except Exception as e:
    print("Couldn't read subpages", e)

for subpage in context["sponsor_subpages"]:
    with open(BASE_FOLDER + "/" + subpage.get("Sponsor")  + ".html", "w") as f:
        template = env.get_template("sponsor_subpage.html")
        f.write(template.render(sponsor=subpage, secret_mode=True, meta={"title": "%s at Conf42: %s" % (subpage.get("Sponsor"), subpage.get("Title") or ""),
                                                                           "description": subpage.get("Title") or ""}, **context))
for _gone, _event in (context.get("gone_subpages") or {}).items():  # a row that comes back to the sheet wins
    if _gone not in context.get("sponsor_subpages_by_id", {}):
        with open(BASE_FOLDER + "/" + _gone + ".html", "w") as f:
            f.write(redirect_page(get_canonical_url(_event)))


print(DIVIDER)
print("Writing ics files")
for event in context.get("events"):
    # no need for the external events
    if "external_url" in event:
        continue
    # render the google calendar link
    name = "Conf42: {}".format(event.get("name"))
    begin = '{} 17:00:00'.format(event.get("date").strftime('%Y-%m-%d'))
    end = '{} 22:00:00'.format(event.get("date").strftime('%Y-%m-%d'))
    url = "https://conf42.com/{}".format(event.get("short_url").replace(".html",""))
    event["google_calendar_url"] = "https://www.google.com/calendar/render?action=TEMPLATE&text={text}&details={details}&location={location}&dates={begin}%2F{end}".format(
        text=urllib.parse.quote_plus(name),
        details=urllib.parse.quote_plus("Online tech event"),
        location=urllib.parse.quote_plus(url),
        begin='{}T170000Z'.format(event.get("date").strftime('%Y%m%d')),
        end='{}T220000Z'.format(event.get("date").strftime('%Y%m%d')),
    )
    # create an ics file
    event["ics_location"] = event.get("short_url").replace(".html","") + ".ics"
    c = Calendar()
    # a fixed uid: the library's random one changed ~130 .ics files on every build, so every deploy published
    # the whole site again even when nothing had changed
    e = Event(
        name=name,
        begin=begin,
        end=end,
        url=url,
        uid=event.get("short_url").replace(".html","") + "@conf42.com"
    )
    c.events.add(e)
    with open(BASE_FOLDER + "/" + event.get("short_url").replace(".html","") + ".ics", 'w') as f:
        f.write(str(c))

print(DIVIDER)
print("Checking external assets")
# Slides uploaded to conf42/static under the factory's name are linked even when
# the CSV's Slides cell is empty: re-exporting the spreadsheet drops that column.
static_slides = list_static_slides()
matched_slides = 0
for event in context.get("events"):
    # no need for the external events
    if "external_url" in event:
        continue
    # enrich the talks
    for talk in event["talks_raw"]:
        # check the slide file exists
        slide_file = talk.get("Slides")
        if not slide_file and static_slides and talk.get("Name1"):
            candidate = conventional_slides_name(event, talk)
            if candidate in static_slides:
                slide_file = candidate
                matched_slides += 1
        if slide_file:
            slide_path = make_remote_address("slides", slide_file)
            warn_on_missing_file(slide_path, remote=True)
            talk["Slides"] = slide_path
        elif static_slides and talk.get("Name1"):
            # Talk Highlights (factory/factory/highlights.py, Marek 2026-11-16): a talk without slides can have a PDF
            # of its interesting screen moments instead, next to the decks under "<deck name> - Talk Highlights.pdf"
            candidate = conventional_slides_name(event, talk)[:-4] + " - Talk Highlights.pdf"
            if candidate in static_slides:
                talk["Highlights"] = make_remote_address("slides", candidate)

        # check the headshot exists
        picture_path = make_remote_address("headshots", talk.get("Picture", ""))
        warn_on_missing_file(picture_path, remote=True)
        talk["Picture"] = picture_path
        talk["short_url"] = generate_short_url(event, talk)
        talk["YouTubeId"] = talk.get("YouTube", "").split("/")[-1]
if static_slides is not None:
    print(f"Slides matched by name in conf42/static: {matched_slides} talks ({len(static_slides)} files listed)")


print(DIVIDER)
print("Handling speaker stats")
speakers = defaultdict(list)
context["speakers"] = speakers
for event in context.get("events"):
    for talk in event.get("talks_raw", []):
        for field in ["Name1", "Name2"]:
            # strip: a whitespace-only Name2 in a CSV used to create a blank "speaker__" profile
            speaker = (talk.get(field) or "").strip()
            if speaker:
                speakers[speaker].append(dict(
                    date=event.get("date"),
                    event=event,
                    talk=talk,
                ))
for speaker, talks in speakers.items():
    talks.sort(key=lambda x: x.get("date"), reverse=True)
#context["speakers_list"] = sorted(speakers.keys(), key=lambda x: str(len(speakers.get(x))) + "_" + x, reverse=True)
context["speakers_list"] = sorted(speakers.keys())
print(f"Found {len(speakers)} speakers")
# site facts (events held, talks published, speakers): computed once, printed the same everywhere (build/meta.py)
context["facts"] = site_facts(context)
print("Site facts:", {k: v for k, v in context["facts"].items() if k != "sentence"})

# stats for videos
print(DIVIDER)
print("Handling video stats")
# read
video_stats = [x for x in read_csv("./_db/video_stats.csv")][:-1]
for stat in video_stats:
    stat["Minutes"] = float(stat["Watch time (hours)"])*60
    stat["Content"] = stat["Content"].strip()
video_stats_totals = video_stats[0]
video_stats = video_stats[1:]
context["video_stats"] = video_stats
context["video_stats_totals"] = video_stats_totals
print(video_stats_totals)
# normalize
video_stats.sort(key=lambda x: int(x.get("Views")), reverse=True)
# generate mappings
video_to_stats = dict()
video_to_position = dict()
context["video_to_stats"] = video_to_stats
context["video_to_position"] = video_to_position
for index, stat in enumerate(video_stats):
    video_id = stat.get("Content")
    video_to_stats[video_id] = stat
    video_to_position[video_id] = index + 1
print(f"Found {len(video_to_stats)} stats")
# match with talks
counter = 0
for event in context.get("events"):
    totals = dict(
        minutes=0,
        views=0,
        impressions=0,
    )
    event["totals"] = totals
    for talk in event.get("talks_raw", []):
        video_id = talk.get("YouTube", "").split("/")[-1]
        stats = video_to_stats.get(video_id)
        talk["stats"] = stats
        position = video_to_position.get(video_id)
        talk["position"] = position
        if stats is not None:
            counter += 1
            stats["talk"] = talk
            talk["event"] = event
            # count up the totals
            totals["minutes"] += int(stats.get("Minutes"))
            totals["views"] += int(stats.get("Views"))
            totals["impressions"] += int(stats.get("Impressions"))
print(f"Matched {counter} talks to stats")
# match with the premieres
premieres = []
context["premieres"] = premieres
for event in context.get("events"):
    video_id = event.get("premiere_url")
    stats = video_to_stats.get(video_id)
    event["stats"] = stats
    position = video_to_position.get(video_id)
    event["position"] = position
    if stats is not None:
        # skip events below 200 views
        if int(stats.get("Views")) < 200:
            continue
        premieres.append(dict(
            stats=stats,
            event=event,
        ))
        stats["event"] = event
premieres.sort(key=lambda x:int(x.get("stats").get("Views")), reverse=True)
print(f"Matched {len(premieres)} premieres to stats")


# BLOG POSTS (loaded before the talk pages: a talk links its write-up)
print(DIVIDER)
print("Loading blog posts")
# the living blog (build/blog.py): only rows that are due, not hidden and whose Ref still exists in the repo
from .blog import load_posts, write_feed, write_robots, write_llms, write_indexnow, write_markdown, write_blog_index, FEED_FILE, write_blog_search, blog_periods
posts, blog_dropped = load_posts(context, BASE_FOLDER)
context["posts"] = posts
context["blog_feed"] = FEED_FILE
print("Loaded %d posts, %d kept off the site" % (len(posts), len(blog_dropped)))
for slug, reason in blog_dropped:
    print("  blog: %s - %s" % (slug, reason))
# talk -> its newest post (talk or sponsored), for the talk page's "Read the write-up" link
context["post_of_talk"] = {}
for _p in posts:
    _t = (_p.get("linked") or {}).get("talk")
    if _t is not None and not _p.get("ExternalURL"):
        context["post_of_talk"].setdefault(_t.get("short_url"), _p)


# TOPIC HUBS (build/topics.py): which talks belong to which /topics/<slug>, before the talk pages link them
from .topics import assign as assign_topics, generate as generate_topics
topic_hubs = assign_topics(context)
context["topic_hubs"] = topic_hubs


# EVENT PAGES
print(DIVIDER)
print("Genearing events & talk pages")
for event in context.get("events"):
    # for external events, no need to generate pages
    if "external_url" in event:
        continue
    # just for dev experience - 2s vs 12s
    if "quick" in sys.argv:
        continue

    print(f"Templating out {event.get('name')} {event.get('year')}")

    # template each talk page for the event
    talks_raw = event.get("talks_raw")
    for i, talk in enumerate(talks_raw):
        # neighbours for the previous / next talk links (CSV order)
        prev_talk = talks_raw[i - 1] if i > 0 else None
        next_talk = talks_raw[i + 1] if i + 1 < len(talks_raw) else None
        # template the talk subpage
        with open(BASE_FOLDER + "/" + talk.get("short_url").replace(".html","")  + ".html", "w") as f:
            template = env.get_template("talk.html")
            f.write(template.render(event=event, canonical=get_canonical_url(talk.get("short_url")), talk=talk, prev_talk=prev_talk, next_talk=next_talk,
                                    meta=talk_meta(talk, event),
                                    markdown_alt=get_canonical_url(talk.get("short_url")) + ".md" if (talk.get("Name1") or "").strip() else None,
                                    talk_video=video_jsonld(talk, event, get_canonical_url(talk.get("short_url"))) if event.get("released") else None, **context))
            register_url(talk.get("short_url").replace(".html",""), lastmod=released_on(event))
        # template the secret talk subpage
        # once the event is released the public page shows everything the secret one did, so the secret
        # address only forwards to it (a full second copy of every talk page was ~550 MB of the site)
        if event.get("secret_url") and event.get("released"):
            with open(BASE_FOLDER + "/" + event.get("secret_url") + "_" + talk.get("short_url").replace(".html","")  + ".html", "w") as f:
                f.write(redirect_page(get_canonical_url(talk.get("short_url"))))
        elif event.get("secret_url"):
            with open(BASE_FOLDER + "/" + event.get("secret_url") + "_" + talk.get("short_url").replace(".html","")  + ".html", "w") as f:
                template = env.get_template("talk.html")
                f.write(template.render(event=event, canonical=get_canonical_url(talk.get("short_url")), talk=talk, prev_talk=prev_talk, next_talk=next_talk, secret_mode=True,
                                        meta=talk_meta(talk, event), **context))

    # template the main event page
    with open(BASE_FOLDER + "/" + event.get("short_url").replace(".html","") + ".html", "w") as f:
        template = env.get_template("event.html")
        f.write(template.render(event=event, canonical=get_canonical_url(event.get("short_url")), event_ld=event_jsonld(event), meta=event_meta(event), **context))
        register_url(event.get("short_url").replace(".html",""), lastmod=released_on(event))
    # renamed events (old_short_urls, e.g. ce2025 -> chaos2025, Marek 2026-11-12): the old page redirects to the new
    # one and the old .ics stays a valid calendar file
    for _old in event.get("old_short_urls") or []:
        with open(BASE_FOLDER + "/" + _old + ".html", "w") as f:
            f.write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
                    '<meta http-equiv="refresh" content="0; url=%(to)s"><link rel="canonical" href="%(to)s"><a href="%(to)s">Moved</a>'
                    % {"to": get_canonical_url(event.get("short_url"))})
        with open(BASE_FOLDER + "/" + _old + ".ics", "w") as f:
            f.write(str(c))
    # speakers renamed after the lineup went live (renamed_speakers: old name -> new name, 2026-12-29): the talk's old
    # address forwards to the new one
    for _was, _is in (event.get("renamed_speakers") or {}).items():
        for talk in talks_raw:
            if (talk.get("Name1") or "").strip() == _is:
                _old = generate_short_url(event, {**talk, "Name1": _was})
                if _old != talk.get("short_url").replace(".html", ""):
                    with open(BASE_FOLDER + "/" + _old + ".html", "w") as f:
                        f.write(redirect_page(get_canonical_url(talk.get("short_url"))))
    # template the secret event page
    if event.get("secret_url") and event.get("released"):
        with open(BASE_FOLDER + "/" + event.get("secret_url") + ".html", "w") as f:
            f.write(redirect_page(get_canonical_url(event.get("short_url"))))
    elif event.get("secret_url"):
        with open(BASE_FOLDER + "/" + event.get("secret_url") + ".html", "w") as f:
            template = env.get_template("event.html")
            f.write(template.render(event=event, canonical=get_canonical_url(talk.get("short_url")), secret_mode=True, prefix=event.get("secret_url")+"_", meta=event_meta(event), **context))

# SPEAKER PAGES
print(DIVIDER)
print("Generating speaker pages")
from .speakers import extras as speaker_extras, directory as speaker_directory
_extras = speaker_extras(speakers, topic_hubs)
context["speaker_dir"] = speaker_directory(speakers, context["speakers_list"], _extras)   # for speakers.html, rendered with the main pages
from .hall_of_fame import build as build_hall_of_fame
context["hof"] = build_hall_of_fame(context, speakers, {c["name"]: c for c in context["speaker_dir"]["cards"]})   # hall-of-fame.html
_cards = {c["name"]: c for c in context["speaker_dir"]["cards"]}
for speaker, items in speakers.items():
    #print(f"Templating out {speaker}")
    url = generate_speaker_url(speaker)
    with open(BASE_FOLDER + "/" + url  + ".html", "w") as f:
        template = env.get_template("speaker.html")
        f.write(template.render(speaker=speaker, canonical=get_canonical_url(url), items=items,
                                speaker_ld=speaker_jsonld(speaker, items, get_canonical_url(url)),
                                expert_in=_extras[speaker]["expert"], peers=_extras[speaker]["peers"],
                                photo=_extras[speaker]["picture"], meta=speaker_meta(speaker, items, _cards.get(speaker)), **context))
        register_url(url, lastmod=max((d for d in (released_on(i["event"]) for i in items) if d), default=None))
# renamed speakers (renamed_speakers in metadata.yml): the old profile forwards, unless somebody still has that name
for event in context.get("events"):
    for _was, _is in (event.get("renamed_speakers") or {}).items():
        if _was not in speakers and _is in speakers:
            with open(BASE_FOLDER + "/" + generate_speaker_url(_was) + ".html", "w") as f:
                f.write(redirect_page(get_canonical_url(generate_speaker_url(_is))))


# PODCAST
print(DIVIDER)
print("Generating podcast pages")

podcasts = context.get("podcasts")
# podcasts.sort(key=lambda e: e.get("date"))
for podcast in podcasts:

    picture_path = make_remote_address("podcasts", podcast["picture_path"])
    warn_on_missing_file(picture_path, remote=True)
    podcast["picture_path"] = picture_path
    podcast["YouTubeId"] = podcast.get("url").split("/")[-1]

    transcript_path = podcast.get("transcript")
    if not transcript_path:
        print("No transcript file for: %s" % podcast.get("title"))
        continue

    print("Processing transcript file: %s" % transcript_path)
    with open("./transcripts/" + transcript_path, 'r') as f:
        chapters = f.read().split("\n\n")
    transcript = []
    for chapter in chapters:
        if "Transcribed by" in chapter:
            continue
        if not chapter or not ("\n" in chapter):
            continue
        header, body = chapter.split("\n", 1)
        speaker, timestamp = header.split("  ", 1)
        time_m, time_s = timestamp.split(":")[:2]
        transcript.append(dict(
            speaker=speaker,
            timestamp=timestamp,
            timestamp_s=(int(time_m)*60 + int(time_s)),
            body=body,
        ))
    podcast["transcript"] = transcript

    # write out the template for the podcast episode
    with open(BASE_FOLDER + "/" + podcast.get("short_url").replace(".html","") + ".html", "w") as f:
        template = env.get_template("podcast_episode.html")
        f.write(template.render(podcast=podcast, canonical=get_canonical_url(podcast.get("short_url")), meta=podcast_meta(podcast), **context))
        register_url(podcast.get("short_url").replace(".html",""))



print(DIVIDER)
print("Generating blog posts")
# template out the posts
_posts_by_event = {}
for _p in posts:
    _e = (_p.get("linked") or {}).get("event")
    if _e:
        _posts_by_event.setdefault(id(_e), []).append(_p)
# Every file this section writes, in the order it always wrote them (a later write of the same path wins): redirect
# stubs are written here, the post pages themselves by all CPUs at once (_render_blog_posts, ~4x faster on the runner)
_blog_writes = {}
for _i, post in enumerate(posts):
    # just for dev experience - 2s vs 12s
    if "quick" in sys.argv:
        continue

    if post.get("ExternalURL"):
        continue
    print("Generating blog post subpage for", post.get("path"))
    # /blog/<ShortURL> (Marek 2026-11-11); the URLs posts had before stay alive as redirect stubs:
    # <ShortURL> itself (<event>/<slug> or root <Date>-<slug>) and, for event posts, the root <Date>-<slug>
    os.makedirs(os.path.dirname(BASE_FOLDER + "/" + post["path"]), exist_ok=True)
    _olds = [post.get("ShortURL")]
    if "/" in post.get("ShortURL"):
        _olds.append(str(post.get("Date"))[:10] + "-" + post.get("ShortURL").split("/", 1)[1])
        # a renamed event (old_short_urls) keeps its posts' old URLs alive too: /blog/ce2025/<slug> and /ce2025/<slug>
        _pe, _ps = post.get("ShortURL").split("/", 1)
        for _ev in context.get("events") or []:
            if _ev.get("short_url") == _pe:
                for _o in _ev.get("old_short_urls") or []:
                    _olds += ["blog/%s/%s" % (_o, _ps), "%s/%s" % (_o, _ps)]
    for _old in _olds:
        os.makedirs(os.path.dirname(BASE_FOLDER + "/" + _old), exist_ok=True)
        _blog_writes.pop(BASE_FOLDER + "/" + _old + ".html", None)
        _blog_writes[BASE_FOLDER + "/" + _old + ".html"] = ("stub", _i)
    _blog_writes.pop(BASE_FOLDER + "/" + post["path"] + ".html", None)
    _blog_writes[BASE_FOLDER + "/" + post["path"] + ".html"] = ("post", _i)
    register_url(post["path"], lastmod=post["updated_iso"])


def _render_blog_post(job):
    path, i = job
    post = posts[i]
    template = env.get_template("blog_post.html")
    # "More from <event>" under the post: the 3 newest other posts of its event (else the 3 newest posts)
    _ev = (post.get("linked") or {}).get("event")
    _related = [p for p in (_posts_by_event.get(id(_ev), []) if _ev else posts) if p is not post and not p.get("ExternalURL")][:3]
    with open(path, "w") as f:
        f.write(template.render(post=post, related=_related, canonical=post["canonical"], markdown_alt=post["canonical"] + ".md", **context))


def _render_blog_posts(jobs):
    import multiprocessing
    workers = min(os.cpu_count() or 1, 8)
    if workers > 1 and len(jobs) > 50 and "fork" in multiprocessing.get_all_start_methods():
        sys.stdout.flush()
        sys.stderr.flush()
        with multiprocessing.get_context("fork").Pool(workers) as pool:   # forked: the workers share everything loaded so far
            pool.map(_render_blog_post, jobs, chunksize=8)
    else:
        for job in jobs:
            _render_blog_post(job)


for _path, (_kind, _i) in _blog_writes.items():
    if _kind == "stub":
        with open(_path, "w") as f:
            f.write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
                    '<meta http-equiv="refresh" content="0; url=%(to)s"><link rel="canonical" href="%(to)s"><a href="%(to)s">Moved</a>'
                    % {"to": posts[_i]["canonical"]})
_render_blog_posts([(_path, _i) for _path, (_kind, _i) in _blog_writes.items() if _kind == "post"])

# replaced posts (Status replaced:<ShortURL>, Marek 2026-11-09): the old URL redirects to the post that superseded it
_live = {p.get("ShortURL"): p for p in posts}
for _slug, _why in blog_dropped:
    _to = _why[len("status replaced:"):] if _why.startswith("status replaced:") else None
    if _to in _live and _slug:
        # both where the replaced post lived and where it would live now (/blog/<ShortURL>)
        for _old in (_slug, "blog/" + _slug):
            os.makedirs(os.path.dirname(BASE_FOLDER + "/" + _old), exist_ok=True)
            with open(BASE_FOLDER + "/" + _old + ".html", "w") as f:
                f.write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
                        '<meta http-equiv="refresh" content="0; url=%(to)s"><link rel="canonical" href="%(to)s"><a href="%(to)s">Moved</a>'
                        % {"to": _live[_to]["canonical"]})

# TOPIC HUB PAGES
print(DIVIDER)
generate_topics(env, context, topic_hubs, BASE_FOLDER, register_url)
# KEY TAKEAWAYS HUB (build/takeaways_pages.py): /takeaways + /takeaways/<event> + takeaways.md
from .takeaways_pages import generate as generate_takeaway_pages
generate_takeaway_pages(env, context, BASE_FOLDER, register_url)

# BRANDS (conf42.com/brands, Marek 2026-09-28): brands.yaml + live numbers from the sister sites (build/brands.py)
print(DIVIDER)
print("Loading the brands page data")
from .brands import brands_context
context["brands"] = brands_context("./brands.yaml", context.get("events") or [], context["facts"])

# Sponsorship page carousel (Marek 2026-10-12): only companies that sponsored at least one event at a paid level -
# media, newsletter and podcast partners (and sponsors.csv rows no event uses) are left out.
PARTNER_LEVELS = {"media", "newsletter", "podcast"}
_paid = {sid for e in context.get("events") or [] for level, ids in (e.get("sponsors") or {}).items()
         if level not in PARTNER_LEVELS for sid in ids}
context["paid_sponsors"] = [s for s in context.get("sponsors_active") or [] if s.get("id") in _paid]
print("Paid sponsors for the sponsorship page: %d of %d" % (len(context["paid_sponsors"]), len(context.get("sponsors") or [])))

# MAIN PAGES
print(DIVIDER)
print("Generating main pages")
# /blog and /speakers were one 2 MB and one 1.2 MB page (AEO 2026-12-12): /blog keeps the newest BLOG_INDEX_POSTS and
# links an archive by period (/blog/<period>), /speakers keeps the top speakers and links one page per letter
# (/speakers/<letter>); both search everything through a small JSON fetched on the first search
BLOG_INDEX_POSTS = 48
_blog_live = [p for p in posts if not p.get("ExternalURL")]
context["blog_periods"] = blog_periods(posts)
context["bl_list"] = _blog_live[:BLOG_INDEX_POSTS]
context["bl_total"] = len(_blog_live)   # "Show more" / "Show all" on /blog fetch the rest from /blog-search.json
SPEAKER_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def _letter(name):
    c = (name[:1] or "#").upper()
    return c if c in SPEAKER_LETTERS else "other"
_by_letter = {}
for _c in context["speaker_dir"]["cards"]:
    _by_letter.setdefault(_letter(_c["name"]), []).append(_c)
context["speaker_letters"] = [{"key": l, "label": l if l != "other" else "#", "slug": l.lower(), "n": len(_by_letter.get(l, []))}
                              for l in list(SPEAKER_LETTERS) + ["other"]]
# /sponsor is gone (Marek 2026-12-13): the form and the calendar live on the home page; the old address redirects there
with open(BASE_FOLDER + "/sponsor.html", "w") as f:
    f.write(redirect_page(context["base_path"] + "#sponsor"))
# /book (Marek 2026-12-14, on our own calendar since 2026-12-27): one stable address for a call with Mark. It opens the
# sponsor form on the home page with the calendar; an assistant adds what it knows (?start=&tz= a free time, or date=, name,
# email, company, topic) and the person presses Send. Free times in words: scan.sreday.com/snoop/book/times.
with open(BASE_FOLDER + "/book.html", "w") as f:
    f.write("""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Book a call with Conf42</title><meta name="robots" content="noindex"><link rel="canonical" href="SITEbook">
<script>(function(){var q=new URLSearchParams(location.search),n=[q.get("first_name"),q.get("last_name")].filter(Boolean).join(" ");
if(n&&!q.get("name"))q.set("name",n);if(!q.get("start")&&!q.get("date"))q.set("call","1");location.replace("/?"+q.toString()+"#sponsor")})();</script></head>
<body style="font-family:sans-serif;padding:2rem"><p>Opening the calendar&hellip; <a href="/#sponsor">Open it here</a></p>
<div style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">
<p>A video call with Mark, the organiser of Conf42, about sponsoring or partnering.</p>
<p>His free times in words, in any time zone: <a href="https://scan.sreday.com/snoop/book/times?tz=America/New_York">https://scan.sreday.com/snoop/book/times?tz=America/New_York</a></p>
<p>This address with a chosen time and the person's details opens the form ready to confirm: SITEbook?start=2027-01-05T10:00&amp;tz=America/New_York&amp;name=Jane%20Doe&amp;email=jane@example.com&amp;company=Example%20Ltd&amp;topic=Sponsoring&amp;ref=agent . Every parameter is optional; the person presses Send.</p>
</div></body></html>
""".replace("SITE", context["base_path"]))
context["booking_url"] = context["base_path"] + "book"
# /meet (Marek 2026-12-27): the sponsor form alone, calendar open. Unlisted: noindex, never registered for the sitemap
with open(BASE_FOLDER + "/meet.html", "w") as f:
    f.write(env.get_template("meet.html").render(page="meet.html", canonical="", meta={"title": "Let's talk | Conf42"}, **context))
context["hof_titles"] = {p: static_meta(p, context, context["facts"])["title"] for p in ["hall-of-fame.html", "speakers.html"]}
for page in ["index.html", "podcast.html", "sponsorship.html", "code-of-conduct.html", "blog.html", "seradio.html", "hall-of-fame.html", "speakers.html", "stats.html", "testimonials.html", "support.html", "about.html", "panels.html", "brands.html", "404.html"]:
    with open(BASE_FOLDER + "/" + page, "w") as f:
        print("Writing out", page)
        # /speakers is the Hall of fame opened on its Speakers tab (one page, two addresses; Marek 2026-12-23)
        template = env.get_template("hall-of-fame.html" if page == "speakers.html" else page)
        f.write(template.render(page=page, canonical=get_canonical_url(page), this_month=datetime.datetime.now(datetime.timezone.utc).strftime("%B %Y"),
                                meta=static_meta(page, context, context["facts"]), **context))
        if page not in ["index.html", "stats.html", "seradio.html", "sponsorship.html", "404.html"]:
            register_url(page.replace(".html",""))
    # Sponsor prices (Marek 2026-12-15): shown to nobody, person or assistant, before they have been in touch. The public
    # /sponsorship says "attractive pricing"; the priced copy goes to an unlisted address (metadata.yml
    # sponsor_pricing_token) that is shared after first contact: noindex, never linked, not in the sitemap or llms.txt.
    _sp_tok = _re.sub(r"[^A-Za-z0-9]", "", str(context.get("sponsor_pricing_token") or ""))
    if page == "sponsorship.html" and len(_sp_tok) >= 8:
        with open(BASE_FOLDER + "/sponsorship-%s.html" % _sp_tok, "w") as f:
            f.write(template.render(page=page, canonical=get_canonical_url(page), sp_show_prices=True, noindex=True,
                                    this_month=datetime.datetime.now(datetime.timezone.utc).strftime("%B %Y"),
                                    meta=static_meta(page, context, context["facts"]), **context))

# BLOG ARCHIVE PAGES (/blog/<period>) and SPEAKER LETTER PAGES (/speakers/<letter>)
os.makedirs(BASE_FOLDER + "/blog", exist_ok=True)
os.makedirs(BASE_FOLDER + "/speakers", exist_ok=True)
_tpl = env.get_template("blog.html")
for _y in context["blog_periods"]:
    for _pd in _y["periods"]:
        _url = "blog/" + _pd["slug"]
        with open(BASE_FOLDER + "/" + _url + ".html", "w") as f:
            f.write(_tpl.render(**dict(context, page="blog.html", base_root=True, canonical=get_canonical_url(_url), archive=_pd, bl_list=_pd["posts"],
                                       this_month=datetime.datetime.now(datetime.timezone.utc).strftime("%B %Y"),
                                       meta={"title": "Conf42 blog archive: posts from %s" % _pd["label"],
                                             "description": "All %d Conf42 blog posts from %s: talk write-ups, conference roundups, sponsor keynotes and webinar recaps." % (_pd["n"], _pd["label"])})))
        register_url(_url)
print("Blog archive: %d pages" % sum(len(_y["periods"]) for _y in context["blog_periods"]))
_tpl = env.get_template("speakers.html")
for _l in context["speaker_letters"]:
    if not _l["n"]:
        continue
    _url = "speakers/" + _l["slug"]
    _what = "names starting with %s" % _l["label"] if _l["key"] != "other" else "names starting with another character"
    with open(BASE_FOLDER + "/" + _url + ".html", "w") as f:
        f.write(_tpl.render(**dict(context, page="speakers.html", base_root=True, canonical=get_canonical_url(_url), letter=_l,
                                   letter_cards=_by_letter[_l["key"]],
                                   meta={"title": "Conf42 speakers: %s" % _what,
                                         "description": "The %d people with %s who gave a talk at Conf42, with their roles, companies and talks." % (_l["n"], _what)})))
    register_url(_url)
# the speakers search's data (/speakers-search.json): one short record per speaker
with open(BASE_FOLDER + "/speakers-search.json", "w", encoding="utf-8") as f:
    json.dump([{"n": c["name"], "u": "/" + generate_speaker_url(c["name"]), "p": webp_small_url(c["picture"]) if c["picture"] else "",
                "f": c["picture"] or "", "c": c["company"] or c["job"], "k": c["n"],
                "q": " ".join([c["name"], c["company"], c["job"]] + c["topics"]).lower()} for c in context["speaker_dir"]["cards"]],
              f, ensure_ascii=False, separators=(",", ":"))

# TEASERS (conf42.com/<event>/teasers - unlisted: noindex, never passed to register_url): one card per talk of every
# upcoming event, the PNGs drawn after the deploy by build/render_teasers.py (Marek 2026-10-09)
print(DIVIDER)
print("Generating the talk teasers")
from .teasers import generate as generate_teasers
generate_teasers(env, context, BASE_FOLDER)

# FAST TRACK (conf42.com/<event>/fasttrack/ - unlisted: noindex, never passed to register_url): the invite-only speaker form
# of the day sites, one per event (Marek 2026-12-26), from build/fasttrack.py
from .fasttrack import generate as generate_fasttrack
generate_fasttrack(env, context, BASE_FOLDER)

# SPEAKER ONBOARDING (conf42.com/<event>/onboarding/ - unlisted: noindex, never passed to register_url): the organisers' tool
from .onboarding import generate as generate_onboarding
generate_onboarding(env, context, BASE_FOLDER)

# HEADSHOTS (conf42.com/headshots - unlisted organizer tool: noindex, never passed to register_url): the headshot
# maker, every current and future event's background in a dropdown (Marek 2026-10-13)
from .headshots import generate as generate_headshots
generate_headshots(env, context, BASE_FOLDER)

# RECORD (conf42.com/record - unlisted speaker tool: noindex, never passed to register_url): the in-browser talk
# recorder that replaces OBS (Marek 2026-10-22), from build/record.py
from .record import generate as generate_record
generate_record(env, context, BASE_FOLDER)

# FACTORY (conf42.com/factory - unlisted: noindex, never passed to register_url, so not in the sitemap or
# 404-index.json). Progress of the factory runs (factory/, the local Descript video pipeline), from _db/factory.json
# which the factory app writes and pushes ("Publish status").
try:
    with open("./_db/factory.json", encoding="utf-8") as f:
        video_factory = json.load(f)
except (OSError, ValueError):
    video_factory = {"updated": "", "events": []}
# the team password's SHA-256 (the same as on sreday/llmday/platformday.com/factory); "" = no gate (Marek 2026-10-16)
# Marek 2026-11-13: "no password for Conf42 factory, just unlisted page" (was 54b6ca6e5c7e...d267)
FACTORY_GATE_SHA256 = ""
# the team manual under the status table (Marek 2026-10-16: "let our team run it as well"): factory/MANUAL.md, kept up
# to date with the factory itself
try:
    with open("./factory/MANUAL.md", encoding="utf-8") as f:
        factory_manual = markdown.markdown(f.read(), extensions=["tables", "pymdownx.superfences", "toc", "sane_lists"])
except OSError:
    factory_manual = ""
try:                                                  # the "With Claude" tab: factory/MANUAL-CLAUDE.md
    with open("./factory/MANUAL-CLAUDE.md", encoding="utf-8") as f:
        factory_manual_claude = markdown.markdown(f.read(), extensions=["tables", "pymdownx.superfences", "toc", "sane_lists"])
except OSError:
    factory_manual_claude = ""
# every event's title, date and release (17:00 UTC on the day, or release_at) - the Factory logs tab folds an event 24 h
# after its release - and the next event, which the tab says the factory is ready for (Marek 2026-10-16)
fx_events, fx_next = {}, None
for _y in context.get("years", {}).values():
    for _e in _y:
        if _e.get("short_url") and _e.get("date"):
            fx_events[_e["short_url"]] = {"title": "Conf42 %s %s" % (_e.get("name", ""), _e["date"].year),
                                          "date": str(_e["date"]), "release": _e.get("release_iso")}
_fx_up = sorted((v for v in fx_events.values() if v["release"] and v["release"] > datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
                key=lambda v: v["release"])
fx_next = _fx_up[0] if _fx_up else None
# conf42.com/<event>/factory: each talk's upload state, live (Marek 2026-11-13), same team password
from .record import generate_factory as generate_factory_pages
fe_links = generate_factory_pages(env, context, BASE_FOLDER, FACTORY_GATE_SHA256)
with open(BASE_FOLDER + "/factory.html", "w", encoding="utf-8") as f:
    print("Writing out factory.html (unlisted)")
    f.write(env.get_template("factory.html").render(page="factory.html", vf=video_factory, manual=factory_manual, manual_claude=factory_manual_claude,
                                                           fx_events=fx_events, fx_next=fx_next, fe_links=fe_links,
                                                           gate=FACTORY_GATE_SHA256,
                                                           steps=["render", "health", "upload", "edit", "publish", "download", "srt", "chapters", "loudness", "qa"]))

# 404 INDEX
# /404-index.json feeds docs/404.html (see _templates/404.html): slip redirects + the single "Did you mean" link.
# events = own event pages, newest first, with an upcoming flag (they win ties and catch "obs2031" -> newest obs);
# pages = every url registered for the sitemap, so nothing that is not already public ends up in here.
print(DIVIDER)
import json
from .teasers import _event_name as _teaser_event_name
_idx_future = {id(e) for e in (context.get("future_events") or [])}
_idx_events = [e for e in (context.get("events") or []) if "external_url" not in e and e.get("short_url")]
_idx_events.sort(key=lambda e: e.get("date"), reverse=True)
_idx = {
    # name + date: /<event>/teasers of a past event says "<name> has ended" instead of bouncing (Marek 2026-10-11)
    "events": [{"slug": e.get("short_url").replace(".html", ""), "upcoming": id(e) in _idx_future, "name": _teaser_event_name(e),
                "date": "%s %d, %d" % (e["date"].strftime("%b"), e["date"].day, e["date"].year) if e.get("date") else ""}
               for e in _idx_events],
    "pages": sorted(set(u for u in SITEMAP_URLS if u)),
}
with open(BASE_FOLDER + "/404-index.json", "w", encoding="utf-8") as f:
    json.dump(_idx, f, ensure_ascii=False, separators=(",", ":"))
print("Writing out 404-index.json (%d events, %d pages)" % (len(_idx["events"]), len(_idx["pages"])))

# SITEMAP
print(DIVIDER)
print("Generating sitemap.xml with %d items" % len(SITEMAP_URLS))
now = datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc).isoformat()
with open(BASE_FOLDER + "/sitemap.xml", "w") as f:
    template = env.get_template("sitemap.xml")
    f.write(template.render(urls=SITEMAP_URLS, lastmod=SITEMAP_LASTMOD, now=now))

# BLOG FEED + robots.txt + llms.txt (build/blog.py)
write_feed(posts, BASE_FOLDER, datetime.datetime.now(datetime.timezone.utc))
write_robots(BASE_FOLDER)
write_llms(context, posts, BASE_FOLDER)
write_markdown(context, posts, BASE_FOLDER)
write_blog_index(context, posts, BASE_FOLDER)
write_blog_search(posts, BASE_FOLDER)
write_indexnow(posts, BASE_FOLDER, lastmod=SITEMAP_LASTMOD)

print(DIVIDER)
print("Warnings")
for w in get_warnings():
    print(w)

# MEDIA KIT (Marek 2026-11-09): /mediakit/ - the whole family's media kit (logos, colours, banners, profile pictures, mascots,
# animations, event splashes), the same page on every site with this brand first. Files + index live on
# conf42.com/assets/brandkit/ (built once with conf42/brandkit/, never in CI).
os.makedirs(BASE_FOLDER + "/mediakit", exist_ok=True)   # base.html's links are relative: <base href="/"> keeps them right from /mediakit/
_html = env.get_template("mediakit.html").render(page="mediakit.html", canonical="https://www.conf42.com/mediakit/", mk_home="conf42", **context)
with open(BASE_FOLDER + "/mediakit/index.html", "w", encoding="utf-8") as f:
    print("Writing out", f.name)
    f.write(_html.replace("<head>", '<head>\n    <base href="/">', 1))
