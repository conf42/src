# From quarterly to weekly releases, with synthetic monitoring as the safety net

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/quarterly-to-weekly-releases-synthetic-monitoring

In short: Daniel Paulus (Checkly) at Conf42 DevOps 2024 on moving a 40-engineer startup from quarterly to weekly deploys, guided by DORA metrics

Daniel Paulus, who leads engineering at Checkly, once took a startup of roughly 40 engineers from manual, error-prone monthly-to-quarterly releases to stable weekly deploys in weeks rather than months, and a program manager measured a 70% increase in engineering velocity from Jira and GitHub data along the way. At Conf42 DevOps 2024 he turns that experience into a blueprint, ordered by difficulty, with one load-bearing idea: put synthetic monitoring in place first, so every later change has a safety net.

The story is from a previous company, not Checkly, which he describes as already a DORA elite performer. Checkly sells synthetic monitoring, and he is open that seeing its value in that transformation is part of why he joined.

## Why DORA, and why all four?

Paulus uses the four DORA metrics as his compass: lead time for changes, deployment frequency, time to restore service and change failure rate. His reason for using all four is that any single one is easy to game. Deploy frequency alone can be pumped up with dependency bumps and says nothing about how long a Jira ticket takes to reach production, or whether every deploy ships a new bug.

He also names the political reality early. DevOps work is opportunity cost, and some business-minded manager will ask why two weeks went by with no features and no bug fixes. You need numbers to answer that.

## The retro you have probably sat in

The starting point will be familiar: the system is too complex and brittle, manual QA is slowing everyone down, deploys take days and need a Slack channel to coordinate, the DevOps team is a bottleneck. And the usual action items: rewrite the service in a new language, deploy quarterly instead of monthly because deploys are expensive, add a meeting for cross-team dependencies. He guarantees none of them will get you out.

Before the steps, a word on change management, which he clearly cares about most. Understand why things are the way they are before judging, listen to concerns, and explain the purpose as often as people need to hear it. Some people will leave. You win most of the rest by being successful.

## Easy: CI, simplification and synthetic checks

Step one is CI on GitHub Actions or whatever is lying around, even an unused company Jenkins. Building the software and simply starting it in CI beats nothing. Step two is a refrain that comes back at every level. As Daniel Paulus said at Conf42 DevOps 2024, "Carelessly introduced complexity is the root of all evil." Reduce branches, delete dead code, drop unused dependencies.

Step three is the hinge of the talk: synthetic monitoring. Take end-to-end tests that log in and exercise the critical flows (create a document, buy something, open a list of users) and run them on a schedule. It can be set up in days, covers the whole application, and gives you an immediate, unambiguous signal: the login is broken, roll back.

## Medium and hard: automate, merge, shrink the diff

Medium: automate deployments so they are repeatable, make the services that must always be up zero-downtime deployable, and keep simplifying by removing redundant libraries, stale configuration and dead feature flags. Hard: merge the 15 repositories that need 15 PRs for one change, remove services nobody uses, be a little more monolithic, and strip DevOps over-engineering, for example S3 instead of a mounted block volume, or a hosted database instead of running your own.

On the process side, move to trunk-based development with small PRs and fast rollbacks. Small changes are easy to review, and when they break you know what broke. His line on the alternative: "if you have the diff created by three teams over one month deployed to production and it breaks, good luck figuring out what the hell went wrong."

## What did the first weekly deploy look like?

Painful, which is the honest part. The first weekly deploy took a full day because it exposed manual steps everyone thought were automated. After a retrospective and a round of fixes, the next one took a couple of hours, and later less than that. Weekly is not elite, he concedes, but it is far better than quarterly and shrinks the diff dramatically.

The final level, marked emotional damage, is organisational: cross-functional, stream-aligned teams that build and run their own services, no permanent standalone DevOps team, and no manual QA as a release gate. QA moves to exploratory testing, catching the broken chart or the FAQ typo that a synthetic suite of core flows should never try to cover.

## Who should watch

Engineering managers and tech leads stuck in a low-maturity org who need an order of operations and an argument for leadership. Teams already deploying daily will recognise every step.

## Related Conf42 talks

- Palak Bhawsar on [synthetic monitoring before the outage](https://www.conf42.com/Observability_2025_Palak_Bhawsar_synthetic_monitoring_outage) at Conf42 Observability 2025.
- Naresh Waswani on [continuous delivery without compromising stability](https://www.conf42.com/DevOps_2024_Naresh_Waswani_continuous_delivery_stability) at Conf42 DevOps 2024.
- Romano Roth on [how to architect for continuous delivery](https://www.conf42.com/DevSecOps_2023_Romano_Roth_architect_continuous_delivery) at Conf42 DevSecOps 2023.

[Watch Daniel Paulus's talk](https://www.conf42.com/DevOps_2024_Daniel_Paulus_releases_weekly_small_startup)

[Watch the talk on YouTube](https://youtu.be/MAk97bq_nBY).

## Watch the talk

[Going from Quarterly to Weekly Releases in a Small Startup Company](https://www.conf42.com/DevOps_2024_Daniel_Paulus_releases_weekly_small_startup) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
