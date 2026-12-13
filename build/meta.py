"""Per-page <title> and meta description (AEO 2026-12-12): every page says what it is in its own words, built from the
data the build already has. base.html prints meta.title / meta.description and the share-preview (og/twitter) tags
from them; blog posts and topic hubs keep their own branches there.

Also the site facts (events held, talks published, speakers): computed once here, printed in one format ("2,900+")
wherever the same figure appears (home, /about, /brands, /sponsorship)."""
import json
import re

from .blog import ORG_SENTENCE, long_date


def plus(n, step):
    """2987, 100 -> "2,900+"; a figure printed as a floor, the same everywhere."""
    return "{:,}+".format(n // step * step) if n >= step else "{:,}".format(n)


def _short(n):
    """1266198 -> "1.2M+", 2023002 -> "2M+", 18732 -> "18K+": a floor, same rule everywhere."""
    if n >= 1_000_000:
        v = n // 100_000 / 10
        return ("%g" % v) + "M+"
    if n >= 1_000:
        return "{:,}K+".format(n // 1000)
    return "{:,}".format(n)


def _youtube(path="./_db/youtube_analytics.json"):
    """The channel's real figures, the ones the Hall of Fame shows (factory pulls them daily; Marek 2026-12-12: "hall
    of fame shows real yt numbers for conf"). Empty strings when the file is missing, so a page never prints a guess."""
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return {"yt_views_s": "", "yt_minutes_s": "", "yt_hours_s": "", "yt_subs_s": "", "yt_as_of": ""}
    t, ch = d.get("totals") or {}, d.get("channel") or {}
    mins = t.get("estimatedMinutesWatched") or 0
    return {"yt_views": t.get("views") or 0, "yt_views_s": _short(t.get("views") or 0),
            "yt_minutes_s": _short(mins), "yt_hours_s": plus(round(mins / 60), 1000),
            "yt_subs_s": plus(ch.get("subscribers") or 0, 100), "yt_as_of": d.get("updated") or ""}


def site_facts(context):
    own = [e for e in context.get("events") or [] if "external_url" not in e and e.get("date")]
    held = [e for e in own if e.get("is_past") or e.get("released")]
    talks = sum(1 for e in held for t in e.get("talks_raw") or []
                if (t.get("YouTubeId") or "").strip() and (t.get("Name1") or "").strip())
    speakers = len(context.get("speakers") or {})
    first = min((e["date"].year for e in own), default=2020)
    yt = _youtube()
    return {
        **yt,
        "events_held": len(held), "events_held_s": plus(len(held), 10),
        "talks": talks, "talks_s": plus(talks, 100),
        "speakers": speakers, "speakers_s": plus(speakers, 100),
        "first_year": first,
        "sentence": ORG_SENTENCE,
    }


def _clip(text, n=200):
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= n:
        return text
    return text[:n].rsplit(" ", 1)[0].rstrip(",;:.") + "..."


def _who(talk):
    return " & ".join(n.strip() for n in (talk.get("Name1"), talk.get("Name2")) if (n or "").strip())


def talk_meta(talk, event):
    who = _who(talk)
    ev = "Conf42 %s %s" % (event.get("name"), event.get("year"))
    title = "%s | %s at %s" % ((talk.get("Title") or "").strip(), who, ev) if who else "%s | %s" % ((talk.get("Title") or "").strip(), ev)
    desc = (talk.get("Abstract_s") or "").replace("\n", " ").strip() or "%s%s, %s." % (
        "A talk by %s at " % who if who else "A talk at ", ev, long_date(event["date"]))
    return {"title": title, "description": desc}


def event_meta(event):
    n = len([t for t in event.get("talks_raw") or [] if (t.get("Name1") or "").strip()])
    ev = "Conf42 %s %s" % (event.get("name"), event.get("year"))
    when = long_date(event["date"])
    lead = ("%s was a free online tech conference on %s" if event.get("is_past") else "%s is a free online tech conference on %s") % (ev, when)
    desc = lead + (", %d talks with video and transcript." % n if n and event.get("released") else
                   ", %d talks." % n if n else ".")
    tagline = (event.get("description") or "").replace("\n", " ").strip()
    if tagline:
        desc += " " + tagline
    return {"title": "%s: free online conference, %s" % (ev, when), "description": _clip(desc, 240),
            "og_title": ev}


def speaker_meta(speaker, items, card):
    n = len(items)
    job, company = (card or {}).get("job") or "", (card or {}).get("company") or ""
    role = ", ".join(x for x in (job, company) if x)
    years = sorted({i["event"].get("year") for i in items if i["event"].get("year")})
    span = ("in %s" % years[0]) if len(years) == 1 else ("from %s to %s" % (years[0], years[-1])) if years else ""
    title = "%s%s: talks at Conf42" % (speaker, " (%s)" % company if company else "")
    newest = (items[0]["talk"].get("Title") or "").strip() if items else ""
    desc = "%s%s gave %d talk%s at Conf42%s%s" % (speaker, ", " + role + "," if role else "", n, "" if n == 1 else "s",
                                                 " " + span if span else "", ', most recently "%s".' % newest if newest else ".")
    return {"title": title, "description": _clip(desc, 240), "og_title": "%s - Conf42 speaker profile" % speaker}


def podcast_meta(podcast):
    m = re.search(r"_ep(\d+)_", podcast.get("short_url") or "")
    people = []
    for turn in podcast.get("transcript") or []:
        if turn["speaker"] not in people:
            people.append(turn["speaker"])
    ep = "Conf42.cast episode %s" % m.group(1) if m else "Conf42.cast"
    title = "%s | %s" % (podcast.get("title"), ep)
    date = podcast.get("date")
    desc = "%s: %s%s%s. Video and full transcript." % (
        ep, podcast.get("title"), ", with " + " and ".join(people) if people else "",
        ", %s" % long_date(date) if hasattr(date, "strftime") else "")
    return {"title": title, "description": _clip(desc, 240)}


def static_meta(page, context, facts):
    """Main pages (generate.py's MAIN PAGES loop)."""
    posts = len([p for p in context.get("posts") or [] if not p.get("ExternalURL")])
    episodes = len([p for p in context.get("podcasts") or [] if p.get("transcript")])
    m = {
        "index.html": ("Conf42: free online tech conferences since %d (SRE, DevOps, AI, Cloud Native)" % facts["first_year"],
                       "Conf42 has run free online tech conferences since %d: %s events and %s talks on SRE, DevOps, "
                       "cloud native, AI and programming languages, every talk with video and transcript."
                       % (facts["first_year"], facts["events_held_s"], facts["talks_s"])),
        "about.html": ("About Conf42: who runs it, Conf42 in short",
                       facts["sentence"] + " Founded by brothers Mark and Miko Pawlikowski, based in London."),
        "podcast.html": ("Conf42.cast: the Conf42 podcast",
                         "Conf42.cast, the Conf42 podcast: %d episodes of conversations with engineers and founders, "
                         "each with video and a full transcript." % episodes),
        "sponsor.html": ("Sponsor a Conf42 online tech conference",
                         "How to sponsor Conf42's free online tech conferences and reach engineers, SREs and engineering "
                         "leaders. Book a short call with the organisers."),
        "sponsorship.html": ("Conf42 sponsorship prospectus", "The Conf42 sponsorship prospectus."),
        "code-of-conduct.html": ("Code of Conduct | Conf42",
                                 "The code of conduct for every Conf42 event, talk and community space."),
        "blog.html": ("Conf42 blog: talk write-ups, conference roundups and webinars",
                      "%s posts from the Conf42 blog: write-ups of Conf42 talks, conference roundups, sponsor keynotes "
                      "and webinar recaps, newest first, with an archive by period." % "{:,}".format(posts)),
        "seradio.html": ("Conf42 for SE Radio listeners", "Conf42's free online tech conferences, for SE Radio listeners."),
        "hall-of-fame.html": ("Conf42 Hall of Fame: the most-watched Conf42 talks",
                              "The most-watched Conf42 talks and speakers, ranked from the Conf42 YouTube channel."),
        "speakers.html": ("Conf42 speakers: everyone who gave a talk at Conf42",
                          "The %s people who gave a talk at Conf42 since %d, A to Z, with their talks, roles and companies."
                          % ("{:,}".format(facts["speakers"]), facts["first_year"])),
        "stats.html": ("Conf42 talk statistics", "Views, watch time and impressions of Conf42 talks on YouTube."),
        "testimonials.html": ("Testimonials: what speakers and attendees say about Conf42",
                              "What speakers, attendees and sponsors say about Conf42's online tech conferences."),
        "support.html": ("Support Conf42", "Help keep Conf42's online tech conferences free for everyone."),
        "panels.html": ("Conf42 panel discussions", "Panel discussions from Conf42's online tech conferences, with video."),
        "brands.html": ("Conf42 and its sister brands: SREday, LLMday, PLATFORMday",
                        "Conf42 and the in-person conferences run by the same team: SREday, LLMday, PLATFORMday and more."),
        "404.html": ("Page not found | Conf42", facts["sentence"]),
    }
    title, desc = m.get(page, ("Conf42: online tech conferences", facts["sentence"]))
    return {"title": title, "description": desc}
