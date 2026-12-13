"""/takeaways hub (Marek 2026-12-13): the written key takeaways (build/takeaways.py, _db/takeaways/) gathered per event.

  docs/takeaways.html            every event with takeaways, newest first, with its count
  docs/takeaways/<event>.html    each talk: title, speakers, its 3-5 takeaways, a link to the talk page (the talk page
                                 stays canonical for the talk; these pages are summaries that link out)
  docs/takeaways.md              the same as plain Markdown for AI assistants, one section per event

Only talks the talk page itself shows takeaways for: released event + YouTube video + written takeaways (the old
AssemblyAI bullets are no longer loaded, so transcript.summary is the written takeaways or empty).
"""
import os

from .blog import ORG_REF, SITE, released_on


def _talks_with_takeaways(event):
    if not event.get("released"):
        return []
    out = []
    for talk in event.get("talks_raw") or event.get("talks") or []:
        tr = talk.get("transcript") if isinstance(talk.get("transcript"), dict) else {}
        if talk.get("YouTube") and talk.get("short_url") and (talk.get("Name1") or "").strip() and tr.get("summary"):
            out.append(talk)
    return out


def collect(context):
    groups = []
    for event in context.get("events") or []:
        if "external_url" in event or not event.get("short_url") or not event.get("date"):
            continue
        talks = _talks_with_takeaways(event)
        if talks:
            slug = event["short_url"].replace(".html", "")
            groups.append(dict(event=event, talks=talks, slug=slug, url=SITE + "takeaways/" + slug,
                               lastmod=released_on(event)))
    groups.sort(key=lambda g: g["event"]["date"], reverse=True)
    return groups


def _talk_url(talk):
    return SITE + talk["short_url"].replace(".html", "")


def _speakers(talk):
    return " & ".join(n.strip() for n in (talk.get("Name1"), talk.get("Name2")) if (n or "").strip())


def _jsonld(g):
    ev = g["event"]
    items = [{"@type": "ListItem", "position": i + 1, "name": t.get("Title") or "", "url": _talk_url(t)}
             for i, t in enumerate(g["talks"])]
    name = "Key takeaways from Conf42 %s %s" % (ev.get("name"), ev.get("year"))
    return [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "url": g["url"],
             "publisher": ORG_REF, "isPartOf": {"@id": SITE + "#website"},
             **({"dateModified": g["lastmod"]} if g["lastmod"] else {}),
             "about": {"@id": SITE + ev["short_url"].replace(".html", "")},
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Conf42", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": "Key takeaways", "item": SITE + "takeaways"},
                {"@type": "ListItem", "position": 3, "name": "Conf42 %s %s" % (ev.get("name"), ev.get("year")),
                 "item": g["url"]}]}]


def _markdown(groups):
    n = sum(len(g["talks"]) for g in groups)
    lines = ["# Key takeaways from Conf42 talks", "",
             "> What each Conf42 talk teaches, in 3-5 sentences, written from the talk's transcript. %d talks from %d "
             "events, newest first. Every talk links to its page with the video, abstract and full transcript." % (n, len(groups)),
             ""]
    for g in groups:
        ev = g["event"]
        lines += ["## Conf42 %s %s (%s)" % (ev.get("name"), ev.get("year"), ev["date"].isoformat()), ""]
        for t in g["talks"]:
            lines += ["### [%s](%s)" % ((t.get("Title") or "").strip(), _talk_url(t)), "", "By %s." % _speakers(t), ""]
            lines += ["- %s" % x for x in t["transcript"]["summary"]] + [""]
    return "\n".join(lines)


def generate(env, context, base_folder, register_url):
    groups = collect(context)
    context["takeaway_groups"] = groups
    if not groups:
        return
    os.makedirs(os.path.join(base_folder, "takeaways"), exist_ok=True)
    template = env.get_template("takeaways.html")
    for g in groups:
        with open(os.path.join(base_folder, "takeaways", g["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(template.render(group=g, base_root=True, canonical=g["url"], markdown_alt=SITE + "takeaways.md",
                                    tk_ld=_jsonld(g), **context))
        register_url("takeaways/" + g["slug"], lastmod=g["lastmod"])
    total = sum(len(g["talks"]) for g in groups)
    with open(os.path.join(base_folder, "takeaways.html"), "w", encoding="utf-8") as f:
        f.write(template.render(group=None, groups=groups, n_talks=total, canonical=SITE + "takeaways",
                                markdown_alt=SITE + "takeaways.md",
                                tk_ld=[{"@context": "https://schema.org", "@type": "CollectionPage",
                                        "name": "Key takeaways from Conf42 talks", "url": SITE + "takeaways",
                                        "publisher": ORG_REF,
                                        "hasPart": [{"@type": "CollectionPage", "name": "Conf42 %s %s" % (
                                            g["event"].get("name"), g["event"].get("year")), "url": g["url"]}
                                            for g in groups]}], **context))
    register_url("takeaways", lastmod=max((g["lastmod"] for g in groups if g["lastmod"]), default=None))
    with open(os.path.join(base_folder, "takeaways.md"), "w", encoding="utf-8") as f:
        f.write(_markdown(groups))
    print("Writing out takeaways.html + %d event pages (%d talks)" % (len(groups), total))
