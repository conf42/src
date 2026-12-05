"""Conf42 events and talks, read straight from the site repo (metadata.yml + _db/<EVENT>.csv)."""
import csv
import difflib
import io
import os
import re
import subprocess
import unicodedata

import yaml

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))   # factory/ lives inside src/


def all_events():
    with open(os.path.join(REPO, "metadata.yml"), encoding="utf-8") as f:
        meta = yaml.safe_load(f) or {}
    out = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("short_url") and o.get("db_path") and o.get("name"):
                out.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(meta)
    return out


def event(short_url):
    for e in all_events():
        if e["short_url"] == short_url:
            year = str(e.get("date", ""))[:4]
            return {"short_url": short_url, "name": e["name"], "year": year, "date": str(e.get("date", "")),
                    "db_path": os.path.normpath(os.path.join(REPO, e["db_path"])),
                    "title": "Conf42 %s %s" % (e["name"], year),
                    "playlist_url": e.get("playlist_url") or "",
                    "release_at": str(e.get("release_at") or "")}   # the site's playlist (ytupload.playlist_for)
    raise KeyError("no event with short_url %r in metadata.yml" % short_url)


def _row(r):
    n1, n2 = (r.get("Name1") or "").strip(), (r.get("Name2") or "").strip()
    return {"name1": n1, "name2": n2, "speakers": n1 + (" & " + n2 if n2 else ""), "title": r.get("Title", ""),
            "abstract": r.get("Abstract", ""), "keywords": r.get("Keywords", ""),
            "job1": r.get("JobTitle1", ""), "company1": r.get("Company1", ""),
            "job2": r.get("JobTitle2", ""), "company2": r.get("Company2", ""),
            # where the talk sits on the event page (build/events.py): keynotes, panels, then the tracks
            "featured": (r.get("Featured") or "").strip().lower() == "yes",
            "panel": (r.get("Panel") or "").strip().lower() == "yes", "track": (r.get("Track") or "other").strip()}


def talks(ev):
    """The event CSV's talks, then the banished ones (banished: True): talks an earlier upload of the CSV had and the
    current one dropped. A talk with a video keeps everything - matching, YouTube items, transcript, deck - whatever
    the spreadsheet says now (Marek 2026-10-31: "presence of the video has higher prio than the excel")."""
    with open(ev["db_path"], encoding="utf-8-sig", newline="") as f:
        out = [_row(r) for r in dict_reader(f) if (r.get("Name1") or "").strip()]
    return out + banished(ev, out) + [test_talk(ev)]


TEST_TALK = "Factory Test"


def test_talk(ev):
    """The hidden test talk every event has (Marek 2026-11-13): an organizer's test upload released onto it
    (`python -m factory release <short_url> <folder id> test`) runs the whole loop - intake, Descript, proofread,
    unlisted YouTube - and never reaches the public site (no transcript or deck shipped, no playlist). It behaves like
    a banished talk: no typed name ever matches it and without a video it is simply not there."""
    return {"name1": TEST_TALK, "name2": "", "speakers": TEST_TALK, "title": "Factory test recording (not a talk)",
            "abstract": "A test recording that checks the Conf42 factory end to end. Not a conference talk.",
            "keywords": "", "job1": "", "company1": "", "job2": "", "company2": "", "banished": True, "test": True}


_history = {}


def dict_reader(f):
    """csv.DictReader that also reads a tab-separated sheet export saved as .csv (2026-11-05: PLATFORM_2026.csv came
    in as TSV, every row read as one column and the build stopped on KeyError 'Name1'). f: an open file or StringIO."""
    head = f.readline()
    f.seek(0)
    return csv.DictReader(f, delimiter="\t" if "\t" in head and "," not in head else ",")


