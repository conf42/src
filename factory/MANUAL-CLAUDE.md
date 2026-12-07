# Conf42 talk factory - with Claude

<p class="tag-good">Recommended!</p>

The same job as the **No Claude, manual** tab, but you talk to Claude and it runs the factory for you: it fetches the speakers'
videos from the event's Drive folder, matches them to the talks, sends them through Descript, checks the results and
writes the YouTube texts. You check the results and do the YouTube upload.

Claude knows the factory through the **conf42-factory skill** that comes with the conf42 repo, so any teammate's Claude
works the same way.

---

## 1. One-time setup

1. **Claude Code**: install it from https://claude.com/claude-code (the desktop app, or in a terminal
   `npm install -g @anthropic-ai/claude-code`) and sign in with your Claude account.
2. **The repo** - a slim copy is enough:

    ```
    git clone --depth 1 --filter=blob:none --sparse https://github.com/conf42/src
    cd src
    git sparse-checkout set factory _db .claude
    ```

3. **The factory itself**, once - run it yourself, because it asks for your Descript API token (Descript → Settings →
   API tokens), which should never go through a chat:

    - Windows: double-click `factory\setup.cmd`
    - Mac / Linux: `bash factory/setup.sh`

4. **Start Claude in the `src` folder**: open a terminal there and run `claude`. Check it with: *"Is the Conf42
   factory ready on this computer?"*

---

## 2. Process an event - what to say

