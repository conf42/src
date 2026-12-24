# Most of DevSecOps happens outside the pipeline

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/devsecops-outside-the-pipeline

In short: Tanya Janca (We Hack Purple) at Conf42 DevSecOps 2023 on AppSec goals you can reach without touching CI/CD, from inventory to incident response

Ask an AppSec team what their DevSecOps program is and too many will say they bought $100,000 of tools and put them all in the pipeline. Tanya Janca, Founder of We Hack Purple and author of Alice and Bob Learn Application Security, used her Conf42 DevSecOps 2023 talk to argue that this is the smallest part of the job. Her definition: DevSecOps is AppSec plus DevOps, and most AppSec program goals can be met without touching the pipeline at all.

## What does DevSecOps mean to her?

Janca does a quick 101 on CI/CD first (integration, delivery, and the rarer continuous deployment), then frames everything around the three ways of DevOps: efficiency of the whole system, fast and accurate feedback to the right person, and continuous learning. She adds the accuracy part on purpose, because security tools get that part wrong a lot.

Pipelines serve the first two ways well. But she learned the limits the hard way on an open source project, where she planned to run 100 tools and a teammate asked whether he could please write some code. "But if you put every single thing into the pipeline, your developers will not want to be friends with you anymore," Tanya Janca said at Conf42 DevSecOps 2023.

## Goal one: you can't protect what you don't know you have

Inventory comes first in most AppSec programs, and none of it needs CI/CD. Scrape domains, put network agents on servers, run Nmap and scan for open ports, look at your cloud's PaaS and IaaS, scrape your code repositories, or buy one of the newer tools that discover apps on-prem and in the cloud. If an app isn't in your inventory, it is unlikely to be in a pipeline either.

## Find bugs where they are cheapest

She wants bugs found in written code, running code and third-party code, and from as far left as possible. That means the IDE for some checks, scans the moment code is committed, weekly scheduled scans of dependencies, and dynamic scans that run overnight so they don't hog resources during the day.

Her rule for what does belong in the pipeline is practical. Tools with false positives shouldn't go there. Anything that takes six hours, or even 16 minutes, shouldn't go there. And continuous scanning catches what a pipeline misses when nobody runs it for weeks because the team is off touring the hostels of Europe.

## Knowledge, education and tools for developers

The third way of DevOps is learning, and Janca maps a lot of AppSec onto it: reference materials, an advocacy program, a security champions program with one person per dev team, lunch and learns, time reserved in calendars for learning. Then hand developers the tools directly: static analysis, secret scanning, linting, software composition analysis, IDE plugins and security unit tests, most of which work before the code even compiles.

## A secure SDLC, not a secure build step

The bit that frustrates her most is teams that stop at the build. What about standard security requirements for every API, web app or serverless project? A secure coding guideline, and teaching it? Threat modelling in design, pen tests in testing, an AppSec person assigned to the project team, a sprint dedicated only to security? Automated tools are notoriously bad at business logic flaws, and red teams, pen testers and chaos exercises have no business touching your pipeline.

## Incident response and metrics close the loop

Incident response should be a trained team that understands AppSec, with a process, access to the inventory from goal one, read-only access to repos, and post-mortems. Metrics should drive the program: review all tool output every three months, try new tools on one project before rolling them out, visit other AppSec shops and learn from them.

"Appsec is not a tool that you can buy. It's not a button you can press," she said, adding that there is no check you can write either, though she would accept one.

## Who should watch?

Security people building or rescuing an AppSec program, and DevOps engineers who are tired of being handed one more blocking scanner. Janca is funny and fast; expect a lot of ideas, no demo. She also runs a Monday mentoring-matching hashtag and points to her free We Hack Purple community at the end.

## Related Conf42 talks

- Gene Gotimer on [ten ways to doom your DevSecOps](https://www.conf42.com/DevSecOps_2023_Gene_Gotimer_doom_devsecops), also at Conf42 DevSecOps 2023.
- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development), same event.
- Sven Ruppert on [quick wins in DevSecOps](https://www.conf42.com/DevSecOps_2021_Sven_Ruppert_Quick_Wins_DevSecOps) at Conf42 DevSecOps 2021.

[Watch Tanya Janca's talk](https://www.conf42.com/DevSecOps_2023_Tanya_Janca_more_than_pipelines)

[Watch the talk on YouTube](https://youtu.be/wUoZ4OK7yEM).

## Watch the talk

[DevSecOps: More Than Just Pipelines](https://www.conf42.com/DevSecOps_2023_Tanya_Janca_more_than_pipelines) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