def _csv_history(path):
    """Every committed version of the CSV, newest first, as row lists. Empty without git history (slim clone)."""
    key = (path, os.path.getmtime(path))
    if key not in _history:
        versions = []
        try:
            rel = os.path.relpath(path, REPO).replace(os.sep, "/")
            git = lambda *a: subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, timeout=60)
            for h in git("log", "--format=%H", "--", rel).stdout.decode().split():
                r = git("show", "%s:%s" % (h, rel))
                if r.returncode == 0:
                    versions.append(list(dict_reader(io.StringIO(r.stdout.decode("utf-8-sig", "replace")))))
        except (OSError, subprocess.SubprocessError):
            pass
        _history[key] = versions
    return _history[key]


def banished(ev, current):
    """Talks in an earlier version of the CSV that are not in the current one (newest version of each row wins).
    A speaker still on the lineup under another spelling or with the same title is not banished - two rows for one
    person would make matching refuse both."""
    names = {_norm(t["name1"]) for t in current} | {_norm(t["name2"]) for t in current if t["name2"]}
    titles = {_norm(t["title"]) for t in current if t["title"]}
    out, seen = [], {t["speakers"] for t in current}
    for rows in _csv_history(ev["db_path"]):
        for r in rows:
            t = _row(r)
            n = _norm(t["name1"])
            if not n or t["speakers"] in seen or (t["title"] and _norm(t["title"]) in titles) \
                    or any(re.search("(^| )%s( |$)" % re.escape(n), x) or re.search("(^| )%s( |$)" % re.escape(x), n)
                           for x in names if x):
                continue
            seen.add(t["speakers"])
            t["banished"] = True
            out.append(t)
    return out


def old_row(ev, speakers):
    """The newest CSV row ({column: value}) a banished talk had, or None."""
    for rows in _csv_history(ev["db_path"]):
        for r in rows:
            if (r.get("Name1") or "").strip() and _row(r)["speakers"] == speakers:
                return {k: v or "" for k, v in r.items() if k}
    return None


def track_order(talk, current):
    """The tracks of the lineup a returning talk could join, best first: its old one, then by shared words (keywords
    and title), the smaller track first in a tie."""
    words = lambda t: set(_norm("%s %s" % ((t.get("keywords") or "").replace(",", " "), t.get("title") or "")).split()) - _COMMON
    mine, tracks = words(talk), {}
    for t in current:
        if t.get("track") and not (t.get("featured") or t.get("panel") or t.get("banished") or t.get("test")):
            tracks.setdefault(t["track"], []).append(t)
    return sorted(tracks, key=lambda k: (k != talk.get("track"), -sum(len(mine & words(t)) for t in tracks[k]) / len(tracks[k]),
                                         len(tracks[k]), k))


# letters NFKD does not take apart (Marek 2026-11-19: accents understood, never pushed to the website)
_FOLD = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "Ø": "O", "ß": "ss", "đ": "d", "Đ": "D", "æ": "ae", "Æ": "AE",
                       "œ": "oe", "Œ": "OE", "þ": "th", "Þ": "Th", "ð": "d", "Ð": "D", "ı": "i", "ħ": "h", "Ħ": "H"})


def plain(s):
    """José Łukasz Müller -> Jose Lukasz Muller: speaker names in plain letters (Conf42 strips special signs)."""
    s = unicodedata.normalize("NFKD", (s or "").translate(_FOLD))
    return "".join(c for c in s if not unicodedata.combining(c))


