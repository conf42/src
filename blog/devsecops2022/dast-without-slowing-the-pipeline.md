# Most of your DAST scan doesn't belong in the release pipeline

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/dast-without-slowing-the-pipeline

In short: Tanya Janca (We Hack Purple) at Conf42 DevSecOps 2022 on adding DAST to CI/CD by scanning only what matters there and running the rest elsewhere

The fastest way to lose friends on a DevOps team is to drop a full dynamic scan into their release pipeline. At Conf42 DevSecOps 2022, Tanya Janca, founder and CEO of We Hack Purple and author of *Alice and Bob Learn Application Security*, explains how to add DAST to CI/CD anyway: keep the pipeline scan small, fast and accurate, and move everything thorough and slow to places nobody is waiting on.

It's a short, practical talk, and refreshingly honest about the trade-offs. Janca works for a DAST vendor and says plainly that one tool is not enough.

## How slow is too slow?

She opens with her own war story. On the OWASP DevSlop open source project she added a dynamic scanner to the pipeline of an app that did almost nothing, and the build went to nine minutes. Her collaborator pointed out it used to take one minute. "So you added 900%," as she retells it, and that was with the scan rushed. As the app grew, so did the wait.

The lesson she took: if security wants to be allowed to run tests in a DevOps pipeline, security has to follow DevOps rules. That means accuracy (no flood of false positives), speed and automation. Her DevSecOps additions are testing from multiple angles, good relationships between security and the people who build software, and fixing bugs as early in the SDLC as possible.

## Why start with DAST at all?

Her argument for DAST as the first tool is about attackers, not tooling. A dynamic scanner pokes a running app with requests and reports what breaks, and anyone can learn to point one at your site in under an hour. Most apps on the internet have no CDN, WAF or RASP in front of them. So the bugs a DAST finds are the ones a bored stranger finds, and she'd fix those first, ahead of bugs that need a copy of the source code or weeks of effort to exploit.

## Three ways to make the pipeline scan fast

Checking every box and clicking go is fine when you're playing with the tool by hand. In a pipeline it's how you get uninvited from coffee. Instead:

- **Refine the scope with a HAR file.** Record an HTTP archive of the feature you're shipping this sprint and feed it to the scanner, which then tests only that. If QA already records Selenium sessions, reuse them.
- **Only test what worries you.** Every AppSec team has a short list of findings that must never reach production. Test for those in the release pipeline; everything else goes to a pipeline nobody waits on, or an overnight run.
- **Uncheck the tech you don't use.** A Ruby app on MongoDB doesn't need WordPress, SQL Server or Java tests. She estimates that alone buys maybe 10 or 15% - small, but every bit of speed helps.

## The rest of the scanning happens off the critical path

The talk's most useful reframe: "you don't have to put everything in a CI CD to be doing DevOps," Janca said at Conf42 DevSecOps 2022. Scheduled scans of 100% of your apps every Sunday give you a pile of reports on Monday to triage into backlogs. One-off manual scans cover cases like due diligence: she once ran a quick assessment of a company a client was about to buy, and the findings fed into renegotiating the price. Pen testers bring 20 or 30 tools and a lot of manual work, none of which you can automate into a pipeline.

She maps it onto the SDLC: security regression tests alongside unit tests, scans against the dev server or localhost, a full-blast scan or manual pen test during testing, a tuned scan in the pipeline for every release, and scheduled weekly scans in production. Running the slow, thorough stuff outside the pipeline, she argues, is more respectful of DevOps processes, not less.

## One tool is never enough

DAST is where she starts, not where she stops. She runs through the rest of the toolbox: SAST for the code your team wrote, software composition analysis for the libraries you didn't (including newer tools that check whether a known vulnerability is actually reachable), IAST from inside the running app, and secret scanners for the API keys someone committed on a Friday.

## Who should watch

Security engineers about to ask a DevOps team for pipeline time, and DevOps engineers who've been handed a scanner and a deadline. It's an approachable 101 on where DAST fits, with concrete tuning tips rather than product demos. Pentesters won't learn much new.

## Related Conf42 talks

- Tanya Janca returned a year later with [more than pipelines](https://www.conf42.com/DevSecOps_2023_Tanya_Janca_more_than_pipelines) at Conf42 DevSecOps 2023.
- Magno Logan's [software composition analysis 101](https://www.conf42.com/DevSecOps_2021_Magno_Logan_software_composition_analysis_101) covers the SCA side of the toolbox.
- Safeer C M on [open source SAST with Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep).

[Watch Tanya Janca's talk](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd)

[Watch the talk on YouTube](https://youtu.be/iMAWioCq80k).

## Watch the talk

[Adding DAST to CI/CD, Without Any Losing Friends](https://www.conf42.com/DevSecOps_2022_Tanya_Janca_dast_cicd) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
