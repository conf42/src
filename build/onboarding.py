"""conf42.com/<event>/onboarding/ (Marek 2026-12-28): the day sites' speaker onboarding page, for every upcoming Conf42 event.

A tool for the organisers, behind the passphrase: speaker emails in, "Instructions for speakers" out, from mark@conf42.com with
everybody in Bcc. The email itself lives in the shared "Speaker onboarding" Apps Script (llmday/_build/onboarding-form.gs, brand
"conf42"); the page only hands it the facts below. Snort (sreday/badger, snort/onboard42.go) reads the same facts off this page
and sends the email by itself once a pushed lineup is live. Unlisted: noindex, never passed to register_url.
"""
import datetime
import os

from .teasers import _event_name, upcoming

SOFT_DAYS, HARD_DAYS = 6, 4   # a Thursday event: the Friday and the Sunday before it


def _day(d):
    return "%s %d" % (d.strftime("%A, %B"), d.day)


def facts(event):
    """The names of the keys are the script's (normalizeConf42)."""
    day = event["date"]
    return dict(brand="conf42", slug=event["short_url"].replace(".html", ""), event_name="Conf42 %s %d" % (_event_name(event), day.year),
                kick_off=_day(day), soft_deadline=_day(day - datetime.timedelta(days=SOFT_DAYS)),
                hard_deadline=_day(day - datetime.timedelta(days=HARD_DAYS)))


def generate(env, context, base_folder):
    live = upcoming(context.get("events") or [])
    for event in live:
        ev = facts(event)
        folder = os.path.join(base_folder, ev["slug"], "onboarding")
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(env.get_template("onboarding.html").render(onboarding_event=ev, year=event["date"].year, event_color=event.get("color") or "#335eea",
                                                               onboarding_form_url=context.get("onboarding_form_url") or ""))
    print("Writing out <event>/onboarding/ for %d upcoming events (unlisted)" % len(live))
