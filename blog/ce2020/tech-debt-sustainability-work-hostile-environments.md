# Stop calling it tech debt. Call it sustainability work

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/tech-debt-sustainability-work-hostile-environments

In short: Luka Kladaric (Sekura) at Conf42 Chaos Engineering 2020 on digging a startup out of tech bankruptcy and budgeting sustainability work over tech debt sprints

Tech debt is a bad name, because debt comes with a balance you can check. At Conf42 Chaos Engineering 2020, [Luka Kladaric](https://www.conf42.com/Chaos_Engineering_2020_Luka_Kladaric_quality_software_hostile_environments), chaos manager at Sekura Collective, told the story of a startup in what he calls tech bankruptcy, the year and a half his team spent fixing it mostly in secret, and why the fix should have been a standing budget for sustainability work.

The chaos in this talk isn't injected. It's the organic kind, grown over eight years of "just this once".

## What makes an environment hostile?

Kladaric's definition: anywhere engineering is treated as the implementing workforce for ideas from outside, with little or no autonomy. Product owns 100% of engineering time, and engineers claw back time for the foundations.

His definition of tech debt is the classic one, the implied cost of an easy solution over a slower and better approach, accumulated over time. His examples are more fun: the API with no pagination that started at 20 results and three years later returns thousands, at ten megabytes a response; the module where a ticket about user messaging makes everyone back away from their desks and stare at the floor. That reaction, he says, is a measurable cue.

## How bad can it get?

The case study is one company, and he left out "the more esoteric stuff":

- A ten-gigabyte monolithic Git repository hosted in the office. Fast on the office network, a bad day for the remote engineer on DSL who needs to re-clone.
- No concept of stable: any change rolled out everything, so one commit took an hour and a half to deploy. Four commits were the deploy pipeline for the day, and a fix for a noon breakage waited in the same queue.
- A handcrafted Jenkins box in the office with no record of how it was configured, and three white-label Android builds that each built differently.
- No local dev environments, no database schema versioning (changes went straight to the master database "with honor system accounting"), half the servers not deployable from scratch, self-hosted abandonware for code review, and a VPN needed for everything, even by support.

Outages were daily. His favourite: the main production API server going down because a product manager committed an iOS translation string change, on a Friday at 7pm on the other side of the planet, 2am for him.

## The fix, done in the shadows

The infrastructure team was "staffed with rebels" with the blessing of a small part of leadership. Every terrible thing became a ticket in a hidden project called Monsters under the bed, attacked in the half hours between meetings. It took over a year and a half. What changed:

- The build server was rebuilt from scratch with Ansible in the cloud, with build and deploy jobs defined in code.
- The monorepo was split into 40 smaller repositories, one team at a time, pausing a single team for an hour and keeping its history. Earlier proposals had all been all-or-nothing. Only affected projects built, and commit to live went from hours to seconds. Holdout teams joined months later.
- About 80 servers in 20 roles were rebuilt with Ansible, under the cover story of an upgrade to Ubuntu 16. Nobody asked how long that would take.
- Code moved to GitHub, local dev environments arrived, the VPN shrank to read access on the master database, and schema changes became code-reviewed SQL scripts.

"The moral of the story is, don't wait for permission to do your job right," Luka Kladaric said at Conf42 Chaos Engineering 2020. If you see something broken, fix it; if you don't have time, write it down and come back when you can steal a minute.

Then he turns on his own story. A team subverting the process with a manager saying "pretend I didn't know" is not a success. It's a symptom.

## Why tech debt is the wrong metaphor

Debt suggests control: like a credit card, you check the balance and pay down 10% this month, 20% next. Tech debt has no number. In his words, it's a pain index with no upper bound that can double by the next time you check your balance. And nobody explicitly asks for it to be fixed, so it always loses to features with measurable outcomes.

His alternative comes from Gojko Adzic's article *Sprints, marathons and root canals*: software development has no finish line, so basic hygiene shouldn't need a calendar slot, any more than brushing your teeth does. Rename the work to sustainability work. Give each team or engineer a regular percentage of time for it, tune it over time, let engineers pick what they stumble over, and lend it back to product during crunch, rather than fighting for occasional tech debt sprints.

## Who should watch

Engineers at startups who recognise more than three items on that list, and the engineering managers who need a better pitch than asking for yet another refactoring sprint.

## Related Conf42 talks

- [How to change culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) by Christopher Harrison at Conf42 DevOps 2023.
- [Journey To Resilience](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) by Vilas Veeraraghavan at Conf42 Chaos Engineering 2020, the sanctioned, top-down version of fixing reliability.
- [Postmortem Culture: Learning from Failure](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) by Yury Nino at Conf42 Chaos Engineering 2020.

[Watch the talk on YouTube](https://youtu.be/nApPLgPfPYM).

## Watch the talk

[Shipping Quality Software in Hostile Environments](https://www.conf42.com/Chaos_Engineering_2020_Luka_Kladaric_quality_software_hostile_environments) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