| Step | Say to Claude | What happens |
|---|---|---|
| Start | *"Activate the factory for Feature Flags 2026: https://drive.google.com/drive/folders/…"* | Claude fetches the Drive folder (only new or changed files), matches every video to its talk and starts the whole run in the background. |
| Another computer ran it | *"Reactivate the factory for Cynthia: <Drive link>"* | Before anything starts, Claude reads the event's launch log (`_db/factory_runs/<event>/LAUNCHES.md`, written by the factory on every launch, on every computer) and the Descript project, and tells you what is already done. Finished talks are not downloaded again on the new computer. |
| Fast track | *"Factory fast track for MLOps"* - nothing else | For a talk that must go out now (a sponsor's video, a last-minute upload). Claude looks on your **Desktop** for the newest videos and decks, matches them to the event's speakers by name and content (asks only when it cannot tell), renames them to the speaker's name, and sends them straight from the terminal (`factory/fasttrack.sh`) to the cloud factory, which runs just that event. No Drive upload by you. Claude watches the run and gives you the YouTube link. |
| Watch | *"How is it going?"* - or open http://localhost:8042 | Per talk: render, upload, Descript edit, publish, download, subtitles, chapters, loudness, QA. |
| Unmatched files | Claude asks you which speaker a file belongs to | It renames it and runs it. |
| Check | *"What needs my attention?"* | Talks with QA or health flags (loudness, too much cut, setup the speaker talks over), talks that **need a new video** (no or muted sound - not sent to Descript), failed talks, and the **no video yet** follow-up list. Watch the flagged ones. |
| New upload | *"Some speakers uploaded new versions - check the Drive again."* | Claude fetches the folder again; re-uploaded talks are done again from scratch. |
| New folder | *"Activate the factory again for Prompt Engineering 2026: <new Drive link>"* | Claude switches the event to the new folder. Files it already has (same size) are not downloaded again and finished talks are not redone; only new or re-uploaded videos run. Claude checks every finished talk is still in the new folder - the old folder is no longer watched. |
| Slides | *"Prepare the slides."* | Decks matched, converted to PDF, renamed for the site, compressed. |
| YouTube | *"Write the YouTube items."* | Titles, descriptions and chapters, ready to paste. Thumbnails: conf42.com/<event>/teasers#thumbnails. You upload. |

## 3. Handy things to ask

- *"Retry Emmy Eide."* / *"Redo Girish Konda with his current video."*
- *"Edits are paused - what happened?"* - Claude reads the edit report and tells you what to check in Descript.
- *"Publish the status."* - updates the Factory logs tab of this page.
- *"Proofread the transcripts of DevOps 2026."* - Claude checks the event's transcripts on the site again and fixes misheard words.
- *"Which talks still have no video, and how many days are left?"*

## 4. What Claude won't do on its own

- Download through your browser, or ask you to download - it fetches the Drive folder itself.
- Handle your Descript token or any password.
- Take over an event another computer is running - unless you tell it that computer is off.
- Upload to YouTube.

---

**Disk full?** Claude offers to clean up junk and cache files on your drive (the Trash, app and browser caches, old
installers). It shows you what they are and how big, and deletes only what you pick. Your videos and documents are never
on the list.

## Changelog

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
  Code: `events.by_content` / `content_score` / `other_planet` / `ALIASES`, `cloud.deck_pages` / `manual_reader`,
  `intake.really` / `slide_title` / `checked_title` / `post_titles`, Apps Script action `titles` (v11, re-deploy:
  Deploy -> Manage deployments -> edit -> New version). Checked on the 86 decks of the four live events: no
  false move, 70 found by content alone. Videos without a deck beside them are still matched by name only.
- **2026-12-03** - Manual upload folder: more file names find their talk. A duo named by first names only
  (`Nishant_Aishwarya_Chaos2026-Conf42.mp4`), a short conference tag (`Chaos-2026`, `Chaos2026`, `chaos2026`), a
  speaker on two lineups whose file carries the talk's title (4+ words in a row), and a deck called like its talk
  (`Trust Me Bro?.pdf`). Before, these were only listed as "left" on the status page: three Chaos Engineering 2026
  talks and four decks sat in the folder past the event day. `events.match` / `events.title_run`,
  `cloud.manual_claims` / `cloud._tagged`; tests in `tests/test_sources.py`. Still left for a person: a file that
  names nobody and no talk (`Conf42_December_2026_Slides.pdf`).
- **2026-11-29** - Colour tags: `media.one_look` (BT.709 matrix + primaries, TV range) -> `media.retag` / the `TAG`
  arguments in `remux` write transfer = bt709 into the H.264 stream (h264_metadata) AND the file (`-color_trc`: with
  `-c copy` ffprobe reads the file's tag, so both are needed). Called from `remux`, the end of `render`, and intake's
  sound fix. Two Chaos 2026 recordings had transfer 1 vs 13 with the same pixels (overlay at 20,600 = 42,61,102 in
  both). NOT verified: that this tag is what made the finished videos look different - no pair of finished videos was
  compared. If the tint is still there, compare two finals at the same overlay pixel before changing anything else.

- **2026-11-29** - `insert.py`: a clip inside a finished talk. Recipe: (1) find the point in the RECORDING (slide
  change, in a pause) and make the two reference pictures: `python -m factory insert-refs <recording> <seconds>
  _db/factory_runs/<event>/inserts/<Name>` (commit both PNGs); (2) the clip as 1080p H.264 + AAC with sound (a silent
  one gets a quiet room-tone bed, about -53 dB mean), uploaded with `gdrive.Drive().upload` to
  `intake.Intake(d).bin("Inserts", <event>)`; (3) in state.json `talks.<k>.insert = {id, name, before, after, title}`,
  the steps publish / download / srt / proofread / loudness / qa and `trim` + `finished` removed, one entry added to
  `redone` (the new video then replaces the old one on YouTube; the old one gets the golden bin thumbnail by itself (`ytupload.bin_old`), delete it in Studio); (4) start a pass.
  `insert_step` runs after the loudness pass, on the final file: `locate` (picture match, the edit moved all times),
  `splice` (one libx264 encode), `shift_srt`, `shift_chapters` (the clip is its own chapter). No match = the talk fails.

- **2026-11-29** - Intake: `media.stamps_only` (every demux error is an out-of-order sound stamp) -> accept with
  `numbers.resync`, `prepare` re-encodes the sound (picture copied) and verifies; anything else still rejects.
  `pipeline.match`: `Run.lesser` - a second video for a talk with no sound track, or under 60 % of the talk's length,
  goes to `talks.<k>.extras` (never the source; `legacy_verdict` answers "ignore" for it, `problems` lists it);
  `source_size` / `source_name` say which version the talk is made from, so a fresh runner that fetches every version
  again does not pick by file name order. An extra that belongs inside the talk is put in by hand. Recorder: the
  dead-microphone pause needs the microphone's track to have ended (`micGone`); the worker leaves out sound packets
  stamped before the end of the last one written.

- **2026-11-19** - `schedule_sweep` after the release: a talk that missed its schedule (quota, 503) and is not public goes
  public (`YouTube.make_public`), only within 3 days of the release (older events never touched). First case: Sunil
  Gattupalle, MLOps 2026 (quota out at 16:12 UTC). Talk page behind the lock: the Conf42 thumbnail
  (`talk_thumbnail` filter), not i.ytimg (grey for a private video). Premieres: not in the YouTube API - not done.

- **2026-11-19** - Videos follow the website's release (`ytupload.release_time` = metadata `release_at`, else 17:00 UTC on
  the day - same as build/events.py): uploaded before it -> private + `publishAt` (YouTube publishes at the kick-off);
  after it -> public. `schedule_sweep` schedules earlier uploads (unlisted) while the release is ahead - past events are
  never touched. Off: `youtube.schedule: false`. First run: MLOps 2026 (22 videos, 17:00 UTC).

- **2026-11-19** - `slides.prepare`: a deck counts as already processed only when named exactly "<speakers> - <event title>.pdf".
  "Sunil Gattupalle - Harness - Conf42 MLOps 2026.pdf" ended the same way, was taken as done and never shipped
  (shipped by hand). Fast track renames: "<Speaker> - <Company> - <Event>" is fine now.

- **2026-11-19** - `sheetcsv.ship` guard: no push when any Name1 on the site is missing from the tab (was: under half the
  rows) - the factory never takes a talk off a page by itself; Marek's purges ship with `sheet_force`. Found: FF/Prompt/
  Platform 2026 tabs are purged (16/18/26 vs 31/33/39 on the site) and would have shrunk at the next pass.

- **2026-11-19** - Accents: `events.plain` (NFKD + ł ø ß đ æ œ þ ð ı ħ map) - `_norm` uses it, so "Łukasz.mp4" matches
  Lukasz (before: "ukasz"); `sheetcsv.strip` writes every `Name<N>` column in plain letters, so accents never reach
  the website (the sheet is untouched). Old CSVs are not rewritten (speaker page URLs).

- **2026-11-19** - Workflow input `sheet_force` (short_urls) -> env FACTORY_SHEET_FORCE: `sheetcsv.ship` pushes that event's
  tab even with under half the CSV's rows. For Marek's manual purge (tab keeps only shipped talks, the rest in a
  "Kopia arkusza <TAB>" copy) - first used for MLOPS_2026 (53 -> 22). The purge itself is not automated yet (Marek:
  one thing at a time).

- **2026-11-19** - Fast track hardened after a Fable review: assets go up as f00.mp4 ... (symlinks) + names.json, so
  accents/spaces survive; the workflow sweeps EVERY waiting `fasttrack-*` draft (a queued run can be dropped by the
  concurrency group; a failed one stays for the next pass), skips files already in the folder (name + size), 60 min
  cap; `Drive.upload` caps failed pieces (30), guards the status query, trusts Range only on 308, handles 0-byte
  files. fasttrack.sh checks files + 2 GiB and keeps the draft if dispatch fails (next pass takes it).

- **2026-11-19** - Upload script v9: `?list` also answers `tabs` {tab: gid} of Excels_for_WWW; `gdrive.Drive.tabs` keeps it and
  `sheetcsv.download` uses it first (the script's token comes from its hidden default Cloud project, where the Sheets
  API cannot be enabled - 403). Then the Sheets API, then `sheetcsv.GIDS` (2026 tabs) as a stopgap.

- **2026-11-19** - Fix: `sheetcsv.ship` skipped every real event without a word (events.event gives db_path absolute,
  ship wanted `_db/...`), so the sheet -> CSV push of 2026-11-18 had never run. Now relative to events.REPO, and a
  skip says so in the log. Test uses an absolute path.

- **2026-11-19** - `cloud.sheet_first`: at the start of each pass (not dry runs), before Manual upload files are matched,
  the sheet tab of every event named for the pass (or, with none named, every started event) is shipped to its
  CSV (`sheetcsv.ship`). A talk added to the sheet late (Harness sponsor talk, MLOps 2026) was left as "no speaker
  of an upcoming or recent lineup" because the CSV only followed the sheet after YouTube links.

- **2026-11-19** - **Factory fast track**: `factory/fasttrack.sh <short_url> <files>` (Mac, `gh` only - no Python deps or
  secrets on the Mac) puts the files in a draft release of conf42/src plus `names.json` (GitHub dots the spaces) and
  dispatches factory cloud with `fasttrack=<tag>`. The workflow downloads the draft, `python -m factory fasttrack-in`
  uploads each file to `cloud_manual_folder` under its real name (`gdrive.Drive.upload`, resumable 64 MB pieces),
  deletes the draft, then runs the normal pass for that event (Manual upload folder claims by speaker name). Trigger
  phrase "factory fast track <event>" - manual only, Claude never starts it unasked: Claude looks on ~/Desktop itself (newest mp4/mov + pdf/pptx), renames files to
  "<Speaker> - ... .ext" so the claim is exact, never asks for paths. Test: `tests/test_fasttrack.py`.

- **2026-11-18** - `ytupload.playlist_for` prefers metadata `playlist_url` (list=); `playlist_order` runs at the end of
  every `event()` pass: `readd_plan` on the playlist items sorted by publishedAt (date added) keeps the in-order
  prefix and removes + re-adds the rest in `site_order` (Marek's workaround: add in website order, no "Manual"
  needed; 50 + 50 units a talk). `site_order` (= build/events.py + event.html: Featured, Panel, tracks by first appearance, banished last, test
  talk never). `events._row` now keeps featured/panel/track. `tests/test_playlist.py`.
  Same day: `YouTube.playlist(title, name, year)` matches exact normalized title, else the one title with conf42 +
  name + year (several -> RuntimeError, nothing made); no `playlist_url` -> `wire_site` fills metadata.yml
  (`set_playlist_url`: empty value or missing key only) and pushes with gc.auto=0.
- **2026-11-18** - `sheetcsv.py`: after `sheet_links` writes a link (real sheet only, `post is None`), the tab is
  exported (Drive token from UPLOAD_FEED, Sheets API for the gid, `docs.google.com/.../export?format=csv&gid=`), the
  email column(s) dropped in memory, and `db_path` committed + pushed. Never writes to the sheet. Guards: an email address left in
  another column, Name1/Title/YouTube missing, fewer than half the repo's rows. Byte-identical to Drive's own CSV
  (CRLF rows, no final newline); `tests/test_sheetcsv.py` checks it on the real MLOPS_2026.csv. Same day:
  `ytupload.repair` retries captions that are False or None and falls back to the shipped `srt/` transcript.
- **2026-11-16** - After the cloud factory's first outage (postmortem: `postmortems/2026-11-15-conf42-cloud-factory.md`):
  - A talk goes up to YouTube the moment it is finished. There are two passes a day now (05:30 and 22:30 UTC).
  - The same talk in several places is normal: conf42.com/record wins over the Manual upload folder, which wins over
    an event's old folder. The Manual upload folder is read by the cloud pass.
  - A talk recorded with the wrong conference picked is moved to the right event by itself when the deck and the
    speaker both say so, and gets the right overlay. One sign only: it waits, with "which conference?".
  - A video whose owner's company blocks link sharing is fetched anyway, through the upload script's Drive access.
  - Upload folders are emptied 120 days after a conference's kick-off (ours to Drive's bin, speakers' own files out of
    the folder; anything not sorted out is listed instead). Ask *"What would the clean-up do?"* for a dry run.
  - Older videos get the site's transcript as captions, 15 a pass, never more than 50 a day, and only when the day's
    talks are out of the way. Ask *"How far are the captions?"*.
  - One broken upload no longer stops a pass; the pass ends red and its summary says what broke.