def _norm(s):
    s = re.sub(r"([a-z])([A-Z])", r"\1 \2", s)   # "PrateekJindal_..." -> "Prateek Jindal"
    s = plain(s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\b(conf42|version|final|v\d+|edited|recording|talk|video|copy|slides?|deck|presentation|ppt|pptx|pdf|\d{4})\b", " ", s)
    return re.sub(r"[^a-z]+", " ", s).strip()


def title_run(stem, title):
    """The longest run of consecutive words the (normalised) file name and a talk's title share."""
    a, b, best = stem.split(), _norm(title).split(), 0
    for i in range(len(a)):
        for j in range(len(b)):
            n = 0
            while i + n < len(a) and j + n < len(b) and a[i + n] == b[j + n]:
                n += 1
            best = max(best, n)
    return best


# ---- what is IN a file (Marek 2026-12-03: "if in doubt, compare the first slide of the pdf against existing or purged
# talk titles and abstracts"; "title drift is normal, but not completely different planet") ---------------------------

ALIASES = {}                                             # {file name: speakers} - settled by content, for this pass
_COMMON = set("""about above after again against along also among another around because become before behind being
below between beyond both could during each every first from have having here into itself just like many more most
much must only other over same should since some such than that their them then there these they this those through
under until using very what when where which while will with within without would your yours talk session
presentation slides conference engineering system systems building build learn""".split())


def alias(filename, speakers):
    """This file is that talk, whatever its name says (decided by its content): match() answers so from now on."""
    ALIASES[os.path.basename(filename)] = speakers


def telling(text, least=4):
    """The telling words of a title, an abstract or a slide: 4+ letters, plural s dropped, everyday words left out."""
    out = set()
    for w in re.findall(r"[a-z]{%d,}" % least, plain(text or "").lower()):
        w = w[:-1] if w.endswith("s") and len(w) > least else w
        if w not in _COMMON:
            out.add(w)
    return out


def content_score(first, more, t):
    """How much a deck looks like one talk: (speaker named on the first slides, share of the title's words there,
    share of the abstract's words in the first pages). first = the first slide(s), more = a few pages."""
    flat = " %s " % _norm(first)
    named = False
    for n in (t.get("name1"), t.get("name2")):
        w = _norm(n or "").split()
        if len(w) >= 2 and re.search(r" %s (\w+ ){0,2}%s " % (re.escape(w[0]), re.escape(w[-1])), flat):
            named = True
    have, tw, aw = telling(first), telling(t.get("title")), telling(t.get("abstract"), 5)
    title = len(tw & have) / float(len(tw)) if len(tw) >= 2 else 0.0
    abstract = len(aw & telling(more or first, 5)) / float(len(aw)) if len(aw) >= 8 else 0.0
    return named, title, abstract


def _points(sc):
    named, title, abstract = sc
    return (1.0 if named else 0.0) + title + 0.5 * min(1.0, abstract * 2)


def other_planet(sc):
    """A deck that has nothing of the talk: no speaker's name, hardly a word of the title or the abstract. A drifted
    title is normal and is NOT this - the name, a few title words or the abstract's subject still show."""
    named, title, abstract = sc
    return not named and title < 0.2 and abstract < 0.1


def by_content(first, more, talk_list):
    """(talk, why) - the one talk of talk_list a deck clearly is, or (None, why not). Clear = the speaker's name is on
    the first slide or 60% of the title's words are, and no other talk comes near. Never guesses."""
    if len(telling(first)) < 3:
        return None, "the first slide has no text to go by"
    scored = sorted(((content_score(first, more, t), t) for t in talk_list if not t.get("test")), key=lambda x: -_points(x[0]))
    if not scored:
        return None, "no talks to compare with"
    (named, title, abstract), t = scored[0]
    gap = _points(scored[0][0]) - (_points(scored[1][0]) if len(scored) > 1 else 0.0)
    if (named or title >= 0.6) and gap >= 0.3:
        why = [x for x in ("the speaker's name is on the first slide" if named else "",
                           "%d%% of the title's words are on the first slide" % round(title * 100) if title >= 0.34 else "",
                           "%d%% of the abstract's words are in the deck" % round(abstract * 100) if abstract >= 0.2 else "") if x]
        return t, "; ".join(why)
    return None, "no talk stands out (closest: %s)" % ", ".join("%s %.1f" % (x[1]["speakers"], _points(x[0])) for x in scored[:2])


def match(filename, talk_list):
    """Map a video file name to one talk, or return (None, reason). Never guesses between close candidates."""
    settled = ALIASES.get(os.path.basename(filename))
    if settled:
        hit = [t for t in talk_list if t["speakers"] == settled]
        if hit:
            return hit[0], "by what is in the file"
    stem = _norm(os.path.splitext(os.path.basename(filename))[0])
    exact = [t for t in talk_list if stem in (_norm(t["speakers"]), _norm(t["name1"]))
             or (t["name2"] and stem in (_norm(t["name2"] + " " + t["name1"]), _norm(t["name2"])))]
    if len(exact) == 1:
        return exact[0], "exact"
    inside = [t for t in talk_list if re.search("(^| )" + re.escape(_norm(t["name1"])) + "( |$)", stem)]
    if len(inside) == 1:                                   # e.g. "Emmy Eide slides", "Karan_Bansal_deck"
        return inside[0], "name in file name"
    words = set(stem.split())                              # first + last name both in the file name, e.g.
    fl = [t for t in talk_list                             # "Ashwin Krishnappa Kumar" -> "Ashwin Kumar"
          if len(_norm(t["name1"]).split()) >= 2 and {_norm(t["name1"]).split()[0], _norm(t["name1"]).split()[-1]} <= words]
    if len(fl) == 1:
        return fl[0], "first + last name in file name"
    # the other way round: every word of a 2+ word file name is in one speaker's longer name, e.g. "Lucas Mazei" ->
    # "Lucas Mateus Mazei Sobrinho" (Platform Engineering 2026: 58% similar, so it sat unmatched)
    sub = [t for t in talk_list if len(words) >= 2 and words <= set(_norm(t["name1"]).split())]
    if len(sub) == 1:
        return sub[0], "file name words all in the speaker's name"
    # a lone surname, e.g. "Brandizzi-conf42" -> "Nicolo Brandizzi" (MLOps 2026): only when that speaker is the one
    # person on the lineup whose first or last name is in the file name at all, and the surname has 5+ letters
    def names(t):
        return [w for n in (t["name1"], t["name2"]) if n for w in (_norm(n).split()[0], _norm(n).split()[-1])]
    named = [t for t in talk_list if words & set(names(t))]
    if len(named) == 1 and len(_norm(named[0]["name1"]).split()) >= 2 and len(_norm(named[0]["name1"]).split()[-1]) >= 5             and _norm(named[0]["name1"]).split()[-1] in words:
        return named[0], "surname in file name (the only speaker with it)"
    # a duo named by first names only, e.g. "Nishant_Aishwarya_Chaos2026-Conf42" -> "Nishant Kumar Thakur & Aishwarya
    # Mathuria" (Chaos Engineering 2026: the talk sat in the Manual upload folder for four days): both first names in
    # the file name, and no other talk of the lineup has that pair
    duo = [t for t in talk_list if t["name2"] and _norm(t["name1"]) and _norm(t["name2"])
           and {_norm(t["name1"]).split()[0], _norm(t["name2"]).split()[0]} <= words
           and _norm(t["name1"]).split()[0] != _norm(t["name2"]).split()[0]]
    if len(duo) == 1:
        return duo[0], "both speakers' first names in file name"
    # no name at all, but the file is called like the talk, e.g. "Trust Me Bro?.pdf": the whole file name (3+ words)
    # is a run of words of exactly one talk's title
    if len(words) >= 3:
        titled = [t for t in talk_list if title_run(stem, t.get("title", "")) >= len(stem.split())]
        if len(titled) == 1:
            return titled[0], "file is named like the talk's title"
    scored = sorted(((max(difflib.SequenceMatcher(None, stem, _norm(t["speakers"])).ratio(),
                          difflib.SequenceMatcher(None, stem, _norm(t["name1"])).ratio()), t) for t in talk_list),
                    key=lambda x: -x[0])
    if scored and scored[0][0] >= 0.88 and (len(scored) == 1 or scored[0][0] - scored[1][0] >= 0.08):
        return scored[0][1], "close match (%.0f%%)" % (scored[0][0] * 100)
    best = ", ".join("%s %.0f%%" % (t["speakers"], s * 100) for s, t in scored[:2])
    return None, "no speaker in the CSV matches (closest: %s)" % best
