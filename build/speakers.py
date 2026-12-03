"""Speaker profile extras (/speaker_<Name>, Marek 2026-12-03): what the speaker is an "expert in" and who else works in
the same field.

Both come from the topic hubs (build/topics.py): a speaker's interests are the hubs their talks sit in, each weighted by
how many of their talks are there and by how rare the hub is (a talk in a 20-talk hub says more than one in a 400-talk
hub). "Expert in" = the three strongest, topped up with their event tracks when the hubs give fewer. Peers = speakers
with 2+ talks whose interests point the same way (cosine), the closest PEER_POOL of them; the page draws 5 at random
in the visitor's browser, and hides the strip when fewer than MIN_PEERS qualify.
"""
import math
from collections import Counter, defaultdict

EXPERT_IN = 3
PEER_POOL = 12
MIN_PEERS = 3
NOT_A_FIELD = {"Remix"}   # event names that say nothing about the subject


def _track(event):
    return (event.get("name") or "").replace(" (SRE)", "")


def _person(name, items):
    """Role, company and photo from the newest talk row that has them."""
    out = {"name": name, "n": len(items), "job": "", "company": "", "picture": ""}
    shared = ""
    for item in items:
        talk = item["talk"]
        second = (talk.get("Name2") or "").strip() == name and (talk.get("Name1") or "").strip() != name
        sfx = "2" if second else "1"
        out["job"] = out["job"] or (talk.get("JobTitle" + sfx) or "").strip()
        out["company"] = out["company"] or (talk.get("Company" + sfx) or "").strip()
        # a talk given with someone else has both people in its picture: take the newest solo one, and a shared
        # picture only when there is no other (Marek 2026-12-03)
        pic = (talk.get("Picture") or "").strip()
        if (talk.get("Name2") or "").strip():
            shared = shared or pic
        else:
            out["picture"] = out["picture"] or pic
    out["picture"] = out["picture"] or shared
    return out


def extras(speakers, hubs):
    """speakers = name -> [{date, event, talk}] newest first; hubs from topics.assign.
    -> name -> {"expert": [{name, url}], "peers": [{name, n, job, company, picture}], "picture": their own photo}"""
    total = sum(len(v) for v in speakers.values()) or 1
    vec = defaultdict(Counter)
    for hub in hubs:
        idf = math.log(1 + total / max(len(hub["talks"]), 1))
        for item in hub["talks"]:
            for field in ("Name1", "Name2"):
                name = (item["talk"].get(field) or "").strip()
                if name in speakers:
                    vec[name][hub["slug"]] += idf
    by_slug = {h["slug"]: h for h in hubs}
    norm = {n: math.sqrt(sum(x * x for x in v.values())) for n, v in vec.items()}
    # who sits in each hub, so a speaker is only compared with people sharing at least one
    in_hub = defaultdict(list)
    for name, v in vec.items():
        if len(speakers[name]) >= 2:
            for slug in v:
                in_hub[slug].append(name)
    people = {}
    out = {}
    for name, items in speakers.items():
        v = vec.get(name) or {}
        expert = [{"name": by_slug[s]["name"], "url": by_slug[s]["url"]} for s, _ in sorted(v.items(), key=lambda kv: (-kv[1], kv[0]))[:EXPERT_IN]]
        if len(expert) < EXPERT_IN:
            have = {e["name"].casefold() for e in expert}
            tracks = Counter(_track(i["event"]) for i in items)
            for t, _ in tracks.most_common():
                if t and t not in NOT_A_FIELD and t.casefold() not in have and len(expert) < EXPERT_IN:
                    expert.append({"name": t, "url": ""})
        scores = Counter()
        for slug, w in v.items():
            for other in in_hub[slug]:
                if other != name:
                    scores[other] += w * vec[other][slug]
        ranked = sorted(((s / (norm[name] * norm[o]), o) for o, s in scores.items()), key=lambda x: (-x[0], x[1]))
        peers = []
        for _, other in ranked:
            if other not in people:
                people[other] = _person(other, speakers[other])
            if people[other]["picture"]:
                peers.append(people[other])
            if len(peers) == PEER_POOL:
                break
        if name not in people:
            people[name] = _person(name, items)
        out[name] = {"expert": expert, "peers": peers if len(peers) >= MIN_PEERS else [], "picture": people[name]["picture"]}
    return out


def directory(speakers, order, extra):
    """Cards for /speakers: every speaker in `order` with role, company, photo, talk count and their "expert in" topics
    (searchable), plus the ten with the most talks for the strip on top."""
    cards = []
    for name in order:
        card = _person(name, speakers[name])
        card["topics"] = [e["name"] for e in (extra.get(name) or {}).get("expert") or []]
        cards.append(card)
    top = sorted(cards, key=lambda c: (-c["n"], c["name"]))
    return {"cards": cards, "top": [c for c in top if c["picture"]][:5], "talks": sum(len(v) for v in speakers.values())}
