"""conf42.com/<event>/fasttrack/ (Marek 2026-12-26): the invite-only speaker form of the day sites, for every Conf42 event.

A speaker somebody from the team already talked to sends their talk, bio and headshot; the shared "Speaker Fast Track" Apps
Script (llmday/_build/fasttrack-form.gs, metadata.yml fasttrack_form_url, brand "conf42") mails it to mark@sreday.com.
Unlisted: noindex, never passed to register_url. Upcoming events get the form, finished ones "This event has ended".
"""
import datetime
import os

from .teasers import past, upcoming

FIRST_EVENT = datetime.date(2027, 1, 1)   # older events never had the page


def facts(event):
    """What the form shows and sends; the names of the keys are the script's (normalizeEvent)."""
    slug = event["short_url"].replace(".html", "")
    day = event["date"]
    return dict(brand="conf42", brand_name="Conf42", slug=slug, event_name="Conf42 %s %d" % (event["name"], day.year),
                city="online", date="%s %d %d" % (day.strftime("%B"), day.day, day.year),
                event_url="https://www.conf42.com/%s" % slug,
                cfp_url=event.get("cfp_url") or "", cfp_open=bool(event.get("cfp_open")))


def generate(env, context, base_folder):
    events = context.get("events") or []
    live = upcoming(events)
    over = [e for e in past(events) if e["date"] >= FIRST_EVENT]
    for name, group in (("fasttrack.html", live), ("ended.html", over)):
        for event in group:
            ev = facts(event)
            folder = os.path.join(base_folder, ev["slug"], "fasttrack")
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
                f.write(env.get_template(name).render(fasttrack_event=ev, event_color=event.get("color") or "#335eea",
                                                      fasttrack_form_url=context.get("fasttrack_form_url") or ""))
    print("Writing out <event>/fasttrack/ for %d upcoming events, %d ended (unlisted)" % (len(live), len(over)))
