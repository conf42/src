# Treat every toil automation as a cheap experiment

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/toil-automations-as-cheap-experiments

In short: Dylan Etkin (Sleuth) at Conf42 DevOps 2024 on killing developer toil with low-lift automations you can try, measure and throw away

Dylan Etkin, co-founder and CEO of Sleuth, argues at Conf42 DevOps 2024 that the best fix for developer toil is not one heroic automation but a stream of small, low-lift ones you can treat like experiments: switch one on, measure it, keep it or bin it. If an automation takes a week to build, you get one shot at it; if it takes a click, you get dozens.

It is a short talk with a clear vendor angle (he says so himself near the end), but the framework holds up without the product.

## What counts as toil?

Etkin, who worked at Atlassian in the days when tests still ran on his laptop, defines developer-experience toil as the repetitive tasks that matter but deliver nothing to customers. He gives three tells: things "our team always does" by hand (move the ticket, ping the PM), manual steps in a workflow (find everyone involved in a change and ask in Slack before a deploy), and syncing state between systems. His verdict on that last one: Jira is the place that is never in touch with reality.

He frames automation as a staircase: automated unit and synthetic tests around 2001, infrastructure as code from Puppet and Chef to Terraform around 2005, then pipelines with no manual steps. Each step made the next possible, and the cloud tools most teams now share (Git hosting with code review, an issue tracker, CI/CD, PagerDuty) are what make cross-tool automations practical today.

## Why does the automation have to be low lift?

This is the heart of the talk. Every engineer knows the trap of the side quest that ate the sprint. "What happens almost nine times out of ten is that I start working on the automation. It's far more complicated than I thought," Dylan Etkin said at Conf42 DevOps 2024.

Low-lift automations change the economics. A context switch that costs a minute is never worth a week of tooling, but twelve of them are worth a few clicks each. And cheap automations become a continuous-improvement loop: hypothesis, experiment, measure, repeat. His second trait is cultural: tooling defines culture, because an automation enforces what the team already agreed. Requiring an issue key in every pull request title is a team norm; the bot just gets to be the bad guy instead of a colleague.

## Four kinds of automation worth having

Etkin sorts what teams do today into four buckets, with one example each:

- **Guardrails**: the we-always and we-never rules. Never merge during an incident. Cap pull requests at a number of changed files, since DORA-style deploy frequency rises as batch size falls. When you reformat the whole codebase, you skip the check, and the exceptions tell you whether the rule fits.
- **Notifications**: context-sensitive nudges, not red dots. A draft PR open for eight days of an agreed ten gets a reminder; a review goal of ten hours gets a ping at hour seven.
- **Actions**: if this, then that across systems. A PagerDuty incident locks pull requests in GitHub; a production deploy moves the Jira issue to deployed, so support can tell a customer the fix is live rather than guessing from a merge date.
- **Workflows**: the combination of the above that carries work from idea to launch.

## The incident lock, and the deploy that made it worse

His favourite workflow is locking merges while production is in an incident. He had done it for years by posting a do-not-deploy warning in Slack, which fails for the obvious reason: someone does not read Slack and hits merge. Worse, a deploy mid-incident can replace the infrastructure and turn CPUs at 90% into a hard-down outage. Using PagerDuty as the source of truth and putting the merge block in GitHub, where developers actually click, makes the rule enforce itself and lift itself when the incident resolves.

Sleuth's own pre-production smoke test flow shows the experiment loop in practice. They started with plain Slack approvals before promotion to production, then auto-promoted small changes after 10 minutes of healthy monitoring, then let a quick-fix label on a pull request skip the gate entirely. Each change was cheap, so they could see how it fit the way they worked.

## Who should watch

Engineering managers and platform folks who keep hearing "devex" and want a concrete list of things to switch on next sprint. Etkin closes with a plug for Sleuth's automations marketplace and is candid that most of any catalogue will not fit your team: maybe three to five will, and 25 will not. Either way, the four buckets are a useful audit checklist on their own.

## Related Conf42 talks

- Mandi Walls on [reducing toil by improving your automation](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil), from the same event.
- Lucas da Costa's [blueprint for staging environments](https://www.conf42.com/Cloud_Native_2023_Lucas_da_Costa_staging_environments_blueprint_preproduction).
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap).

[Watch Dylan Etkin's talk](https://www.conf42.com/DevOps_2024_Dylan_Etkin_dont_toil_automate)

[Watch the talk on YouTube](https://youtu.be/lUr8MeV18TE).

## Watch the talk

[Developers, don't toil, Automate!](https://www.conf42.com/DevOps_2024_Dylan_Etkin_dont_toil_automate) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
