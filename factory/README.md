# factory - Conf42 talk videos and slides, from the Drive download to finished files

> **Team manual:** `MANUAL.md` next to this file is the step-by-step guide for the team, published unlisted at conf42.com/factory (noindex, not in the sitemap). **Whenever the factory changes in a way the team would notice (a step, a button, a setting, a fix), update MANUAL.md and its Changelog in the same commit.**

Conf42 talk videos, from the Google Drive download to finished, YouTube-ready files on the Desktop:

```
Drive zips  ->  unzip + match to speakers  ->  Descript (upload, AI edit, publish)  ->  MP4 + SRT  ->  proofread  ->  loudness  ->  QA
```

Per talk:

1. **Match** the video to its talk in `_db/<EVENT>.csv` and rename it to the speaker(s) exactly as on the site
   (`Name1` or `Name1 & Name2`). Files that match nobody are never guessed; they are listed as "not matched".
2. **Health check**, locally before the upload, so a broken talk never costs Descript credits (`media.health`):
   sound on only one channel (or two channels cancelling out) is fixed; no sound track, muted sound or sound in under
   15 % of the video stops the talk (not uploaded, "needs a new video from the speaker"); setup junk at the start and
   end - clicking around, the desktop before the slides, "stop sharing" - is cut off, up to 2 min at each end, unless
   the speaker talks over it (then it is only flagged). The cut is one encode from the original file
   (`mp4/<speakers>.health.mp4`). Settings: `health_*`.
   Before that, the source is rendered to a lean MP4. A **conf42.com/record** recording is a fragmented MP4 (it stays
   playable if the laptop dies), and Descript's import rejects it as "invalid or unsupported media content"
   (Mohit Upadhyay 2026-10-26, Kevin Brown 2026-10-28). It is already lean, so when the render is not smaller it is
   **rewrapped** into a plain MP4 instead (`media.remux`, no re-encode, under a second). A speaker who sends only the
   recorder's `<Name> - safety copy/part 001.mp4 …` folder (a recording that never reached Stop) gets the parts joined
   into `<Name> (recovered).mp4`, the way the recorder's Rebuild button does it; when `<Name>.mp4` is there too, the
   parts are not downloaded.
