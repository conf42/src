# The chaos experiment went fine until nobody could find the runbook

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-experiments-need-paperwork

In short: Yury Nino (Google) at Conf42 Chaos Engineering 2023 on a documentation framework for chaos engineering, from team charters to postmortems

A planned chaos experiment turns into a customer-facing outage, and the fix sits in a script nobody on the team knew existed. Yury Nino, Cloud Infrastructure Engineer at Google and a long-time chaos engineering advocate, opened her Conf42 Chaos Engineering 2023 talk with that story and used it to argue a point the discipline tends to skip: chaos needs its own documents, and she proposes a framework for which ones.

It is a structured, practical talk: one cautionary tale, then a checklist of documents mapped to the stages of a chaos exercise.

## How does a controlled experiment become real chaos?

The story is fictional but painfully familiar. On a Friday at 13:50, a co-host announces the exercise in the chaos engineering Slack channel. At 14:00 they run the prepared commands to unplug some network links in production while the note taker records the time. At 14:15 all looks well: evidence collected, hypothesis confirmed, recovery prepared.

At 14:30 production does not return to steady state. The chaos lead stops the experiment, but an automated recovery procedure has already brought the isolated region back online, and customers notice. The failure is in a new component with no documentation. The development team does not answer the page. After 90 minutes the team finds a document with commands to restart the new service, runs it and crosses their fingers. It works.

"Luckily, all the characters and episodes in this story are fictional," Nino said at Conf42 Chaos Engineering 2023. Her postmortem of the story: teamwork, communication channels and the experiment's isolation went well; knowledge of the automated recovery script, the unavailable dev team and the missing docs did not. First action item: a meeting between the dev and SRE teams, then document the new service.

## Why bother writing it down?

Teams tend to keep operational knowledge as nuggets passed verbally to new members, and when it is not written down, it has to be relearned painfully through trial and error - exactly what happened on that Friday. Documentation helps developers talk to each other, helps future engineers maintain the code, helps onboarding, and helps you learn from mistakes. She leans on an ACM Queue article on SRE documentation for the argument that high-quality docs keep teams from that decay as they scale.

She is explicit about scope: these are not the documents for building and operating systems, but the documents for the chaos.

## Which documents, and when?

The framework sorts documents into four stages:

- **General**: a team charter (vision, how the team operates, its top services, key principles), a production readiness review (architecture and dependencies, capacity planning, failure modes, processes and automation, external dependencies), and technical design documents. A design doc describes the system's steady state, which makes it gold for chaos engineers.
- **Before the chaos**: chaos policies (goals, what steady state means, SLOs and SLIs, outage and escalation policies), service agreements with user and internal targets, and on-call policies covering training, shifts, pager load and compensation.
- **During the chaos**: the chaos engineering design, which she calls the most important document of all - application, hypothesis, environment, duration and load, results, observability and actions. "It is like an airplane black box," she says. Next to it sit playbooks for each alert (verification, troubleshooting, escalation) and incident management documents covering hand-off, escalation, responsibilities and dashboards.
- **After the chaos**: postmortems (what went well, what didn't, lessons, prioritised action items) and reliability reports for management, with each indicator's collection method, formula, targets, data source and revision date.

The playbook is where the opening story turns. Had the engineer in it had one, Nino says, the incident could have been resolved in minutes rather than after a frantic intranet search. She also gives technical writers a role: partnering with chaos engineers on operational docs and improving the tooling around them.

## Who should watch

Teams about to run their first game day in production, SRE leads who want a checklist before they let anyone unplug anything, and anyone who has ever searched the intranet during an incident. It is a framework talk, so expect lists of sections rather than tools; pair it with a hands-on talk and you have both halves.

## Related Conf42 talks

- Yury Nino on [postmortem culture](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) at Conf42 Chaos Engineering 2020.
- Chinyere Chinekezi on [incident playbooks](https://www.conf42.com/Incident_Management_2024_Chinyere_Chinekezi_12_incident_playbooks_response) at Conf42 Incident Management 2024.
- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.

[Watch Yury Nino's talk](https://www.conf42.com/Chaos_Engineering_2023_Yury_Nino_documents_matter)

[Watch the talk on YouTube](https://youtu.be/c8umhENDV6g).

## Watch the talk

[Why Chaos Engineering Documents Matter?](https://www.conf42.com/Chaos_Engineering_2023_Yury_Nino_documents_matter) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