- **2026-11-13** - The cloud factory also reads old link-shared upload folders: add `<short_url>: <folder link>` under
  `cloud_drive_folders` in `settings.yml` and push (MLOps 2026 is there). Ask *"Plug this Drive folder into the cloud
  factory for <event>"*. Dry run first (Actions > factory cloud > Run workflow, dry run ticked): the summary lists
  every file as TAKE or leave, with the reason. The recorder's upload wins over the old folder for the same talk.
- **2026-11-05** - Every launch writes a short entry to `_db/factory_runs/<event>/LAUNCHES.md` (machine, command,
  Drive fetch, talks processed, ship result, Descript project count). Claude reads it plus the Descript project before
  any launch. A computer picking up an event from another one skips the videos the finished talks were made from.
- **2026-10-31** - Talks dropped from the event CSV come back from its git history while their video exists
  (matching, YouTube items, transcript, deck) - the video outranks the spreadsheet; never ask for the sheet to be fixed.
- **2026-10-29** - Transcripts are proofread before they ship: glossary fixes plus Claude reading each talk in context.
  Ask *"Proofread the transcripts of Feature Flags 2026"* to redo the ones already on the site.
- **2026-10-29** - Finished talks ship by themselves: transcript and slides go to the site at the end of every run
  (a deck that comes later goes with the next run). Ask *"Ship the transcripts and slides"* to do it right away.