3. **Upload** to one Descript project per event, named from `settings.yml` (`Conf42 DevSecOps 2026`), one composition per talk.
4. **Edit** with Descript's AI editor: Studio Sound 80%, limiter, volume 300%, filler words removed, word gaps over 2s cut to 1s.
5. **Publish** (unlisted) at the largest size not above the source or `max_resolution`, and **download** the MP4.
6. **SRT** transcript, named `<short_url>_<Name1>.srt`, which is what the site expects in `src/srt/`.
6b. **Proofread** (Marek 2026-10-29): Descript knows no software engineering ("CON forty-two", "future flags" in a
   feature flags talk, "L LMS"). `glossary.yml` fixes the sure-fire ones, then Claude (Claude Code CLI, `claude -p`, no
   tools, the machine's login - no API key) reads the transcript with the talk's title, abstract, keywords and speakers
   and returns misheard words only as `{cue, from, to}`; a fix whose words aren't in that cue is dropped, and only cue
   text changes, never timings. Descript's original: `srt/descript/`, the fixes: `srt/proofread/<file>.json`. Without
   the CLI the glossary fixes stand and the step is "partial"; `ship` proofreads every finished talk that missed it (or
   got glossary only) before copying. `python -m factory proofread <short_url> ["<speaker>"]` does the transcripts
   already in `src/srt/` and commits them. Settings: `proofread_*`. Code: `factory/proofread.py`.
7. **Loudness**: ffmpeg measures each video and sets it to YouTube's level (-14 LUFS, true peak -1.5 dB).
   The video stream is copied, so there's no quality loss. In the same pass the video is **trimmed to the speech**:
   it starts 0.3 s before the first word and ends 1 s after the last one (from the transcript). The SRT and the
   chapters move with it. Settings: `trim_to_speech`, `trim_lead_seconds`, `trim_tail_seconds`.
8. **QA** measures the result and flags talks whose loudness is off or where the edit cut too much. It also flags a
   talk whose picture changes in its first 12 seconds ("check the start"). That is usually the speaker's OBS or
   desktop before the slides that the health check left in because the speaker talks over it.

Each event has its own folder on the Desktop, named after the conference so several can run side by side:
`Desktop\video factory - Conf42 Prompt Engineering 2026\` (`event_folder` in settings.yml; folders from before
2026-10-17, `Desktop\talk-factory\<short_url>\`, are still found). Its finished videos go to its own
`final videos for YouTube\`, named
`<speakers> - Conf42 <Event> <Year>.mp4` (the dashboard's "Final videos for YouTube" button opens it; `final_folder` in
settings.yml). Everything else in that folder:

- `out\_descript\`: Descript's downloads, before the loudness pass (not for YouTube).
- `srt\`: transcripts.
- `in\`: renamed source videos.
- `slides\`: any decks that were in the zips.
- `state.json`: the progress of every step.

A run can be stopped and started again at any time. Finished steps are skipped, and a failed talk is retried on its own.

**New versions on Drive** (Marek 2026-10-13): a speaker who uploads a corrected video gets their talk done again.
- `python -m factory drive-check <short_url> listing.json` compares the event's Drive folder (a JSON list of its files:
  title, id, createdTime, modifiedTime, fileSize, mimeType, as Claude's Drive connector or the Drive API returns them)
  with the factory's passes. A video uploaded after its talk last finished is flagged "newer video on Drive - redo" on
  the dashboard; talks never processed are listed as NEW.
- Passing the new file to `match` / `run` redoes the talk from scratch: the new video replaces the source, the old
  Descript composition is never reused, and the old finished video moves to `<event>/out/replaced/` (kept). A file
  the talk already had (same size as any earlier version) is a duplicate and is dropped.
- `python -m factory redo <short_url> "<speaker(s)>"` redoes one talk with its current video.

## Use

- **App:** double-click `run.cmd` and it opens http://localhost:8042. Pick the event and press Start. The app shows per-talk progress and has Retry, Settings, Open folder and "Publish status" buttons. Publish status updates the hidden page `conf42.com/factory`.
- **Command line** (from this folder, with the site venv and `PYTHONUTF8=1`):

  ```
  ..\env\Scripts\python -m factory match  devsecops2026 C:\Users\<you>\Desktop\drive-download-*.zip
  ..\env\Scripts\python -m factory run    devsecops2026
  ..\env\Scripts\python -m factory status devsecops2026
  ..\env\Scripts\python -m factory retry  devsecops2026 "Emmy Eide"
  ```

- **Watching it:** the app's "Right now" box shows whether a factory run is alive (process + last activity), every Descript job of the event's project with its progress bar (upload, edit, publish, mapped to talk names), the AI credits paid so far, and a link to the project in Descript. Running steps show their live label in the talk table ("uploading 45% of 1.2 GB", "Descript is busy ..."). Running `run.cmd` again when the app is already up just opens the page. conf42.com/factory shows the same table, updated every `status_publish_minutes`.
- **With Claude:** say "here are the drive videos for Conf42 DevSecOps", or share the Drive folder link, and it runs the whole loop, slides included.
- **Getting the files from Drive** (Marek 2026-10-14, "make it work every time"): the event's upload folders are shared as
  "anyone with the link", so the factory fetches them itself, with no browser, no sign-in and no zip:

  ```
  ../env/bin/python -m factory drive featureflags2026 https://drive.google.com/drive/folders/<event folder>
  ../env/bin/python -m factory drive featureflags2026        # later: the folder is remembered
  ```

  It lists the folder and its Talks / Slides subfolders (OBS overlays skipped), checks each file's size and upload time
  with a HEAD request, downloads only what is new or changed into `<event>/drive/` (sizes checked), flags the talks like
  `drive-check`, then runs `match` + `run`. Files this machine already has from an earlier zip are recognised by size and
  not downloaded again; Google Vids projects can't be downloaded and are skipped. Code: `factory/drive.py`.
  **Claude:** when Marek shares an event's Drive folder link (or says "activate the factory"), run `drive <short_url> <link>`.
  Never download through a browser.
  A file whose owner's company blocks link sharing (a Google Workspace policy, e.g. a launchdarkly.com speaker on
  2026-11-03) answers with Google's sign-in page even inside the shared folder, and doesn't show in the anonymous
  listing. The fetch skips it with "needs a Google sign-in" (`drive.NeedsSignIn`); download it by hand while signed in
  as the folder owner and pass the files to `match`/`run`, or ask the speaker to share them as "anyone with the link".

## Shipping to the site

Every run ends with `ship` (also `python -m factory ship <short_url>`): each **finished** talk's transcript goes to
`src/srt/<short_url>_<Name1>.srt` and its deck to `conf42/static/slides/<Speakers> - Conf42 <Event> <Year>.pdf` (the
repo next to `src`), committed and pushed - only new or changed files. The site links both by name, no CSV edit needed.
Decks come down from the Drive folder with the videos; a deck for a talk that is not finished waits, and one that
arrives after its talk finished goes out with the next run (Marek 2026-10-29). `ship: false` in settings.yml turns it
off. A slim clone needs `git sparse-checkout add srt` for the transcripts.

## Slides

Decks from the Drive download are matched to talks like the videos, then:
- one deck is kept per talk: a PDF wins over a PPTX, and identical duplicates are dropped
- anything that isn't a PDF is converted with LibreOffice
- the deck is renamed `<Name1>[ & <Name2>] - Conf42 <Event> <Year>.pdf`, the name the site's Slides column and `static/slides` use
- every deck over `slides_max_mb` (5) is compressed; the page count is checked and the original kept in `slides originals`

`python -m factory slides <short_url> [zip ...]` runs just this step.

## Rate limits and credits

Talks are uploaded in alphabetical order (speaker names), so every Descript project lists its talks A-Z. A talk waits for the
names before it to finish uploading; one that fails drops out of the order instead of holding up the rest.

Descript runs ONE job per project at a time; anything else gets 429 "A job is already running for this project". The client waits and retries for up to an hour, so talks simply take turns. An upload that died with a stopped run keeps its import job waiting forever and blocks the project: every run starts by cancelling those (`DELETE /jobs/<id>`).

The edit prompt names the talk's composition (`{composition}`). Without that, "apply to all clips" made the AI editor re-edit every talk in the project (48 credits instead of ~8). As a safety net, an edit costing more than `max_edit_credits` pauses all further edits (`edits_paused` in state.json).
Edits also pause when one strays into another talk: an already-edited talk's composition changed length during the edit (checked in Descript), or the edit report names another talk in a sentence that isn't a denial. Since 2026-11-03 "I didn't touch the other composition, X" no longer counts: that sentence paused a whole run for ~2.7 hours. Clear a pause with `python -m factory unpause <short_url>`.

Uploads name the media file `<Speakers>.mp4` (with the real extension). Descript reads the file type from the text after the last dot, so "Sumeet L. Ram" was rejected six times as "invalid or unsupported media content" (2026-11-03).

Nothing is paid for twice:
- a composition already in the Descript project is reused instead of uploaded again
- an edit is skipped when the ledger of paid edits (`factory\local\ledger.json`, machine-wide) lists it, or when the composition is already shorter than its media

## The cloud factory: learned from real days

`factory/cloud.py` has how a pass works; `postmortems/` has what went wrong. The short version of 2026-11-14 to 16:

- **One upload must never stop a pass.** An unpinned `faster-whisper` broke on a new PyAV and took two days of
  passes with it. Every per-upload and per-event step now catches, logs and carries on; the pass ends red. The
  workflow pins what it installs - raise a pin on purpose, after a test.
- **A red pass tells nobody.** Look at Actions > factory cloud after an event's uploads, until the status page shows it.
- **Starting and reading a pass without `gh`:** the stored git login works for the API
  (`git credential fill` -> `POST .../actions/workflows/factory-cloud.yml/dispatches`, and
  `GET .../actions/jobs/<id>/logs` for a job's log).
- **Working in this repo while a job runs in it** (a proofread, a local run): never `git pull --rebase --autostash`
  and never leave untracked copies of files that are already pushed - both break the job's own commits. Commit
  beside it with a temporary index (`GIT_INDEX_FILE`, `read-tree origin/main`, `update-index --cacheinfo`,
  `commit-tree`, `push <sha>:main`).
- **Resetting a talk by hand in `state.json`:** do what `Run.redo` does and keep its `source` name.
- **A dry run decides and shows, it never writes** (since `ca3f9a80b171`). Before that, a local `cloud --dry-run`
  left "done" records in `intake.json`.
- **YouTube gives one allowance a day** for uploads and captions together (it starts again at 08:00 UTC). Test
  anything that calls YouTube with `--dry-run` first, and never on a day with talks still to upload.

## Setup (any machine: Windows, macOS, Linux)

1. Get the repo. The full `src` history is ~12 GB; the factory needs only `factory/`, `_db/` and `metadata.yml`, so a slim
   clone takes seconds (3.5 MB) and can still push the status page and the machine lock:

   ```
   git clone --depth 1 --filter=blob:none --sparse https://github.com/conf42/src
   cd src && git sparse-checkout set factory _db
   ```
   (Add `conf42/static` next to it only if this machine ships slides.)
2. Run the one-time setup:
   - **Windows:** double-click `factory\setup.cmd`
   - **macOS / Linux:** `bash factory/setup.sh`

   It creates the Python environment, installs what is missing (ffmpeg, LibreOffice), asks for a name for this machine
   and for the Descript API token (Descript > Settings > API tokens), puts a **Conf42 factory** launcher on the Desktop,
   runs the health check and opens the dashboard.
3. Later: double-click the launcher (or `run.cmd` / `run.sh`). `python -m factory doctor` re-runs the health check;
   the dashboard shows a banner when something is off.

Where things live:
- **Descript token:** never in git (this repo is public). Windows: the user environment variable `DESCRIPT_API_TOKEN`;
  macOS/Linux: `~/.conf42-factory/descript_token` (readable by you only). An environment variable always wins.
- **Per-machine settings:** `factory/settings.local.yml` (git-ignored) overrides `settings.yml`: `machine_name`,
  `work_root` (where the event folders go; default the Desktop, OneDrive Desktops included), `render_parallel` (`auto` = up to 8 renders
  on an RTX 5090, 3 on other NVIDIA cards, Apple's media engine on Macs, 2 on CPU).
- **Work files** (videos, state, ledger of paid edits) stay on the machine that runs the event.

**One machine per event.** Descript runs one job per project and the factory cancels uploads it does not own, so two
machines on the same event would fight. Every run claims the event through `_db/factory.json` (pushed with the
status page) and a second machine refuses to start it while the first one is alive. If that machine is off, take over
with Shift+click on Start (or `python -m factory run <event> --force`); a lock nobody refreshed for 45 minutes expires.
Moving an event mid-way is safe for credits: talks already in Descript are reused, edited ones are not edited again.

**Credits and minutes:** imports use media minutes and each AI edit about 8-12 AI credits per talk; Descript answers
402 when the plan runs out. The dashboard shows this month's API usage (set `plan_ai_credits_month` /
`plan_media_minutes_month` to see what is left - Descript has no balance endpoint).

## Talks recorded together (conf42.com/record/team)

2 to 4 speakers, each at home, talk in a call; every page records its own speaker and uploads that part to
`Auto upload/_parts/<event>/<room>/take-<n>/seat-<n> (<time>)/`. `together.py` runs before the intake: once everybody's part
is in it lines them up by their clock notes (never by the call), lays them into the team layout, mixes the voices and puts
one ordinary upload into the event's folder. A missing part, a part without clock notes or a silent microphone is never
joined: it shows in the event's problems pill. For these talks framing, reslide, highlights, the health cut and the filler
words are left alone. Tests: `python factory/tests/test_together.py`. By hand: `python -m factory together <folder> <event> <out.mp4>`.

Before the join, `crosstalk.py` looks for what the call's lag did: each voice is written down on its own, Claude marks false
starts ("oh sorry, go ahead") and "can you hear me?", and the clear ones are cut from everybody's part at the same moment; a
wait over 1.5 s between two speakers becomes 0.7 s, except while a screen is shown. At most 15 s a cut and 5% of the talk.
Doubtful ones are listed, not cut. Over 10% of the speaking with two at once: the talk is held (yellow pill). Without words
or Claude nothing is cut, and the talk says so. The event's factory page lists every cut by time and kind.
Put a cut back: `python -m factory team <event> <room>/take-<n> keep 12:31`. Join a held one anyway: `... anyway`. The parts
stay on Drive, and the next pass joins them again.
