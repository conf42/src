# Conf42 talk factory - team manual

<p class="tag-slow">Probably slower than manual editing for non-tech people...</p>

Turns the talk videos speakers upload for a Conf42 event into finished, YouTube-ready files: it matches each video to
its talk, has Descript clean it up, and hands you an MP4, subtitles and the YouTube title, description and chapters.
It also prepares the slide decks for the site.

```
speakers' Drive folder  →  match to the talks  →  health check  →  Descript (Studio Sound, fillers, pauses)  →  MP4 + subtitles  →  loudness + QA  →  YouTube
```

The status of every event is on this page's **Factory logs** tab - it updates live, every minute. The technical details live in `factory/README.md` in the
conf42 repo. When the tool changes, this manual changes with it - see **Changelog** at the bottom.

---

## 1. One-time setup on your computer

You need: a Windows PC, a Mac or Linux, about **50 GB free** for an event, Git, and Python 3.9 or newer (the setup
installs the rest: ffmpeg and LibreOffice).

1. **Get the repo** - a slim copy is enough (a few MB instead of 12 GB):

    ```
    git clone --depth 1 --filter=blob:none --sparse https://github.com/conf42/src
    cd src
    git sparse-checkout set factory _db
    ```

2. **Run the setup**, once:

    - **Windows:** double-click `factory\setup.cmd`
    - **Mac / Linux:** `bash factory/setup.sh`

    It asks for a name for your computer and a **Descript API token**: in Descript go to **Settings → API tokens →
    Create** (the team's Descript account). The token stays on your computer, never in git. It puts a
    **Conf42 factory** launcher on your Desktop, checks the machine and opens the app.

3. To push the status page and claim events (so two people never process the same one), you need to be signed in to
    GitHub on that computer (`gh auth login`). Without it everything works, but only on your machine.

**Start the app:** double-click **Conf42 factory** on your Desktop. It opens http://localhost:8042.

Health check any time: `python -m factory doctor` from the `factory` folder (with the repo's `env`).

---

## 2. Process an event, step by step

Each event has a short name - its `short_url`, e.g. `devsecops2026` or `featureflags2026` (the end of its conf42.com
address).

### Step 1 - Get the videos

Speakers upload their videos (and decks) to the event's Google Drive folder, shared as "anyone with the link".
Copy that folder's link, then from the `factory` folder:

```
../env/bin/python -m factory drive featureflags2026 https://drive.google.com/drive/folders/<folder id>
```

(Windows: `..\env\Scripts\python`.)

The factory lists the folder, downloads only what is new or changed, matches every video to its talk and starts the
whole run. The link is remembered: next time just `... factory drive featureflags2026`.

No Drive link? Download the folder as zip(s) and use the app (step 2) or
`python -m factory run featureflags2026 C:\Users\you\Downloads\drive-download-*.zip`.

### Step 2 - Watch it run

In the app, pick the event. You see:

- every talk with its steps - **render → upload → edit → publish → download → srt → proofread → chapters → loudness → QA** - and
    what it is doing right now ("uploading 45% of 1.2 GB", "Descript is busy, waiting in line");

- **NOT MATCHED** files - videos whose name matches no speaker. Rename the file to the speaker's name as on the site
    and run again;

- **No video yet** - talks with nothing uploaded. Normal for a remote conference; chase those speakers.

You can close the app - the run continues in the background. **Start / resume** in the app (re)starts the run; finished steps
are never redone.

What Descript does to every talk: **Studio Sound 80%**, limiter, volume, filler words removed, pauses over 2 s
shortened to 1 s. Then the factory sets YouTube's loudness and trims the video to the first and last word.

Before any of that, the **health check** looks at every video on your computer:

- sound on only one channel (or two channels cancelling each other out) - **fixed** automatically;
- the speaker clicking around, the desktop before the slides, "stop sharing" at the end - **cut off** automatically
    (up to 2 minutes at each end), unless the speaker is talking over it;
- no sound track, muted sound, or almost no sound - the talk **stops here** and is not sent to Descript: it needs a
    new video from the speaker.

### Step 3 - Check the results

When a talk shows **QA** done, look at its flags:

- **loudness off** or **the edit removed more than 25%** - watch it;
- **setup on screen ... the speaker talks over it - not cut** (Health) or **picture changes in the first 12 seconds -
    check the start** (QA) - the speaker's desktop or OBS is still in the video because they talk over it. Watch the
    start / end and trim by hand if needed;
- **Health failed: needs a new video** - no sound, muted, or almost no sound. Ask the speaker for a new upload.

The finished videos are in the event's folder, `Desktop/video factory - <event>/final videos for YouTube/`, named
`<speakers> - Conf42 <Event> <Year>.mp4`. Subtitles are in the event folder's `srt/`.

**Transcripts are proofread before they go to the site.** Descript transcribes well but knows nothing about software
engineering: "CON forty-two" for Conf42, "future flags" in a feature flags talk, "L LMS". The **proofread** step fixes
that: first a short list of sure-fire fixes (`factory/glossary.yml` - add a line when the same mistake shows up twice),
then Claude reads the whole transcript with the talk's title, abstract and speakers and fixes misheard words only
(never the speaker's grammar, never the timing). Each fix is listed in `srt/proofread/`, and Descript's original stays
in `srt/descript/`. It needs Claude Code on the computer (the **With Claude** tab's setup); without it only the list
is applied, the step shows "glossary only", and the next run tries Claude again before shipping.

### Step 4 - Slides

Decks from the Drive folder are matched to the talks like the videos, converted to PDF, renamed for the site and
compressed under 5 MB. They are in the event folder's `slides/`. Only decks: `python -m factory slides <short_url>`.

### Step 5 - YouTube

The app's **YouTube items** button (or `python -m factory chapters <short_url>`) writes `YouTube items.txt` in the
event folder: per talk the **title** (`<short title> | <speakers> | Conf42 <Event> <YEAR>`, at most 100 characters; the event named the way earlier
editions' YouTube titles did it, e.g. `Conf42 Prompt 2026`) and
the **description** (abstract link, event, CFP, WhatsApp, chapters). The thumbnails are on the event's teasers page:
`conf42.com/<event>/teasers#thumbnails`.

### Step 6 - A speaker uploads a new version

Run `drive <short_url>` again: a video uploaded after its talk was finished is flagged **newer video on Drive - redo**,
downloaded, and the talk is done again from scratch. The old finished video moves to `out/replaced/` (kept).
Redo one talk with the video it has: `python -m factory redo <short_url> "<speaker>"`.

### Step 7 - Share progress

**Publish to conf42.com/factory** in the app updates this page's **Factory logs** tab. Runs also publish by themselves:
whenever a talk finishes (at most every 20 minutes) and at the end of the run.

---

## 3. When something goes wrong

| What you see | What to do |
|---|---|
| A talk **failed** | Press **Retry** (it was already retried 3 times automatically). |
| **Not started: this event is running on another computer** | Someone else is processing it. If that computer is really off, Shift + click **Start / resume** to take over. |
| **EDITS PAUSED** | An edit cost unusually many credits, or its report mentioned other talks. Check the talk in Descript; if it's fine: `python -m factory unpause <short_url>`, then **Start / resume**. |
| Descript says **402** | Out of Descript credits or media minutes. Top up, then **Start / resume** - nothing is paid twice. |
| **NOT MATCHED** video | Rename it to the speaker's name as on the site (`Name1` or `Name1 & Name2`), run again. |
| Descript seems stuck ("waiting in line") | Descript runs one job per project at a time - talks take turns. A job left over from a stopped run is cancelled at the next **Start / resume**. |
| The app doesn't open | Double-click the launcher again; then `python -m factory doctor`. |

**One computer per event** - the factory claims each event so a second computer refuses to start it.

---

## 4. Where things are

One folder per conference on the Desktop of the computer that runs the event, e.g.
`Desktop/video factory - Conf42 Prompt Engineering 2026/`, so several events can run side by side:

| Folder / file | What's in it |
|---|---|
| `in/` | the speakers' videos, renamed to the speakers |
| `out/_descript/` | Descript's downloads (not for YouTube) |
| `srt/` | subtitles, named for the site, proofread (`descript/`: Descript's originals, `proofread/`: every fix) |
| `slides/` | decks ready for the site |
| `YouTube items.txt` | titles, descriptions, chapters |
| `state.json` | progress of every step |
| `final videos for YouTube/` | the finished videos of this event |

In the conf42 repo, `_db/factory_runs/<event>/LAUNCHES.md` lists every launch of the event, newest first: which
computer, what it fetched, which talks it did, what went to the site. Both computers write to it, so it shows what
the other one did.


---

## Changelog

- **2026-12-07** - **Old videos get a golden bin.** When a redone talk goes up as a new video, the old one (still on
  YouTube until you delete it in Studio) gets a golden bin as its thumbnail, so every video to remove is easy to spot.
  The pass log names it; videos already redone got the bin too. Same in the LIVE factory.
- **2026-12-05** - **A returning speaker's video gets its abstract link.** A video that went up while its speaker was
  off the lineup has no "Read the abstract" line, because there was no talk page to link to yet. Once the speaker is
  back, the factory puts that line at the top of the video's description by itself, keeping anything edited by hand.
- **2026-12-04** - **A late video brings the speaker back.** A speaker who was cut from the lineup and then uploads
  gets their row in Excels_for_WWW back with the YouTube link, and the talk page returns to the site. The talk joins
  its old track, or the closest one when that is gone or full: a track never goes over 6 talks and no track is
  started for one talk. When every track is full, the factory page says so instead. A talk that was cut after its
  video was already out stays cut. A cut speaker who types their name in the recorder is now recognised, and the same
  video sent twice (recorder and Manual upload) is not made twice. Needs version 12 of the Conf42 upload script.
- **2026-12-03** - Zoom in, and branding in post (`factory/zoom.py`, `factory/framing.py`). A speaker who shares a
  browser tab or a window instead of the slideshow used to get tabs, the address bar and dark pillars on every
  slide. Now, for a deck rebuilt from the shared screen, each slide is cut to the slide itself; and before a talk
  goes to Descript its video gets the same: the overlay's window is cut to the slide, enlarged to fill it, and the
  overlay laid back on top (camera and sound untouched). A recording with no overlay at all (a plain Zoom or
  screen recording) is made a little smaller and set into the event's "No facecam or no slides" overlay, bars cut
  off first. The cut comes from the pictures (what never changes around the slides, up to the straight lines), it
  must hold for nearly the whole talk, and Claude confirms on a contact sheet that what falls outside is furniture
  and not part of the deck's design; a recording with a frame of its own is left alone. The original video is
  never touched (the new picture is `mp4/<talk>.framed.mp4`); what was done is in the talk's state (`framing`).
  Off with settings `framing: false`. By hand: `python -m factory zoom <deck.pdf>` and
  `python -m factory framing <video> <short_url>`. Uma Mukkara's Chaos 2026 deck was fixed this way (deck only -
  his video is already out).
- **2026-12-03** - Three loose ends from the day's review. A deck the factory has to open to see whose it is
  is now opened once: what it said is remembered (`_db/factory_runs/deck_reads.json`, no file names in it) until
  the file or the lineup changes, instead of being downloaded again on every pass. The old per-event upload
  folders get the same first-slide matching as the Manual upload folder: a deck that names no speaker is opened,
  and the video called like it goes with it. A talk uploaded again through conf42.com/record whose new video is
  under 60 % of the old one's length still ships, with a flag ("much shorter than the one it replaces").
- **2026-12-03** - Found while checking the day's changes: the cloud's setup sat for half an hour when the
  LibreOffice download was slow, and held the queue. The install now gives up after 6 minutes and the pass goes
  on. On such a pass a PowerPoint deck is left in its folder (not fetched and forgotten) and the next pass with
  a converter takes it.
- **2026-12-03** - **Every video ships.** Marek: "always ship all videos, ask for forgiveness not permission". A doubt
  no longer makes an upload wait: rehearsal or the real take (the newest is taken), which conference (it ships
  where it was recorded), whose talk the deck is, Claude unsure - all ship, each with a flag on the factory
  page to check afterwards. Only two things still wait, because there is nowhere to ship them: a speaker who
  is on no lineup at all, and a recording whose wrong conference overlay could not be swapped. After a talk is
  made again, the old YouTube video gets a plain video frame as its thumbnail (in Studio, by hand - the API
  cannot take a thumbnail off), so the one to delete is easy to spot.
- **2026-12-03** - Three fixes from the Chaos Engineering 2026 day. **Clips on slides:** a PowerPoint deck with videos
  on its slides is converted without them (a 189 MB deck became a 181 MB PDF that the site's repo refused, and
  the pass's other decks with it; now 0.4 MB, every page kept). **A deck over 95 MB** is left out with a note and
  the other decks still ship. **Thumbnails** that were not drawn yet when a video went up (a talk added on the
  day) are looked for again every pass; before, only a thumbnail YouTube had refused was tried again.
- **2026-12-03** - **A talk uploaded again ships by itself.** Before, a new version of a talk that was already made
  waited for a yes. Now the factory compares it with the file the talk was made from: the exact same file
  changes nothing, any other file is made again (from the newest upload when there are several) and replaces the
  video on YouTube. A redo spends Descript credits.
- **2026-12-03** - **PowerPoint decks are converted in the cloud** (LibreOffice Impress is installed in each pass), so a
  `.pptx` deck reaches the site as a PDF like on a PC. **A newer video of a finished talk** from the Manual upload
  folder can be accepted: tell Claude "ship <speaker>'s new version" (`cloud.redo_newer`), the next pass takes
  exactly that upload and does the talk again.
- **2026-12-03** - **The factory now reads the deck when a name is not enough.**
  - *Manual upload folder:* a file whose name does not say whose it is gets opened. The first slide is compared
    with the titles and abstracts of every talk, the purged ones too. A video called like that deck goes with it.
    What it matched this way is listed on the status page under "matched by what is in the file".
  - *Wrong name picked in the recorder:* if the deck is clearly another speaker's talk, the upload is moved to
    that talk and flagged for a look. A title that drifted is normal and changes nothing.
  - *Titles follow the deck:* when the first slide carries a newer wording of the title, the Title cell in
    Excels_for_WWW is updated (the old title stays in the cell's note) and the site follows. A cell somebody
    edited meanwhile is left alone. Needs version 11 of the Conf42 upload script.
- **2026-12-03** - Manual upload folder: more file names find their talk. A duo named by first names only
  (`Nishant_Aishwarya_Chaos2026-Conf42.mp4`), a short conference tag (`Chaos-2026`, `Chaos2026`, `chaos2026`), a
  speaker on two lineups whose file carries the talk's title (4+ words in a row), and a deck called like its talk
  (`Trust Me Bro?.pdf`). Before, these were only listed as "left" on the status page: three Chaos Engineering 2026
  talks and four decks sat in the folder past the event day. `events.match` / `events.title_run`,
  `cloud.manual_claims` / `cloud._tagged`; tests in `tests/test_sources.py`. Still left for a person: a file that
  names nobody and no talk (`Conf42_December_2026_Slides.pdf`).
- **2026-11-30** - **Conf42 has its own YouTube allowance.** YouTube limits how much each Google Cloud project may
  do per day. The SREday/LLMday/PLATFORMday factory was signing in with Conf42's project, used the day's allowance
  up first, and Conf42 videos went up without their thumbnail, captions and playlist place. Conf42 now uploads
  through its own project (conf42-youtube-uploads) and refuses any other; the in-person brands keep theirs. Missing
  thumbnails, captions and playlist places are filled in by the next pass, as always.

- **2026-11-29** - **One look for every overlay.** Recordings of the same event came out with slightly different
  tints: the picture was the same, but browsers label its colours differently (one says "BT.709", the next "sRGB"),
  and editors and players that read the label show it differently. The factory now gives every recorder file the
  same label before it goes to Descript. The picture itself is not touched. Talks made before today keep their look.

- **2026-11-29** - **A demo clip inside a talk.** When a speaker sends the demo as its own clip and says where it
  goes, tell Claude *"put <speaker>'s demo in after slide N"*. Claude adds quiet room sound to a silent clip and the
  factory puts it into the finished video after the edit, moves the transcript and the chapters, and flags the talk
  "check the join". Descript never sees the clip (it would cut a part with no words).

- **2026-11-29** - **Two speaker reports, four fixes.** (1) The recorder no longer pauses when the microphone goes
  quiet: a microphone with a noise gate or noise cancelling is silent between sentences, and every thinking pause
  stopped the recording. It now pauses only when the microphone is really gone (unplugged, Bluetooth lost); a long
  silence is a warning. (2) A recording whose only fault is a moment of sound stamped out of order is repaired, not
  rejected as corrupt. (3) When a speaker sends an extra clip next to the talk (a demo with no sound, a much shorter
  video), it no longer replaces the talk: it is set aside and the factory page says so. (4) In the recorder, **Screen**
  can be picked while recording even when nothing was shared before - Chrome's picker opens and the recording goes on.

- **2026-11-19** - **Videos go public at the kick-off**: talks uploaded before the event are private on YouTube and
  publish themselves when the website unlocks them (the kick-off, 17:00 UTC, or the event's own release time). Talks
  uploaded after the kick-off go up public straight away. Older events' videos are never changed.

- **2026-11-19** - **Factory fast track**: for a talk that must go out now, put the video (and deck) on your Desktop
  and tell Claude *"factory fast track for <event>"*. Claude finds the files, names them after the speaker and sends
  them to the cloud factory, which runs that event straight away. You don't upload to Drive; the files still land in
  the Manual upload folder, so everything stays in one place.

- **2026-11-18** - **Playlist sorted like the website**: every finished talk goes into the playlist the event page
  links (`playlist_url` in metadata.yml; only without one is it found or made by title), and every pass sorts that
  playlist in the order the event page shows the talks: keynotes, panels, then each track. Talks missing from the
  playlist are added. It does this by adding the talks in the website's order (the ones already in order stay; the
  rest are taken out and added again), so the playlist is right sorted "Manual" or "Date added (oldest)" - only
  "Date added (newest)" would show it upside down. Other videos in it stay. Off with `playlist_sort: false` under
  `youtube` in settings.yml.
  An event with no `playlist_url` gets its playlist found among the channel's playlists by title (punctuation
  ignored, e.g. "Conf42: MLOps 2026"); only when there is none is an unlisted one made. Either way its link is then
  written into the event's `playlist_url` in metadata.yml and pushed, so the website points to it. A link already
  there is never replaced. Two playlists that could both be the event's: nothing is guessed, the pass log asks for
  the playlist_url.
- **2026-11-18** - **The sheet goes to the site's CSV by itself**: every time the cloud factory writes YouTube links into
  the event's tab in Excels_for_WWW, it downloads that tab as CSV, leaves out the speakers' email column, and pushes it
  as the event's CSV in the repo (MLOPS_2026 -> `_db/MLOPS_2026.csv`), like a manual "Add files via upload". The sheet
  itself is only read: its email column stays as it is. The email column is found by its content (it has no header),
  or by a header named Email. Nothing is pushed if an email address would still be in another column, or if the tab
  lost more than half its rows. The pass log says "sheet: MLOPS_2026.csv pushed (left out: ...)". Captions that
  YouTube refused, or that never went up, are now tried again on every pass.
- **2026-11-14** - **A redone talk is updated everywhere**: when a talk is redone (a new video from the speaker), the
  new version goes up to YouTube as a new unlisted video, its link replaces the factory's earlier link in the sheet,
  and the new transcript and deck replace the old ones on the site. A link typed by hand in the sheet is still never
  touched. YouTube cannot swap a video's file, so the old video stays there until you delete it (the pass log gives
  the Studio link).
- **2026-11-13** - **YouTube links land in the sheet**: after a talk is uploaded to YouTube, the cloud factory writes
  `https://youtu.be/<id>` into the YouTube column of the event's tab in Excels_for_WWW (the tab named like the event's
  CSV, e.g. MLOPS_2026). Only an empty cell is filled: a link typed by hand is never overwritten (the pass log says
  "link not written (kept: ...)"). The test talk is skipped. Needs version 7 of the "Conf42 upload" script.
- **2026-11-13** - **Old upload folders in the cloud factory**: an event whose speakers got the earlier Drive folder
  link (Talks + Slides subfolders) is listed in `settings.yml` under `cloud_drive_folders` (MLOps 2026 is). The daily
  pass and "Run workflow" then read that folder too: videos and decks are matched by the speaker's name in the file
  name and go through the same loop, up to the unlisted YouTube video. A talk that also came through conf42.com/record
  uses the recorder's upload; a new version of a talk that is already edited is flagged, never redone by itself; a file
  with no speaker's name in it is listed in the pass summary and left alone. Nothing in the folder is moved or deleted.
- **2026-11-13** - **Test talk**: every event has a hidden talk called "Factory Test". To try the whole loop, record at
  conf42.com/record under a name that is not on the lineup (it is put on hold as unmatched), then run
  `python -m factory release <short_url> <folder id> test` and push. The next pass edits it in Descript and uploads it
  to YouTube unlisted with "[TEST]" in the title - no transcript or deck goes to the site and it stays out of the
  playlist. It spends Descript credits like a real talk.
- **2026-11-05** - **Launch log**: every run adds a few lines to `_db/factory_runs/<event>/LAUNCHES.md` - computer,
  Drive fetch, talks done or failed, transcripts and decks shipped, the Descript project's size. When a second computer
  picks up an event, it no longer downloads the videos of talks that are already finished.
- **2026-10-31** - A talk dropped from the event spreadsheet keeps everything once its video exists: a late upload
  still matches, and it gets its YouTube items, transcript and slides like any other talk. The video counts more
  than the spreadsheet. (No talk page on the site for it, so its YouTube description has no "Read the abstract" link.)
- **2026-10-29** - Transcripts are proofread between Descript and the site: a glossary of sure-fire fixes plus Claude
  reading each talk in context ("future flags" -> feature flags, "CON forty-two" -> Conf42). New **Proofread** step on
  the dashboard; all 2026 transcripts already on the site were proofread once.
- **2026-10-29** - Finished talks ship by themselves: transcript and slides go to the site at the end of every run
  (a deck that comes later goes with the next run).
- **2026-10-29** - YouTube titles name the event the way earlier editions did on YouTube, in words: `Conf42 Prompt
  2026`, `Conf42 Platform Eng. 2026`, `Conf42 DevSecOps 2026` - no more `PE2026` / `DSO2026`.
- **2026-10-28** - Videos from conf42.com/record are rewrapped into a plain MP4 before the upload (Descript rejects
  the recorder's crash-safe format otherwise); a speaker's "safety copy" folder is joined into one video.
- **2026-10-17** - One folder per event on the Desktop, named after the conference: `video factory - Conf42 Prompt
  Engineering 2026`, with its own `final videos for YouTube/`.
- **2026-10-17** - Starting the app while an older copy is still running replaces that copy (jobs already
  running carry on), so you never work in an out-of-date app.
- **2026-10-17** - New **Health** step before the upload: fixes sound on one channel only, cuts the speaker's setup
  (clicking around, the desktop before the slides, "stop sharing") unless they talk over it, and stops videos with no
  usable sound before they cost Descript credits.
- **2026-10-16** - **Factory logs**: an event folds into one line 24 h after its release (click to open it); the top says
  which upcoming Conf42 event the factory is ready for, or what it is working on.
- **2026-10-16** - Tabs renamed and reordered: **Run with Claude** (first), **No Claude, manual**, **Factory logs**.
- **2026-10-16** - New **With Claude** tab: run the factory by talking to Claude Code (the conf42-factory skill comes
  with the conf42 repo).
- **2026-10-16** - This page asks for the team password once per device (ask Mark).
- **2026-10-16** - The Factory tab updates live (every minute), no need to wait for the site to rebuild.
- **2026-10-16** - The page has two tabs: **Manual** (this) and **Factory** (the status of the runs).
- **2026-10-16** - First version of this manual. `unpause` command added for paused edits.