- **2026-10-29** - YouTube titles name the event the way earlier editions did on YouTube, in words: `Conf42 Prompt
  2026` rather than `Conf42 PE2026`.
- **2026-10-28** - Videos from conf42.com/record (fragmented MP4, which Descript's import rejects) are rewrapped into a
  plain MP4 before the upload - no re-encode, same quality and size - so they no longer fail at the upload.
- **2026-10-28** - A speaker who sends only the recorder's "safety copy" folder (a recording that never reached Stop)
  gets the parts joined into one video, which runs like any upload.
- **2026-10-27** - A new Drive link for a running event switches its folder without redoing finished talks.
- **2026-10-27** - Drive check no longer flags a talk as "newer video" when it is the very upload the talk was
  made from (a pass done in another time zone made it look newer).
- **2026-10-17** - When the disk is low, Claude offers to clean up junk and cache files and shows you what first.
- **2026-10-17** - Each event gets its own Desktop folder named after the conference (`video factory - Conf42 Prompt
  Engineering 2026`).
- **2026-10-17** - Health check before the upload: one-channel sound fixed, setup junk cut unless the speaker talks
  over it, talks with no usable sound stopped (ask Claude *"Which talks need a new video?"*).
- **2026-10-16** - Tabs renamed and reordered: **Run with Claude** (first), **No Claude, manual**, **Factory logs**.
- **2026-10-16** - First version, with the conf42-factory skill in the conf42 repo.
