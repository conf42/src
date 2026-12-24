# LMAO, or how not to burn out on a 365-day pager

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/lmao-logs-metrics-alerts-observability

In short: Richard Lewis (3Cloud) at Conf42 Site Reliability Engineering 2022 on LMAO, logs, metrics, alerts and an observability tool, plus playbooks and drills

In his first IT job, around 2011, Richard Lewis was on call 365 days a year, 16 hours a day, with a physical pager, no remote access and no logging framework. He burned out in six months. At Conf42 Site Reliability Engineering 2022, Lewis, now a Senior DevOps Consultant at 3Cloud, turned what he and his boss built after that into a short, fast acronym for anyone carrying a pager: LMAO, for logs, metrics, alerts and an observability tool.

It is a short talk with more war stories than tooling, aimed at on-call engineers and the people who schedule them.

## What fixed the burnout?

He didn't quit; he told his boss what was wrong, and the boss listened. They added a logging framework first (log4net) and then fixed the rotation by hiring and spreading the load. The first lesson of the talk is the scheduling one.

"You can't have a person on call 24 hours a day, 365 days a year," Lewis said at Conf42 Site Reliability Engineering 2022. If you try, they leave, and they take their tribal knowledge with them.

## L and M: what happened and when

Logs and metrics answer the basic questions: what happened, how many errors, how many requests, when, and for how long. It is the briefest section; the interesting parts are about what you do with them.

## A: pages, tickets and alert fatigue

Lewis splits alerts into pages (the network is down, the website is offline) and tickets (the disk behind the website is at 80% and climbing, the e-commerce site is slow but up). Managing them well comes down to four habits: schedule people sensibly, avoid alert fatigue, collect data on the alerts you send and keep reducing them, and be careful adding new ones.

The reduction ideas are practical. If CPU alerts keep firing, look at autoscaling. If traffic rises at the same hours every day, autoscale for that. If a disk fills up, write a runbook that heals it automatically. Every alert should exist to make someone act.

## O: one dashboard, or nine

He pulls up the monitoring section of the Cloud Native Computing Foundation's product map and counts about nine products on it that he regularly recommends to clients, with the caveat that there is no single right tool, only the right tool for the cost and the moment. Two dashboards illustrate what good looks like. A New Relic one lines up policy violations, synthetic check failures and errors per minute next to deployment notes, so the first question in an incident (what did we just change?) has an answer on screen. A Grafana one embeds wiki links, documentation, an architecture diagram, service up/down history and the 200 versus 500 status codes, so whoever is on call has everything in one place.

## Playbooks: where you keep them matters

Every application should have its own playbook. His contents list: links to the observability tools for that application, its golden signals and their normal range, notes from previous outages and postmortems, the application owner's contacts, and third-party escalation paths such as cloud premium support or your payment provider.

The placement advice is the subtle bit. If the playbook lives inside a network that you reach through Azure AD and Azure AD is the thing that's down, you can't read the playbook. He prefers somewhere outside the network but still behind single sign-on: Confluence, a hosted wiki, SharePoint or a Microsoft Teams wiki.

## Practise like a tornado drill

Growing up in the US Midwest, Lewis did tornado drills at school until crouching in the hallway was muscle memory. That is his case for chaos engineering: controlled experiments that find single points of failure early and test your documentation and processes. He points to Gremlin and to Microsoft's chaos engineering service for tooling.

After real outages, run the postmortem within a day or so while memories are fresh: what went right, what went wrong, where you got lucky. He likes the Google SRE book line that the cost of failure is education. Then update the playbooks and put a revision date on them. A playbook untouched for six months means either a quiet system or an undocumented one.

## Who should watch

On-call engineers early in their career and managers who build rotations. Experienced SREs know the ideas, but the burnout story is worth sending to whoever is planning your next rotation.

## Related Conf42 talks

- Julie Gunderson on [postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies), also at Conf42 SRE 2022.
- Lisa Karlin Curtis on [how incidents level up teams](https://www.conf42.com/Site_Reliability_Engineering_2022_Lisa_Karlin_Curtis_incidents_levelup_teams).

[Watch Richard Lewis's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Richard_Lewis_lmao_outages)

[Watch the talk on YouTube](https://youtu.be/cxMG6lfwjKo).

## Watch the talk

[LMAO Helps During Outages](https://www.conf42.com/Site_Reliability_Engineering_2022_Richard_Lewis_lmao_outages) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
