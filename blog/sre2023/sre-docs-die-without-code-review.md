# Make docs part of code review, or watch your SRE playbooks rot

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/sre-docs-die-without-code-review

In short: Yury Nino (Google) at Conf42 Site Reliability Engineering 2023 on the documents SRE teams need across a service's life, and how to keep them alive

Every team has a playbook that was correct on the day it was written. At Conf42 Site Reliability Engineering 2023, Yury Nino, Cloud Infrastructure Engineer at Google Cloud, mapped the documents an SRE team needs across a service's life, from onboarding to decommissioning, and closed with the rule that keeps them from dying: if a change alters how someone has to behave, the change must include the doc update.

The talk builds on Google's "Why SRE documents matter" article and the Seeking SRE book. It is a catalogue with a point of view, useful as a checklist for any team auditing its own docs.

## Why do SRE documents matter, and why do they decay?

Nino opens with the Stack Overflow 2022 developer survey: respondents named technical documentation as the top resource for learning to code, and the same people ranked documentation as the number two challenge they face. Missing, incomplete or outdated docs hurt velocity, quality and, for SREs, reliability.

The deeper problem is tribal knowledge. Operational principles passed on verbally have to be relearned, painfully, through trial and error. And documentation competes for time. The slides put SRE operational work at 35% of the week, leaving 65% for development, and documentation has to come out of that development budget. Many engineers also suspect it won't count in a performance review or promotion case.

## What documents does a service need?

She sorts them into six groups.

**New service onboarding.** The core is the production readiness review (PRR), with documents answering pointed questions: the request flow from user to front end to back end, and which requests have different latency needs; expected traffic and growth during and after launch; single points of failure and how you survive an unavailable dependency; which manual processes remain and how they will be automated; which third-party code, data or services you depend on, and which partners depend on you. Alongside sit an SRE role document, written so developers don't equate SREs with an ops team, and an engagement model covering takeover criteria, SLO and error budget negotiation, launch and freeze criteria, status reports, staffing and roadmap planning.

**Running a service.** Service overviews (architecture, dependencies, owners, links to dashboards), playbooks with verification, troubleshooting and escalation steps for each alert, postmortems (timeline, user impact, root cause, action items), technical, escalation and on-call policies, and SLAs.

**Products SREs build.** Concept guides, quickstarts, how-tos, developer guides, codelabs, FAQ and support pages (with escalation flows and on-call info), and API references.

**Reporting service state.** A quarterly service review and presentation covering performance, sustainability, risk and production health, plus on-call tickets, postmortems and SLO performance. It is also the team's chance to show the value of SRE.

**Running the SRE team.** A team site and a team charter: the space the team operates in, its top two or three services, its principles and its links. At Google, she notes, many teams keep docs next to source code in an internal platform.

**Onboarding new SREs.** On-call checklists covering production concepts, the front-end and back-end stack, automation, tooling and monitoring, and role-play training such as the Wheel of Misfortune, where a hypothetical on-call engineer works through a scripted outage, which also tests whether people can find the right documents under pressure.

## How do you keep documents alive?

Her recommendations, drawn from what Google learned:

- **Communicate the value.** Leadership funds docs when you show data on their quality and impact; functional data is the convincing kind.
- **Create one repository.** Information scattered across sites, heads and Drive folders is information nobody finds. Interview stakeholders, inventory what exists, do a gap analysis, set up a structure, track the migration, archive the dead, and watch search terms and analytics.
- **Use templates.** With a good template, writing a simple doc is like filling in a form, and readers know where to look. The SRE book includes several, including a playbook template.
- **Define success metrics.** A service overview has high impact if people use it and incidents get resolved faster.
- **Work with technical writers.** They should partner with SREs on operational and product docs and improve the tooling.
- **Require docs in code review.** Nino is honest about the motivation problem: "Documentation is like testing. Nobody really wants to do it," Yury Nino said at Conf42 Site Reliability Engineering 2023. Code review is the lever: not every change needs a doc update, but any change that makes a developer, SRE or user behave differently does.

## Who should watch

SRE leads setting up a new team or taking over services, and anyone who has opened a playbook mid-incident and found a command for a cluster that no longer exists. If you already run PRRs and docs-as-code, the value is the checklist itself.

## Related Conf42 talks

- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google) at Conf42 SRE 2022.
- Chinyere Chinekezi on [12 incident playbooks](https://www.conf42.com/Incident_Management_2024_Chinyere_Chinekezi_12_incident_playbooks_response) at Conf42 Incident Management 2024.
- Anurag Gupta on [using generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.

[Watch Yury Nino's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Yury_Nino_avoiding_dead_documents)

[Watch the talk on YouTube](https://youtu.be/upRhNddddbA).

## Watch the talk

[Avoiding the death of SRE documents that matter](https://www.conf42.com/Site_Reliability_Engineering_2023_Yury_Nino_avoiding_dead_documents) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
