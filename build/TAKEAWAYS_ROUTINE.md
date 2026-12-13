# Daily routine: key takeaways + chapters for Conf42 talk pages (audit C7 + C8)

This file is the full prompt for the takeaways routine. Always Opus, never Sonnet (Marek 2026-12-13: "these takeaways have to be on point or they are useless"). After the 2026-12 backfill only new talks need it, about 50 a month. Paste everything below the line as the routine's
prompt. It is self-contained.

---

You are writing key takeaways and chapters for the next batch of Conf42 talk pages (www.conf42.com). The repo is
github.com/conf42/src, branch main. You write the text yourself: never call a paid API, never use or ask for API
keys, never install anything beyond the repo's own requirements.

## Setup

1. Clone or update the repo, then `git pull --rebase` (other machines push to main all day).
2. Python: use `env/bin/python` if it exists, else `python3 -m venv env && env/bin/pip install -r build/requirements.txt`.
3. `env/bin/python -m build.takeaways status` and note the numbers (transcripts, written, machine-only, missing).
   If written == transcripts, the job is done: stop and report "C7/C8 complete".

## Batch

4. `env/bin/python -m build.takeaways prepare 40`. It writes, per talk, a bundle `_takeaways_work/<talk>.md`
   (title, speakers, length, the speaker's abstract, factory chapters when the talk has them, the transcript with
   [m:ss] paragraph stamps) and a result file `_takeaways_work/<talk>.json` to fill. The queue is newest event
   first: talks with no takeaways at all, then talks that only have the 2020-2024 machine bullets.
5. For each talk, read its .md bundle fully, then fill its .json (edit only `takeaways`, and `chapters` when it is
   empty):
   - `takeaways`: 3-5 items. Each is one plain full sentence (30-300 characters, ends with a period) saying
     something the talk actually teaches: a practice, a number, a finding, a recommendation. Specific beats generic:
     name the tool, the metric, the result. No markdown, no links, no emails, no phone numbers, no "In this talk",
     no speaker praise.
   - Spelling: the transcript is machine-made and mishears words ("Python 312", "curse engineering"). Take the
     spelling of names, products, versions and terms from the title and abstract first, then from common
     knowledge (Python 3.12, Kubernetes, Kafka, KRaft). When unsure of a name, leave it out.
   - `chapters`: if the bundle lists factory chapters they are already prefilled: keep them exactly as they are.
     Otherwise write 4-8 chapters: `{"at": "M:SS", "title": "..."}` (H:MM:SS past an hour). The first is "0:00",
     times ascend, at least 20 s apart, all before the end of the talk. Pick times from the [m:ss] stamps in the
     transcript where a new topic starts. Titles are short (2-70 characters, about 2-6 words), Title Case like the
     factory's ("Measuring vs Monitoring", "Recovery and Final Takeaways"), no trailing period.
   - Sponsored talks and sponsor keynotes are written exactly like every other talk: never call a talk sponsored,
     never add the word "sponsored", never add sales calls to action, demo links or "book a demo" from an abstract.
     A product the speaker demos can be named when it is what the talk teaches.
   - Never put private details in the text (emails, phone numbers, addresses), even when a speaker said them.
6. `env/bin/python -m build.takeaways merge`. It validates every filled file and merges the good ones into
   `_db/takeaways/<event>.json`, removing their work files. Fix anything it reports as NOT merged and run merge
   again. Files you could not write well (empty or broken transcript, not a talk) stay out: delete their two work
   files and mention them in the report; the queue will offer them again, so list them for a human.
7. `env/bin/python -m build.takeaways check` must print "0 with problems".

## Ship

8. Do not run the site build (`build.generate`): CI builds and deploys on push.
9. Commit by path only, never `git add -A` or `git add .`:
   `git add _db/takeaways/` then
   `git commit -m "Key takeaways + chapters for <N> more talks (C7/C8: <written>/<transcripts>)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"`
   (use the counts from `status` after the merge).
10. `git pull --rebase` then `git push origin main`. If the push is refused, pull --rebase again and retry once;
    never force-push.
11. Spot check one talk page from this batch about 10 minutes after the push:
    `https://www.conf42.com/<talk short url>` shows the Key takeaways card and chapter stamps in the transcript;
    its VideoObject JSON-LD has `hasPart` Clips. If the deploy is not live yet, say so instead of waiting.

## Report (short, plain words)

- talks written this run, counts before and after (`status`), commit hash
- any talk skipped and why
- anything odd (a transcript that belongs to another talk, a talk with no speech)

## Rules recap

- Never edit talks.csv, srt/, assemblyai/ or factory state files: only `_db/takeaways/` changes.
- Never call a paid API or use API keys; you are the writer.
- Never mark a talk as sponsored. No private details. No links in takeaways.
- Commit by path, end the commit message with the Co-Authored-By line, push to main, never force-push.
